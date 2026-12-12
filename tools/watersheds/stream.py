# SPDX-License-Identifier: MIT OR Apache-2.0
"""Apply RustCraft's streaming probes in fresh directories and build each arm."""

from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from benchmark_streaming import instrument, instrument_distance, ROOT


def build(src, out, version):
    root = out / f"stream{version}"
    root.mkdir(exist_ok=False, parents=True)
    for name in ("Cargo.toml", "Cargo.lock", "rust-toolchain.toml"):
        shutil.copyfile(src / name, root / name)
    for name in ("client", "crates", "assets"):
        shutil.copytree(src / name, root / name)
    ids = instrument(root, True)
    instrument_distance(root)
    tests = root / "client/src/streaming/tests.rs"
    code = tests.read_text()
    for before, after in [
        ("generator:9,", f"generator:{version},"),
        ("large_app_with_generator(path,9)", f"large_app_with_generator(path,{version})"),
        ("for radius in 1..=max_radius", "for radius in 2..=max_radius"),
        (
            "for scene in scenes {",
            """scenes = vec!["stationary","coast","forest","cavern","summit","hold","gated_teleport","radius"];
            for scene in scenes {""",
        ),
        (
            '"forest" => [-136, -256],',
            '"forest" => [-13,5], "summit" => [84,-232], "hold" => [113,-207],',
        ),
        ('"coast" => [6, 6],', '"coast" => [208,-204],'),
        (
            'let seed = if matches!(scene,"coast"',
            'let seed = if scene=="hold" {4137059} else if matches!(scene,"forest"|"summit"|"coast"',
        ),
    ]:
        assert code.count(before) == 1, before
        code = code.replace(before, after)
    tests.write_text(code)
    # Force Cargo to rebuild both local crates in a shared dependency directory.
    for folder in ("client/src", "crates/voxel_core/src"):
        for f in (root / folder).rglob("*.rs"):
            f.touch()
    result = subprocess.run(
        [
            "cargo",
            "test",
            "--release",
            "--locked",
            "--target-dir",
            ROOT / "target",
            "-p",
            "rustcraft",
            "--bin",
            "rustcraft",
            "--no-run",
            "--message-format=json",
        ],
        cwd=root,
        text=True,
        stdout=subprocess.PIPE,
        check=True,
    )
    (binary,) = [
        v["executable"]
        for line in result.stdout.splitlines()
        if (v := json.loads(line)).get("executable") and v["profile"]["test"]
    ]
    shutil.copyfile(binary, root / "bench")
    (root / "bench").chmod(0o755)
    (root / "ids.json").write_text(
        json.dumps(
            dict(
                core=ids[0],
                client=ids[1],
                sha256=hashlib.sha256((root / "bench").read_bytes()).hexdigest(),
            )
        )
    )


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]).resolve(), int(sys.argv[3]))
