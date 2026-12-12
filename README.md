# Slice 43 alternative · Generator 18

New regional worlds use warped mountain divides and a separate field for broad
valley floors. Generation shares cave samples across vertical chunks and tree
support checks. Existing worlds keep generators 1–16 and their edits. ID 17
belongs to the separate [PR #59](https://github.com/ArturTrumpfheller/rustcraft/pull/59)
experiment and is rejected here.

Run `cargo run --release --locked` and create a fresh world. For a repeatable
view, run `cargo run --release --locked --example terrain_gallery -- 861019 -3136 -4032 0 --generator=18 --radius=8 --wide-survey-fog --eye=-3136,78,-4032 --direction=0,-0.83,1`.
The gallery uses a development survey radius. Playable radii stay at 1–4.

[Three-way evidence and recommendation](docs/performance/slice43-alternative/README.md)
· [Bevy gallery](docs/performance/slice43-alternative/comparison.md)
· [Design](docs/performance/slice43-alternative/design.md)

Earlier sections below record the defaults at the time of each slice.

# Slice 42: Cave Generation Final Refinement (generator16)

New worlds select generator16. Historical generators1–15 and saved identities
keep their exact output. V16 controls exposure only near the existing landscape:
coherent patches, geological cover and slope grade the cave density and taper
traditional carvers into their unchanged underground networks. Large openings and
small hillside entrances remain possible. V15's Horizon-informed cave composition
and physical noise wavelengths remain the underground baseline.

[Entrance follow-up, measurements and paired Bevy captures](docs/performance/slice42/entrances/README.md).
[Original v15 refinement and its archived evidence](docs/performance/slice42/README.md).
Terrain, biomes, bounds, water, materials, saves and render radii1–4 stay unchanged.
The following sections retain their historical defaults.

# Cave Generation v3 (Slice39)

New worlds use the unmerged generator14 candidate: Horizon-informed layered
noise caves, distinct spaghetti/noodle fields, residual rock pillars and bounded
branching carvers under the accepted v13 landscape and fifteen biomes. Existing generators1–13 and saved edits retain
their recorded worlds. V14 caves remain dry pending the separate hydrology
redesign; surface water and player water mechanics continue unchanged.
[Executed Horizon reference, comparison, real Bevy captures and limitations](docs/performance/slice39/horizon/README.md).

# Biome Generation v2 (Slice 37)

New worlds select generator12: geographically shared climate, recognizable mixed
and Birch forests, Taiga, mountain Meadows/Groves, snow and exposed peaks, and
biomes matching actual seas, rivers, lakes and suitable beaches. V11 solid/air
terrain, caves and water beds remain; historical generators1–11 and saved edits
keep their exact output. Existing original assets, formats, bounds and radii1–4
remain. [Design, actual renders, surveys, costs and acceptance](docs/performance/slice37/README.md).

# RustCraft

## Terrain balance (Slice 38)

New worlds use generator13: broader rolling lowlands and foothills, more selective
mountain regions and fewer narrow deep valleys. Distinctive v11 ridge geometry,
v12's fifteen ecosystems and occasional high cliffs remain. Existing v1–v12 worlds
and saved edits keep their generator. No world bounds, assets, save format or
render-distance changes. [Measurements, real Bevy comparisons and platform
acceptance](docs/performance/slice38/README.md).

The sections below summarize historical slices; their new-world defaults refer to those versions.

## Minecraft-style terrain v4 (Slice 36)

New worlds use generator11: signed gradient terrain splines, narrower connected
ranges, varied valleys/foothills, quiet plains and a bounded 3D surface density band.
Existing generators1–10 and saves keep their original output and edits. Bounds,
original artwork, five biome IDs and supported render radii1–4 remain unchanged.
[Actual renders, surveys, compatibility, costs and native acceptance](docs/performance/slice36/README.md).

## Terrain Generation v3 (Slice 35)

New worlds use generator10: large connected highlands and rounded ridges, broad
valleys, rolling foothills and flat lowlands, using the existing Y[-64,192) bounds.
Existing v1–v9 worlds retain their original generation and authoritative edits.
The five biomes, original assets, water gameplay and supported radius1–4 remain.
[Terrain model, captures, measurements and native acceptance](docs/performance/slice35/README.md).

## Render Distance Expansion (Slice 34)

The supported horizontal render radius is now1–4 (default2). Radius4 retains up
to81 full-height columns, with one bounded terrain worker, coherent lighting/mesh
publication, collision-safe pending terrain and independent chunk eviction.
Generators, saves and original visuals remain unchanged. [CPU/resource evidence,
budgets, limitations and Gentoo/Void/Windows native acceptance](docs/performance/slice34/README.md).

## Vegetation & World Details (Slice 29)

New worlds use generator9: original Oak, pale Birch and tapered dark Spruce,
clustered grass/ferns, red/yellow flowers and dry desert bushes. Small plants use
chunk-batched crossed cutout quads, support-aware inventory edits and persistent
water drops. Historical generators1–8 and saves retain their original output.
[Vegetation contract and stable IDs](docs/VEGETATION.md);
[real captures, measurements and Void/Fish acceptance](docs/performance/slice29/README.md).

## Natural Water Generation (Slice 28)

New worlds use generator8: irregular ponds/lakes, connected curved river channels,
broad ocean basins/coastal shelves and occasional closed cave pools. Actual water
supports existing buckets, swimming, lighting, transparent rendering and saved
player changes. Stable procedural water installs without fluid-update or save-edit
storms. Generators1–7 and existing saves retain their original output/identity.
[Model and limits](docs/WORLDGEN.md), [survey, measurements, genuine captures and
Void/Fish acceptance](docs/performance/slice28/README.md).

## Cave Generation v2 (Slice 27)

Slice27 introduced generator7: curved branching passages, medium chambers, occasional
large caverns, deeper connections and uncommon real surface entrances. Existing
generators1–6 retain exact geometry and save identities. Surface heights, five
biomes, materials and tree models remain; caves preserve solid roofs, supported
spawn and four Stone foundation layers. Uniform deep/upper chunks stay compact.
No natural water, lava, ores or structures are generated.
[Algorithm](docs/WORLDGEN.md), [measurements, genuine captures and Void/Fish tests](docs/performance/slice27/README.md).


## Vertical World Expansion (Slice 26)

Slice26 introduced generator6 with Y[-64,192). The five v5 biomes/surface geography
remain, with Stone below the old floor and empty sky above the old ceiling.
Historical worlds/generators1–5 retain their exact bounds and output. Compact
Air/Stone chunk descriptors avoid allocating16 full voxel chunks per column;
empty sky also skips meshing/light caches. Existing save layouts and bounded
journal/region budgets remain. [Architecture and Void/Fish testing](docs/VERTICAL_WORLD.md),
[measurements and remaining native acceptance](docs/performance/slice26/README.md).

**RustCraft** is a public, experimental Minecraft-inspired voxel sandbox written in Rust. The current v0.1 prototype displays a finite, procedurally generated block world with a first-person **walking player**, gravity, jumping, voxel collision and editable blocks. The long-term goal is a Classic-style editable world, followed by survival and original sandbox mechanics.

RustCraft is an independent project, not a Minecraft source port, and is not affiliated with or endorsed by Mojang or Microsoft.

## Biome Generation v1 (Slice 25)

Slice25 introduced generator5: broad Plains, Forest, Desert, Snowy Plains and Rocky
Highlands, with continuous climate-driven terrain and vegetation transitions.
Original Sand/Snowy Ground blocks are available from the inventory palette in
both old and new worlds. F3 shows the current biome. Existing generators1–4 and
all saved edits stay authoritative; no world migration is performed. Y remains
[-16,32). [Algorithm and stable IDs](docs/WORLDGEN.md),
[actual screenshots, measurements and Void Fish acceptance](docs/performance/slice25/README.md).

## Terrain Generation v2 (Slice 24)

Slice24 introduced broad building plains, rolling hills and connected ridge
regions using bounded integer-only local generation, with manifest v5 pinning
generator v4. Existing v1–v4 saves keep their original blocks, generators and edits; no
migration occurs. Vertical bounds remain Y[-16,32), so mountains are modest uplands.
[Algorithm, compatibility and vertical limits](docs/WORLDGEN.md),
[measurements, actual captures and native acceptance](docs/performance/slice24/README.md).

## Current prototype

- Deterministic seeded terrain, rolling hills/valleys, a walkable cave network with surface entrance, and blocky trees.
- 16³ chunks streamed in a **65,536×65,536×256** new-world rollout with local generation and regional saves; configurable load radius, bounded background generation/meshing and cache eviction.
- Twenty-two original 16×16 tiles for terrain, three tree species and cutout ground plants, using one shared nearest-filtered atlas.
- Persistent 20-minute day/night cycle, procedural square sun/moon, sparse stars and matching terrain fog.
- Placeable, persistent standing/wall torches (hotbar 6) with worker-based voxel block light.
- Derived 0–15 voxel skylight: dark roofs/caves, gradual entrance falloff and background updates after edits.
- At most one opaque terrain mesh, one translucent water mesh and one optional cutout plant mesh per rendered chunk; hidden cube faces are removed across chunk boundaries.
- Mouse look, responsive yaw-relative WASD walking, Ctrl sprint, Shift crouch with safe ledges, grounded jumping and safe respawn.
- Fixed 60-Hz engine-independent AABB physics, wall sliding and interpolated camera movement.
- Precise five-block targeting, visible target outline and inventory-backed click-to-break/place.
- Original first-person right hand, textured selected block and subtle movement/action animation.
- Persistent nine-slot hotbar and 27-slot inventory, stacks up to 64, original pixel UI and atlas icons.
- Engine-independent raycasts and validated edits; authoritative blocks change immediately and connected dirty meshes update together off-thread.
- Versioned legacy snapshots / new-world identity and edit overlays, F5 saving, 30-second dirty-only autosave and final save on normal window close.
- Checksummed files, recoverable replacement with a previous-generation backup and an exclusive world lock.
- Coordinate, collision, targeting, mutation and rendering regression tests.

This is **v0.1 / slice 39**. **World edits, inventory, selected hotbar slot and world time survive restart.** Further coordinate expansion, crafting and richer world generation remain future work. Walking is the default and there is no debug-flight mode. One-block terraces require jumping; automatic step-up is not implemented. See [roadmap](docs/ROADMAP.md) and [architecture](docs/ARCHITECTURE.md).

## First-person hand

A single rectangular arm cuboid appears for empty slots; selected blocks appear
on their own, with the original atlas's correct faces. Proportions and motion are
visually calibrated against Java1.21.1's wide standard arm. Walking/sprint,
crouch, jump/landing and click gestures animate only the viewmodel; targeting
and physics stay unchanged. Menus/free cursor hide and reset it. One overlay
view prevents wall occlusion and keeps the existing UI in front; twenty retained item
meshes share the original atlas. See [rendering/resources](docs/VIEWMODEL.md)
and [validation](docs/VALIDATION.md).

![Revised first-person grass block](docs/images/slice12-revised-block.png)

![Revised single-cuboid empty arm](docs/images/slice12-revised-arm.png)

## Main and pause menus

RustCraft starts at its original pixel title screen. **Spielen** opens world
selection: create named worlds with numeric/random seeds, select/play, rename,
inspect errors and confirm reversible archive. Every world has separate blocks,
inventory, hotbar, journals and locks under `worlds/<ID>/`. Legacy single saves
remain visible and require an explicitly confirmed complete-copy import.
Opening the title alone does not touch saves.

Escape closes inventory first, then opens Pause. Returning to title saves,
drains workers, removes session resources and releases the lock before another
world can load. A save failure retains changes and offers retry.
See [world structure, migration, controls and Void Fish / Windows tests](docs/WORLDS.md)
and [session architecture](docs/MENUS.md).

## User settings (Slice 15)

Title/Pause → Options provides persistent vertical FOV (including78°),
mouse sensitivity/inversion, complete key bindings, live radius1–4, VSync,
window size and windowed/borderless with timed rollback. Apply saves separate
user preferences; worlds and inventory keep their own identities.
See [settings format, limits, Fish/Windows tests and stacked PR workflow](docs/SETTINGS.md).

## F3 and gameplay polish (Slice 19)

F3 shows smoothed FPS/frame time, authoritative world/block/chunk/local positions,
facing, render distance, resident chunks and retained terrain mesh slots. It uses
our original pixel glyphs and bounded updates. Inventory keeps the world running;
Pause and its Options page show the frozen world through a 45% dark scrim.
Title/catalog/options from title retain their opaque background.
See [Slice 19 controls, measurements, screenshots and native checklist](docs/DEBUG_GAMEPLAY.md).

## Water gameplay (Slice 22)

Use Empty/Water Buckets from the E inventory item palette. Sources spread, fall,
recede after collection and wash away floor/wall torches into persistent items.
Mining targets solids through water; blocks can displace it. Buckets have original
pixel icons and thin held-item models. Flow spans seven horizontal levels;
hold Jump to swim upward. Pause/Options/focus freeze flow; inventory continues it.
Existing worlds receive no automatic
inventory refill; legacy item7 has an explicit CONVERT7 button. See
[mechanics, saves, limitations and Void acceptance](docs/WATER.md).

## Persistent day/night (Slice 21)

A saved per-world clock advances at fixed 60 Hz: 24,000 logical units in 20 minutes.
Inventory runs it; Pause, Options and focus loss freeze it. The sun rises east,
the moon and sparse stars appear at night, and torches retain their light.
Time changes two shared material uniforms without relighting or remeshing terrain.
F3 shows day/time/daylight. See [architecture, eight matched screenshots, costs,
format compatibility and native tests](docs/DAY_NIGHT.md).

## Sky and distance fog (Slice 18)

The daylight sky transitions from blue overhead to a light horizon. Terrain fades
toward the same color beyond a radius-dependent clear near field; dark caves
retain their lighting. UI and the hand remain clear. See [implementation, matched
images, software measurements and native acceptance](docs/SKY_FOG.md).

## Voxel skylight

Open vertical sky supplies level15; solid blocks, including leaves, occlude it.
Scattered light loses one per step. Roofs and caves are darker; mining openings
lets light enter and sealing them removes it again. A small cave brightness floor
keeps textures recognizable. Subtle vertex ambient occlusion adds depth to corners
and tree bases while preserving directional face shading and greedy correctness.
See [AO rules, measurements and native acceptance](docs/AMBIENT_OCCLUSION.md).
Torches emit a separate level-14 block-light field; terrain uses the stronger of
skylight and block light. Time scales only the sky contribution in the shader; torches stay bright at night.
See [Slice21 clock, screenshots, measurements and native testing](docs/DAY_NIGHT.md).
Celestial shadow maps remain deferred.
See [Slice 20 rules, matched screenshots, measurements and native testing](docs/TORCHES.md).

![Closed original test tunnel](docs/images/slice10-cave-closed.png)

![Same tunnel with one roof block removed](docs/images/slice10-cave-open.png)

Lighting is derived from actual blocks in a bounded full-height neighborhood,
computed with meshing on a worker. Unknown regional data never becomes luminous
Air. Cached exact light samples avoid rebuilding unchanged meshes; old complete
meshes remain until a coherent replacement is ready. World/player save formats
and frozen generators are unchanged. See [lighting contract](docs/LIGHTING.md)
and [CPU, RAM, mesh and frame measurements](docs/VALIDATION.md). Lighting adds
CPU work and 42.1% terrain vertex/index payload; the unlit material removes the
old global light washout. Native GPU performance still needs acceptance.

## Inventory and hotbar

Nine hotbar slots remain visible at the bottom. E opens three additional rows of
nine slots. Original pixel frames and numerals reuse our own terrain atlas for
icons; no external UI/font images are required. New player inventories start with
64 each of grass/dirt/stone, 32 each of wood/leaves/torches, one Water Bucket
(slot 7) and 16 Empty Buckets (slot 8). Mining collects blocks;
placing consumes the selected stack. A full inventory rejects mining without
changing the block. Water-destroyed torches produce persistent, collectible item drops. Open E for
the small item palette, including Empty/Water Buckets. Crafting remains deferred.

![Original Slice-9 inventory and held stack](docs/images/slice9-inventory.png)

See [inventory controls, architecture and recovery limits](docs/INVENTORY.md).

## Original retro textures

Grass has separate turf tops, grassy dirt sides and dirt undersides. Upright logs
use bark on walls and end-grain on both ends. Stone and opaque leaves have their
own tiles. The original eleven authored 16×16 grids use restrained earth/foliage palettes;
no external texture pack or Minecraft image was used. Art, editable source and
standard-library generator are **MIT OR Apache-2.0**: [asset provenance](assets/terrain/README.md).

![Original Slice-8 terrain, software-rendered X11](docs/images/slice8-terrain.png)

A single embedded 128×192 sRGB atlas/material serves all chunks, with eight texels
of extruded padding per tile, nearest sampling and one mip. Chunk meshes retain
face culling and async updates; greedy quads repeat each block tile using terrain-only UVs and an embedded shader.
Separate sky/block/AO contributions share the existing COLOR attribute; uncompressed terrain vertices use 56 bytes. Inventory icons share that image. Intentional distant pixel shimmer is
a consequence of nearest LOD0 sampling. See [texture contract](docs/TEXTURES.md)
and [measurements/limits](docs/VALIDATION.md).

## Build and run on Linux

Install [rustup](https://rustup.rs/) and a C/C++ toolchain. The repository selects **Rust 1.99.1** (including rustfmt and Clippy) through `rust-toolchain.toml`; Cargo installs it when needed. Bevy is pinned to **0.20.0**, and `Cargo.lock` records the dependency graph.

On Void Linux **glibc** x86-64:

```sh
sudo xbps-install -S base-devel pkgconf libX11-devel libxcursor-devel \
  libXi-devel libXrandr-devel wayland-devel libxkbcommon-devel
# For a supported AMD GPU:
sudo xbps-install -S vulkan-loader mesa-vulkan-radeon
```

On Debian/Ubuntu:

```sh
sudo apt-get update
sudo apt-get install -y build-essential pkg-config libx11-dev libxcursor-dev \
  libxi-dev libxrandr-dev libxkbcommon-dev libwayland-dev libvulkan-dev
```

Use a working X11 or Wayland desktop session and a supported graphics driver. The Linux package names can vary by distribution. See [platform details](docs/PLATFORMS.md), including Windows prerequisites and experimental targets.

From the repository root:

```sh
cargo run --locked -p rustcraft
```

The first Bevy build can take several minutes. To limit CPU and memory consumption, use `CARGO_BUILD_JOBS=4 cargo run --locked -p rustcraft`. The original atlas is embedded; no external asset folder, image decoder, Python runtime, service, credentials or environment file is required. Closing the window exits the application.

In the prepared Codex cloud machine, first run `. /workspace/setup/env.sh` in each shell. A cloud build alone does not establish native graphical compatibility.

## Controls

| Input | Action |
| --- | --- |
| First left click after release | Capture/hide the mouse and resume; does not break/place anything |
| Left click while captured | Break the targeted block (one block per click) |
| Right click while captured | Place the selected block on the target face |
| 1–9 / mouse wheel | Select hotbar slot; wheel wraps, up selects previous |
| E | Open/close inventory; free cursor, block gameplay input, keep physics running |
| Inventory left / right click | Pick/place/merge/swap / take rounded-up half or place one |
| Shift + inventory left click | Transfer between main inventory and hotbar, merging first |
| Escape | Close inventory first; otherwise open/close Pause |
| Window focus loss | Release mouse and pause; explicitly resume after returning |
| Mouse | Look around; pitch is clamped |
| W / A / S / D | Walk relative to horizontal view direction |
| Space | Jump; hold to jump again after each landing |
| Left Ctrl / double-tap W | Sprint; Ctrl held, or second W held after two presses within 250 ms |
| Left Shift | Sneak/crouch and guard supported ledges (hold) |
| R while captured | Respawn on safe ground near the starting area and reset view/velocity |
| F3 while playing | Toggle the pixel debug overlay without releasing the mouse |
| F5 while focused | Save world and inventory, including with inventory open or mouse released |

The 0.6×1.8-block player spawns on or just above safe solid ground, with eyes 1.62 blocks above the feet. Walking accelerates toward 4.317 blocks/s; sprinting toward 5.612 and sneaking toward 1.295 blocks/s. Continuous sprint-jumps gain a bounded run-up bonus up to 6.4538 blocks/s. Sprinting smoothly widens the current base FOV by 9%. Shift lowers the body to 1.5 blocks and the eye to 1.32; standing requires headroom. Sneak guards supported ledges, but jumping or removing support still permits falling. See [movement tuning and limits](docs/MOVEMENT.md). Falling one chunk below the world floor automatically respawns the player (v6 Y=-80; historical Y=-32). Escape or focus loss pauses the local simulation, including gravity; choose Fortsetzen or press Escape to continue. Inventory keeps gravity, collision and normal damping running at fixed 60 Hz. Pause/settings and focus loss freeze physics. Inventory/focus/capture/respawn reset double-W detection; modal-held movement and jump keys must be released before reuse.

The center crosshair aims at blocks within five blocks of the displayed eye. A black outline marks the current target; the hotbar frames the selected slot and shows actual counts. Empty clicks and empty selected slots do nothing. Placement can replace water cells; colliding blocks cannot intersect the current/displayed player body. Torches require a loaded solid floor or clicked wall, allow walking through them, and use selection bounds matching their shaft and tip. Horizontal face clicks mount a torch on that wall; underside placement is rejected. Mining a support also collects all attached torches; if the complete item set cannot fit, the entire action is refused. Ordinary held blocks retain their original Slice20 pose; torches have a modest lift and left lean. Simultaneous buttons prioritize breaking. Closing inventory returns a held stack only if it all fits; otherwise NO ROOM keeps it open. Outside clicks never discard items. Normal application close saves a held stack and restores it with inventory open next time.

Generator6/7/8 regional worlds permit edits within **X/Z [-32768,32768), Y [-64,192)**. Existing regional generators3–5 keep Y[-16,32). Legacy v3 worlds retain **X/Z [-64,64)**; v1/v2 snapshots retain **X/Z [-32,32)** with the same Y bounds. Outside the corresponding box, edits are rejected. Pending chunks temporarily block collision/rays and reject edits until ready; they are never treated as a hole in the floor. R preserves edits/inventory and finds clear sky-exposed ground near the starting area, avoiding tree tops and unsupported columns. Loading uses the same search; player position and velocity are not saved.

Movement speed is independent of diagonal input. Mouse sensitivity does not depend on frame time. The window title also lists the essential controls.

## New worlds and seeds

Create worlds in **Spielen → Neue Welt**. A decimal unsigned 64-bit seed is
validated before creation; an empty field generates a fresh stored seed.
`RUSTCRAFT_WORLD_SEED` optionally prefills that form and never changes an existing
world. New worlds use generator v9; generators v1–v8 for historical saves remain frozen.
Display names can repeat; internal directory IDs are unique and never renamed.
See [safe multi-world management](docs/WORLDS.md).

Terrain uses coherent height variation with grass/dirt/stone layers. Generator7 caves form winding local networks, deeper chambers and uncommon routed surface entrances. Historical generators retain their original periodic tunnel/ramp geometry. Trees use supported 4–5-block trunks and simple crowns. Wood and leaves are both **solid and opaque**; there is no leaf decay, leaf transparency, ore distribution or emitted light from generated blocks. The outer terrain is a finite cut-off edge; falling below the world respawns you safely. The historical demo remains a library test fixture.

New v5 worlds save **seed + generator version + world identity** in a manifest and all edits in regional overlays, including explicit Air. Unmodified chunks reproduce locally from that identity. Loaded chunks and clean region maps are disposable caches; unsaved region maps remain pinned in RAM until successfully saved. v1/v2 saves remain full snapshots with no seed metadata and never gain generated terrain. The [generation contract](docs/WORLDGEN.md) explains deterministic arithmetic, limits and future extension.

## Streaming and compatibility

A confirmed new-world creation produces a **v5 regional world** with generator v9 and
X/Z [-32768,32768), Y [-64,192). There is no map-sized startup allocation.
`RUSTCRAFT_LOAD_RADIUS=1`, `2` (default), `3` or `4` selects a radius independently of
world extent: at most400 ready chunk descriptors by default,1296 at radius4.
Uniform Air/Stone descriptors allocate no voxel arrays; mixed chunks materialize
on demand. Historical streamed three-slab worlds keep75/default and243/max descriptors
(finite horizontal bounds can clip this further). Distant voxel data,
meshes, GPU assets and clean regional overlays unload. Spawn is not pinned.

One background terrain worker loads regional edits, locally generates new columns
and builds meshes. Cached edits use coalesced connected dirty batches; nearby
changes precede new loading, and motion favors forward work within near rings.
Current local dependency tokens prevent stale/partial seam publication without
rejecting unrelated work. Physics sees edits immediately; presentation may lag
by a worker job. Pending/failed chunks are safe solid barriers and reject edits.

Physics and targeting keep f64 world coordinates. A floating render origin keeps
meshes, camera and bitmap feedback precise at distant positions. The title reports
world position, resident/pending/dirty work, seed/version and radius. R/void reloads
an evicted origin and waits before finding clear ground from actual saved edits.

**Existing v1/v2 worlds remain finite 64×64 full snapshots; existing v3 worlds
remain 128×128 with generator v2.** They keep their exact blocks, removals and
saved identities. No automatic migration/expansion exists. A newly created world is
required for the larger mode. `RUSTCRAFT_START_CHUNK=x,z` optionally starts a v4
session in a distant chunk; it is ignored for historical modes. R still returns
to origin, and player position is not persisted.

## Saving, loading and recovery

Data locations stay platform-specific: Linux uses an absolute XDG_DATA_HOME under
`rustcraft`, otherwise `$HOME/.local/share/rustcraft`; Windows uses LOCALAPPDATA
under `RustCraft`, falling back to APPDATA. Override either with an **absolute
RUSTCRAFT_DATA_DIR root**. Active worlds live under `worlds/<ID>/`; legacy
root-level saves remain available through confirmed copy import. See [WORLDS](docs/WORLDS.md).

F5, 30-second real-time autosave and normal-close saving remain available. New
worlds save their identity even before edits. Four dirty regions request an early
pressure save. At eight dirty regions, changes in another clean region are
rejected until saving succeeds; dirty data is retained while its graphics unload.
The panel shows yellow `SAVING...`, green `SAVED`, red `SAVE ERROR - F5 RETRY` or
`LOAD ERROR - F5 RETRY`. A final-save error keeps the window open for retry.

For regional v4/v5, `world.rcw` is a fixed **64-byte identity manifest**, not the whole world.
Only dirty64×64 region overlays are saved under sharded `regions/` paths, with
identity-dependent height and a196,608-record cap per region.
They include explicit Air and validate identity, coordinates, sizes and checksums.
Each changed region uses synced temporary/backup/rename replacement with one
`.rcw.bak` previous generation. Saving is atomic **per file**, not one transaction
across all regions. Partial failures retain every dirty in-memory region for
retry; identical retries preserve the older backup. The unchanged manifest does
not rotate on each save. See [the full byte/failure contract](docs/SAVE_FORMAT.md).

Back up the **entire data directory with the game closed**. Copying only the v4
manifest does not back up regional changes. Never delete a live `world.lock`;
the OS lock prevents cooperating instances overwriting a world. Unknown/corrupt
files are preserved, never automatically replaced with generated terrain or a
backup. Region errors stop spawn loading or leave a visible safe pending frontier.

Slice 9 adds checksummed `player.rcp`, immutable `player-world.rcid` and a temporary
`session.pending` redo journal without changing world formats v1–v4. A save worker
captures world edits and inventory together, syncs the intent before changing
world files, then commits player state. Known valid pending saves complete before
gameplay on restart. Corrupt, foreign or missing initialized player data stops
loading rather than granting new items. See [format](docs/SAVE_FORMAT.md).

For recovery, close all instances and preserve the complete damaged directory,
then restore a **complete consistent directory backup**, including every region,
player file, identity and pending journal. Per-file `.bak` files are not a whole
world rollback; never restore an old player alone or remove a pending journal to
dismiss an error. Do not run older clients against inventory-enabled directories;
test those against separate copies. Forced termination can lose changes newer
than the captured save; this is save-level redo, not a per-click journal or an
absolute power-loss guarantee. [Initialization and recovery limits](docs/INVENTORY.md#recovery-limits)
describe the deliberately conservative failure behavior.

## Safe Void Linux / Windows tests

Use the [Slice14 Fish and PowerShell instructions](docs/WORLDS.md#void-linux-glibc--fish-acceptance).
They use isolated roots and cover A/B/A without restarting, complete-copy legacy
imports, naming, archives, paging and save/restart. Never delete a real save to
switch worlds. Preserve full closed-directory backups including all sidecars.

## Greedy terrain geometry (Slice 16)

Compatible visible faces now merge into rectangles while keeping exact skylight
and per-block texture repetition. See [algorithm, benchmarks and visual checks](docs/GREEDY_MESHING.md),
including CPU regressions and native acceptance limits. Gameplay and save formats
are unchanged.

## Development checks

```sh
cargo fmt --all -- --check
cargo clippy --locked --workspace --all-targets -- -D warnings
cargo test --locked --workspace
cargo build --locked --workspace
```

Run only the engine-independent voxel and physics tests with `cargo test --locked -p voxel_core`. Client tests exercise actual Bevy scene/input/fixed schedules without initializing a GPU or window, including frame-rate comparisons at 30/60/144 FPS. They do not substitute for real input/rendering checks.

The [validation report](docs/VALIDATION.md) records the executed checks and remaining platform coverage.

[Manual acceptance checks](docs/PLATFORMS.md#slice-10-lighting-test-fish) cover save/restart, inventory, the visible scene, pointer capture/release, focus changes and platform behavior. CI checks Linux and Windows compilation, formatting, Clippy and unit tests; it does not establish GUI compatibility on Void or Windows.

## Licensing and development policy

Project-authored source code and documentation are **MIT OR Apache-2.0**; see [LICENSE-MIT](LICENSE-MIT) and [LICENSE-APACHE](LICENSE-APACHE). Third-party dependencies and artwork keep their own licenses. See [dependency and asset inventory](docs/THIRD_PARTY.md).

The source repository is public; keep `main` stable. Develop features on topic branches and submit pull requests for review. Publishing packaged game releases is a separate decision. No proprietary game source, textures, sounds or logos are included.
