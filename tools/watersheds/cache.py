# SPDX-License-Identifier: MIT OR Apache-2.0
"""Count macro node accesses on the traversal path. No timing in this build."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def count(output):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for f in ("client", "crates"):
            shutil.copytree(f, root / f)
        for f in ("Cargo.toml", "Cargo.lock", "rust-toolchain.toml"):
            shutil.copyfile(f, root / f)
        module = root / "crates/voxel_core/src/worldgen/watersheds.rs"
        text = module.read_text()
        text = text.replace(
            "thread_local! {",
            """
pub fn counters() -> (usize,usize) {
    (CALLS.with(|v| v.replace(0)), MISSES.with(|v| v.replace(0)))
}
thread_local! {
    static CALLS: Cell<usize> = const { Cell::new(0) };
    static MISSES: Cell<usize> = const { Cell::new(0) };
""",
        )
        for key, name in [
            ("NODES.with(|nodes| {", "CALLS"),
            ("let p = node(seed, x * STEP", "MISSES"),
        ]:
            assert text.count(key) == 1
            text = text.replace(key, f"{name}.with(|v| v.set(v.get()+1)); " + key)
        module.write_text(text)
        program = Path("tools/watersheds/traverse.rs").read_text()
        program = program.replace("elapsed_us,bed,biome", "lookups,misses")
        program = program.replace(
            "rows.push((col, us, b));",
            "rows.push((col, voxel_core::worldgen::watersheds::counters()));",
        )
        begin = program.index("            for (i,")
        program = program[:begin] + """
            for (i, ([x, z], (calls, misses))) in rows.into_iter().enumerate() {
                println!("{scene},{pass},{seed},{x},{z},{i},{calls},{misses}");
            }
        }
    }
}
"""
        (root / "crates/voxel_core/examples/cache.rs").write_text(program)
        with output.open("w") as f:
            subprocess.run(
                [
                    "cargo",
                    "run",
                    "--locked",
                    "--release",
                    "-p",
                    "voxel_core",
                    "--example",
                    "cache",
                    "--",
                    "18",
                ],
                cwd=root,
                check=True,
                stdout=f,
            )


if __name__ == "__main__":
    count(Path(sys.argv[1]) / "cache.csv")
