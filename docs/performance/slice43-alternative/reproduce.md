# Reproduction and metric definitions

## Environment

One Debian 13 x86-64 KVM guest, AMD EPYC 9V74, three visible CPUs, quota
200000/100000 µs, 8 GiB cgroup memory, native Rust 1.99.1, Cargo.lock, stock
release profile, no target-cpu override. Python 3.12.14, NumPy 2.3.5,
SciPy 1.17.0, Matplotlib 3.10.8 and Pillow 12.3.0 are external analysis tools.
Installation follows the repository Linux build guide. Timers, allocation
probes, process accounting and these scripts target Linux. No package is
added to the game. VM steal, scheduling and disk state are uncontrolled.

Run from the root of this PR, including the tools and evidence commit. To
summarize the checked-in observations only, run the following.

```sh
python3 tools/watersheds/report.py
python3 tools/watersheds/atlas.py
```

For a fresh experiment use a disposable checkout, with a scratch directory
outside it. Keep the three plan CSVs. The commands below replace analytical
outputs in that checkout. Each export uses its own unmodified source.
The C implementation commit precedes the evidence commit. The release cores
and probes built during development differ from C at most in test-only
code, including a denser search for rare recesses. All use the same final
terrain and cache parameters. The `core` and `stream` executables additionally
carry the indicated probes.

```bash
set -eu
export CARGO_BUILD_JOBS=2 OPENBLAS_NUM_THREADS=1
work=$(mktemp -d)
tools=tools/watersheds
out=docs/performance/slice43-alternative
raw=$out/raw
git fetch origin refs/pull/59/head
git worktree add --detach "$work/a" 1f60f01a50f44c6d4acab613ec45845c4ef04a30
git worktree add --detach "$work/b" 71b75c10229a4ca84fadf7b14ae9b0938bdb0418
git worktree add --detach "$work/c" b15a2af8b51450e3095feb9de338ca01da04d8fe
cargo build --release --locked --workspace
cargo build --locked --example terrain_gallery
for v in 16 17 18; do
    case "$v" in
      16) src=$work/a; build=$src/target ;;
      17) src=$work/b; build=$src/target ;;
      18) src=$work/c; build=$work/final ;;
    esac
    (cd "$src" && cargo build --release --locked --target-dir "$build" -p voxel_core --example cave_volume)
    deps=$build/release/deps
    for program in survey traverse ecology eyes; do
        rustc -C opt-level=3 --edition=2024 "$tools/$program.rs" \
          -L dependency="$deps" --extern voxel_core="$(ls "$deps"/libvoxel_core-*.rlib | head -1)" \
          -o "$work/$program$v"
    done
    "$work/eyes$v" "$v" "$raw/views.csv" "$raw/survey-views.csv" > "$raw/eyes-$v.csv"
    "$work/ecology$v" "$v" > "$raw/ecology-$v.csv"
    python3 "$tools/prepare.py" "$src" "$work/core$v"
    python3 "$tools/stream.py" "$src" "$work" "$v"
    mv "$raw/caves-$v.jsonl" "$work/archived-$v.jsonl"
    python3 "$tools/caves.py" "$src" "$v" "$raw" "$build/release/examples/cave_volume"
done
# Probe builds share the dependency directory. Restore the ordinary build.
touch crates/voxel_core/src/worldgen.rs client/src/main.rs
cargo build --release --locked --workspace
python3 "$tools/cache.py" "$raw"
python3 "$tools/geography.py" "$work" "$raw"
python3 "$tools/atlas.py"
```

The comparison scripts use RustCraft's existing instrumentation by source
substitution in disposable trees. Run them with the listed revisions.
Keep a single Bevy rlib per profile and one voxel_core rlib per fresh core
target directory. Render with the same adapter across arms. For this run
Xvfb used a 1366×768×24 screen and Mesa's software Vulkan ICD. Set
VK_ICD_FILENAMES to the local lavapipe ICD path. XDG_RUNTIME_DIR must exist
and be private. A normal desktop can use its existing display instead.

```bash
Xvfb :92 -screen 0 1366x768x24 -nolisten tcp -noreset &
export DISPLAY=:92 WGPU_BACKEND=vulkan LP_NUM_THREADS=2
bash "$tools/render.sh" "$work" batch
bash "$tools/render.sh" "$work" survey
python3 "$tools/encode.py" "$work"
bash "$tools/render.sh" "$work" frames
# Stop builds and other CPU-intensive tasks before these timed runs.
python3 "$tools/measure.py" "$work" "$raw"
bash "$tools/render.sh" "$work" measure
python3 "$tools/report.py" "$work/b/docs/performance/slice43/raw"
python3 "$tools/verify.py"
```

## Geography

* Each generator supplies 1,769,472 samples on an absolute 16-block grid.
  Four development seeds (0, 42, 2026, u64::MAX) and two unseen seeds
  (4137059 and 861019) each supply an 8192² central square and 2048² squares
  at (−24000, 20000) and (28000, −30000). The distant group includes all six
  seeds. X increases across columns, Z down rows. Each NPZ contains uint8
  data with channels dry Y + 64, maximum absolute one-block cardinal step,
  biome ID, and final bed + 64. The last two channels are 255 outside the
  64-block ecology grid. Land fractions use dry Y > 2, excluding a 256-block
  margin. Water classification uses the actual bed < 2. All fifteen IDs
  follow the enum in crates/voxel_core/src/worldgen/biome.rs.
* Gentle requires relief ≤12 over a 128-block span and ≤24 over 256.
  Rugged requires ≥40 over 128, or both ≥64 over 256 and ≥20 over 64.
  These are overlapping **windows** with mutually exclusive center classes.
  High land begins at Y62. The largest connected area uses four-neighbor
  components, 256 square blocks per center. The largest gentle component can
  include hills. It is a proxy for continuity, without biome restrictions.
* The #59 valley scan includes seabeds and ties, every fourth line in both
  directions. Find local minima with at least 12 blocks to both opposing
  maxima within 128 blocks. Depth uses the lower maximum. Width measures
  first half-depth crossings in multiples of 16. Narrow and deep means
  width ≤48 and depth ≥24. A broad valley can register many minima.
  These counts describe the transects, without deduplication into rivers.
* See [per-window statistics](raw/geography.csv). Terrain rows pool counts
  and area-weighted proportions. Y, step, depth, width and largest component
  columns report the median of window statistics. Window percentiles use
  NumPy linear interpolation. Height and step include sea floors and borders.
  Both map rows plot point samples. Sections exaggerate vertical scale.

A separate bulk census visits 100 columns per seed on the Cartesian product
of chunk coordinates −225, −175, …, 225. See raw/ecology-*.csv. It counts
all trunk, leaf and plant voxels, validates that the emitted water is source
water at or below sea level, then checks the exact depth and aquatic biome
identity for every X/Z. This grid is independent of the sparse point survey.

## Caves

[Plan](raw/sites.csv) rows 1–16 are the first unconditional independent
windows from the earlier work, 17–20 are new fixed locations on the held
seeds, 21–36 are the first unconditional primary windows from Slice 42.
The old terrain labels are metadata only. Each is a 128×128 full-height
volume, counted on a 112×112 interior. Rebuild control volumes with all cave
queries disabled in a separate source copy. Count stone, dirt, grass, sand
and snowy ground as geological solids. A tree present only in the control
must never be classified as excavated rock. Hashes of the two exports and
per-mouth JSONL are retained. The multi-gigabyte voxel exports are transient.

The repository exposure analyzer groups touching aperture voxels with 26
neighbors after identifying six-connected cavity systems. A qualifying
entrance has two-block entry support or penetrates at least three blocks.
Standing-eye supercover rays test visibility from nearby sampled positions.
Deep requires at least 128 cavity cells and ≥24 cover somewhere in the system.
Navigable requires proximity to a supported, two-high dry route from outside
to ≥24 cover with at least 32 floor positions at ≥8 cover. It is a local graph
test and can miss playable paths across window edges. Deep void fractions
use each arm's own interior geology mask at distance >24 and cover ≥24.
Denominators therefore change. The data cannot establish equality of
underground geometry across different terrain.

## Timings

* Fresh processes run ABC, CBA, BCA, ACB for core and traversal. Each core
  process uses the same thirteen biome locations and five added cases.
  Scene names describe original selection, even when the biome changes.
  Three warmups precede sixteen retained iterations per scene. Raw columns
  include a fresh sampler plus all sixteen chunks. Warm repeated locations
  can reuse thread-local nodes and generator state. The separate cached
  worker path includes lighting and mesh preparation, using the existing
  stabilization benchmark. Timers can nest. Ignore unpopulated historical
  probe slots, especially tree_plan_us. Use trees_us. Vertices sampled counts
  refined cave evaluations, distinct from output mesh vertices.
* The uninstrumented traversal alternates seeds for each 5×5 path. Four
  passes per process reverse neighbor order on alternate passes. First
  column includes generator construction and a fresh seed. Each of the next
  24 times a separate sampler and all slabs. The separate cache build counts
  table lookups and misses including the center biome read after each column.
* Streaming runs ABC then CBA. The existing headless Bevy harness opens a
  fresh regional world, loads and drains the origin, then runs 40 updates
  paced at 240 Hz and drains. The eight scripts include movement across a
  boundary, a deliberate worker gate and teleport, and radius cycling.
  The radius key denotes initial radius 2, 3 or 4. A cycling scene visits
  1/4/1, even in the groups labeled 2 and 3. Summits and the held site are
  fixed views. The queue includes initial loading and the barrier.
  Ready ends at the install probe's ready mark. CPU-visible ends at install
  scope exit. Neither measures screen presentation. Worker utilization
  estimates use thread CPU time divided by measured worker wall time.
* CPU and peak RSS in raw/*.json use Linux wait4 per child including setup,
  warmup, timers and logging. Requested heap bytes exclude allocator overhead,
  thread-local storage, driver allocations and the stack. The streaming
  allocator observes the whole process during a worker window. File hashes
  identify the measured binaries and can depend on local build paths.
  Timed CSV quantiles use sorted index floor((n−1)p), pooling observations
  for each label. Repeated samples share worlds, caches and hardware.
  No statistical independence or confidence interval is assumed.
