# SPDX-License-Identifier: MIT OR Apache-2.0
"""Build a phase-instrumented core from a clean export. Never touch the checkout."""

from pathlib import Path
import subprocess
import sys
import shutil
import hashlib

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from benchmark_stabilization import instrument
from benchmark_terrain_balance import wrap


def build(src, root):
    root.mkdir(exist_ok=True, parents=True)
    for path in (
        "Cargo.toml",
        "Cargo.lock",
        "rust-toolchain.toml",
        "client/Cargo.toml",
        "client/src/main.rs",
    ):
        (root / path).parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(src / path, root / path)
    core = Path("crates/voxel_core")
    shutil.copytree(src / core, root / core, dirs_exist_ok=True)
    instrument(root)
    world = root / core / "src/worldgen"
    path = world.with_suffix(".rs")
    path.write_text(path.read_text().replace("[u128;16]", "[u128;20]").replace("[0;16]", "[0;20]"))
    wrap(world / "terrain_v4.rs", "fn profiles_with(", 15)
    wrap(world / "vegetation.rs", "fn trees_with_surface(", 16)
    wrap(world / "caves_v3.rs", "fn carve_if(", 17)
    ref = world / "caves_v3/density/refinement.rs"
    marker = "fn refined(&self, p: [i32; 3], height: i32, slope: f32) -> [i32; 5] {"
    assert ref.read_text().count(marker) == 1
    ref.write_text(ref.read_text().replace(marker, marker + " crate::worldgen::slice30_add(19,1);"))
    wrap(world / "hydrology.rs", "fn new_with_rim(", 18)
    bench = root / core / "examples/stabilization_bench.rs"
    s = bench.read_text().replace("density_plan_us", "profiles_us")
    s = s.replace(
        'raw_requested_bytes"',
        'raw_requested_bytes,trees_us,carving_us,geography_us,vertices_sampled"',
    )
    s = s.replace('{raw_requested}",', '{raw_requested},{:.3},{:.3},{:.3},{}",')
    s = s.replace(
        "planning[15] as f64 / 1000.",
        ",".join(f"planning[{i}] as f64 / 1000." for i in range(15, 19)) + ",planning[19]",
    )
    s = s.replace(
        "    for (name, seed, c) in scenes {",
        """    scenes.extend([("hold1",4137059,[113,-207]), ("hold2",861019,[1179,-921]), ("valley",42,[68,-52]), ("shore",42,[212,-188]), ("summit",42,[84,-232])]);
    for (name, seed, c) in scenes {""",
    )
    s = s.replace(
        "let raw_base = reset();",
        "let _ = voxel_core::worldgen::slice30_take(); let raw_base = reset();",
    )
    bench.write_text(s)
    subprocess.run(
        [
            "cargo",
            "build",
            "--release",
            "--locked",
            "-p",
            "voxel_core",
            "--example",
            "stabilization_bench",
        ],
        cwd=root,
        check=True,
    )
    print(
        root,
        hashlib.sha256(
            (root / "target/release/examples/stabilization_bench").read_bytes()
        ).hexdigest(),
    )


if __name__ == "__main__":
    build(*map(Path, sys.argv[1:]))
