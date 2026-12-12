# Validation

The implemented version is b15a2af8b51450e3095feb9de338ca01da04d8fe.
The evidence commit adds no application code. The only new fixture is
[columns-v18.csv](../../../crates/voxel_core/tests/fixtures/columns-v18.csv).
It is a regression snapshot from C, so its value is detecting future drift.
The tests also use independent invariants and historical snapshots.

## Local checks

```bash
cargo fmt --all -- --check
cargo clippy --locked --workspace --all-targets -- -D warnings
CARGO_INCREMENTAL=0 CARGO_BUILD_JOBS=1 cargo test --locked --workspace \
    --config 'profile.test.package.voxel_core.opt-level=2' -- --test-threads=1
cargo test --release --locked -p voxel_core --lib --tests
cargo test --release --locked -p rustcraft --bin rustcraft -- --test-threads=1
cargo build --release --locked --workspace
python3 -m unittest discover -s tools -p 'test_*.py'
for name in generate_textures terrain_v3_reference terrain_v4_reference \
            biome_v2_reference terrain_v5_reference cave_v3_reference; do
    python3 "tools/$name.py" --check
done
```

The workspace run passed 615 tests, with seven preexisting ignored checks.
The release core run passed 393 with one ignored. The release client passed 222 with six ignored. The fourteen Python tests,
texture artifact checks and all five fixture checks passed. The latter include
720 comparisons against the archived Horizon vectors within 2e−6.
The release workspace built before and again after the probe builds.
See [test result lines](raw/validation.txt).

During development the first release test for actual overhangs failed on a
64-block grid. A denser 16-block survey found eight recessed profiles in
the four central development windows. I retained the solid-air-solid
requirement and changed the test grid to 16. The original workspace run
still contained the old test binary. I stopped it and reran the entire suite
with the corrected source, debug assertions and overflow checks enabled,
and a command-line optimization override only for voxel_core to shorten the
CPU-intensive cases. The stock fully unoptimized workspace suite did not
finish separately. No production profile or historical golden was changed.

## What is exercised

* Signed and far coordinates, exact old biome and column fixtures, version
  dispatch including rejection of 17 and 19, and preservation of old edits.
* New 20-column full-height CRCs, all ecosystems, water beds, foliage support,
  natural headroom, extreme peaks, rare overhangs and spawn safety.
* Cache collisions across seeds, rim and seam agreement, eager versus sparse
  cave density, point-first and bulk-first initialization, shared plane
  initialization by concurrent workers and reverse slab order.
* Streaming cancellation and world switches with independent edited worlds,
  save and reopen, lighting halos, underground gameplay and stored Air.
* Matched gallery camera logs and standalone air checks. The test-only
  rendering adapter leaves the production game and the historical code
  paths untouched.

This was a Linux container with a software Vulkan adapter on Xvfb. It did
not exercise a physical GPU, VRAM pressure, native Void, Wayland input,
Windows 10/11, live controller feel or a human cave traversal. The upstream
CI matrix remains the place for Windows build checks. The earlier Horizon
process and a commercial game were not run here.
