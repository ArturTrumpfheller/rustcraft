# SPDX-License-Identifier: MIT OR Apache-2.0
"""Export normal and cave-disabled controls separately in disposable trees."""

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def run(source, version, out, actual=None):
    plan = out / "sites.csv"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for f in ("client", "crates"):
            shutil.copytree(source / f, root / f)
        for f in ("Cargo.toml", "Cargo.lock", "rust-toolchain.toml"):
            shutil.copyfile(source / f, root / f)
        hashes = {}
        for mode in ("actual", "control"):
            if mode == "control":
                p = root / "crates/voxel_core/src/worldgen/caves_v3.rs"
                code = p.read_text()
                # Disable caves only in this scratch copy. A tree can be
                # present in the control and absent in the normal output.
                # Mark it as an obstacle (4), never geological solid (0).
                marker = "    Historical(caves::Plan),"
                code = code.replace(marker, "    Disabled,\n" + marker)
                start = code.index("{", code.index("fn new(", code.index("impl Versioned")))
                code = (
                    code[: start + 1]
                    + " if g.config.version >= 14 {return Self::Disabled;}"
                    + code[start + 1 :]
                )
                for name, result in [("contains", "false"), ("carve", "()"), ("carve_if", "()")]:
                    start = code.index("match self {", code.index("fn " + name + "(")) + len(
                        "match self {"
                    )
                    code = code[:start] + f" Self::Disabled => {result}," + code[start:]
                p.write_text(code)
                volume = root / "crates/voxel_core/examples/cave_volume.rs"
                assert volume.read_text().count("if b.is_solid() {") == 1
                volume.write_text(
                    volume.read_text().replace(
                        "if b.is_solid() {",
                        "if matches!(b,Block::Stone|Block::Dirt|Block::Grass|Block::Sand|Block::SnowyGround) {",
                    )
                )
            binary = actual if mode == "actual" else None
            if not binary:
                binary = root / "target/release/examples/cave_volume"
                subprocess.run(
                    [
                        "cargo",
                        "build",
                        "--release",
                        "--locked",
                        "-p",
                        "voxel_core",
                        "--example",
                        "cave_volume",
                    ],
                    cwd=root,
                    check=True,
                )
            folder = root / mode
            subprocess.run([binary, version, plan, folder], check=True)
            hashes[mode] = {
                f.stem: hashlib.sha256(f.read_bytes()).hexdigest()
                for f in sorted(folder.glob("*.rcv"))
            }
        assert hashes["actual"] != hashes["control"]
        (out / f"volumes-{version}.json").write_text(json.dumps(hashes, indent=2) + "\n")
        subprocess.run(
            [
                sys.executable,
                "tools/analyze_cave_exposure.py",
                root / "actual",
                "--base",
                root / "control",
                "--plan",
                plan,
                "--output",
                out / f"caves-{version}.jsonl",
            ],
            check=True,
        )


if __name__ == "__main__":
    run(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]).resolve(), *sys.argv[4:])
