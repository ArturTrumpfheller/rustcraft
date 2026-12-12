# Design and investigation

## Starting point

On 12 December 2026 the remote default branch and the merge base of #59 were
both the Slice 42 merge, 1f60f01. There were no intervening main commits to
integrate. The feature branch starts there. The Slice 43 brief and the PR
description supply the acceptance goals. I found no separate open Slice 43
issue. The highest priority was to replace the frequent short steep formations
with convincing regional structure, retaining occasional dramatic mountains,
the existing ecology and water, full historical reproducibility and streaming
performance.

The inherited generator 16 uses terrain from 13. Its erosion field assigns
a height budget to two cross-faded stacks of signed elongated ridges.
The shortest wavelengths (24 and 56 blocks) can move the *entire* ridge
response. A small change in ridge phase can therefore change the height by
many blocks. Near the upper slopes, the surface density band can add a
second source of local roughness. The signed field and bounded density band
do make it possible to have a cliff or a genuine overhang.

I inspected [Horizon at the pinned revision](https://github.com/horizon-rust/horizon/tree/0de893227f0dc4ad7bbbedee37744e007df04151),
including the density registry and terrain fill under crates/horizon-world,
and terrain_noise, nested splines and sampling under crates/horizon-core.
The transferable ideas are shared coordinates, displacement before evaluation,
smooth terrain responses, separating the vertical signal from horizontal fields,
and reusing expensive samples within bounded contexts. Horizon's registry
compiler, full-height fill and aquifers solve a larger problem. RustCraft has a
sea datum of 2, ceiling 192, known water features and a versioned save contract.
I kept its fixed-point sampling and local solver. This investigation was a
source inspection. The upstream executions described by #59 were not rerun
here. The workspace tests still check the attributed cave primitives against
the repository's executed reference vectors. No Minecraft or Horizon output
parity is claimed.

Before looking at #59's implementation I chose a separate field for broad dry
valley corridors crossing warped mountain belts, plus a shared absolute
sampling grid. Simply removing a short octave would leave one scaled family of
landforms. Explicit mountain centers risk concentric or repeated formations.
A global erosion simulation would introduce costly catchment boundaries, large
retained state or a second global generation phase. Local continuous fields
allow isolated point sampling and arbitrary chunk order.

## What differs from #59

Generator 17 is a strong comparator. It evaluates a shifted isotropic ridge
signal, folds it at prescribed magnitudes, and feeds the folds into nested
Hermite responses selected by erosion and distance inland. Its factor-dependent
density gives upper ridges real recesses. It has excellent numerical fixtures
and a considerably larger reference and cave study. The central 16-grid
measurements here independently reproduce its reported narrow-valley counts
and gentle and rugged fractions, including the baseline. Its synthetic
terrain classes are useful for comparing two RustCraft versions. They cannot
establish human preference or correspondence with another game.

Folding allows ridges on both sides of one contour, so nearby high and low
points can inherit the same phase. Generator 18 separates the broad depression
from ridge position. The competing implementation also retains relatively
expensive point evaluations outside the 20×20 profile grid, eager cave bands
and two overlapping cave plans for roots and chunks. These choices keep #59
simpler. The new implementation trades some indexing complexity for fewer
density evaluations. Results and cases that favor #59 are in the report.

## Terrain arithmetic

All wavelengths are in blocks. World X/Z are rotated by the 3-4-5 rotation
using widened integer products. The continental field keeps the old noise
phases. A monotone Hermite shelf runs from a deep sea floor to the interior,
with 132/52-block irregularities centered near the shore. Erosion uses independent
880/400/184 wavelengths. Two correlated coordinate shifts bend the divides at
544 and 172 blocks. The cross-range and along-range wavelengths are 212×620,
108×270 and 52×119, with a slow blend toward the perpendicular grain. Only
the largest scale carries five eighths of the weight.

Signed weirdness sets the elevation of the divides. A separate 450/196-block
field cuts across them. Its smooth response leaves a bottom around the zero
contour where approximately one quarter of the divide height remains, so a
high pass need not drop to the sea. Erosion blends a separate foothill surface
into that upland surface. Rolling fields remain over the interior, and only
high, inland, little-eroded shoulders receive strong fine detail and the
full 12-block density envelope. The rational summit compression starts at
134 and asymptotically approaches 164 before displacement. Natural trees and
plants retain their own headroom rules. This is a geometric model of valleys,
without a simulated drainage network or a guarantee of downhill water.

The first development pass on seed 42 had Y99 of 90, gentle land 35.55% and
rugged land 14.37%. Inspection showed weak mountain presence and interrupted
plains. I increased relief selectively on the shoulders, shortened the erosion
transition into full uplands and reduced short undulations on plains and along
the shore. The final values at that seed are 101, 38.99% and 16.55%. The two
new validation seeds were evaluated after the terrain parameters were fixed.
A later test refinement sampled more densely to detect rare solid-air-solid
profiles. Geometry stayed fixed.

## Data flow and performance

* The scalar field is sampled at absolute multiples of four, including at
  negative coordinates. Bilinear Q12 interpolation precedes the spawn guard.
  A direct-mapped thread-local table holds 256 entries keyed by full seed
  and signed lattice coordinates. Aliases evict entries. Each lookup checks
  the key, so the sequence of visited worlds cannot affect the value. On this
  target the table consumes about 10 KiB per participating thread outside
  the heap counters. A cold 20×20 window aligned to a chunk and its rim
  needs 49 macro nodes. Height probes, elevation, water admission and shore
  queries can reuse the same nodes. An isolated off-grid point can require
  four evaluations. The bounded surface profile still uses the original
  trilinear density evaluator and the same solid-bit contract.
* The 18×18 rim retains dry geology, the final hydrology bed, slopes, climate,
  materials and ecology. Low-pass biome elevation samples the same versioned
  offset on a 32-block grid. Wet identities require real water. Ocean probes
  use the exact unmodified top and preserve the special starting shore.
  The water solver, bed and bank seal and complete-feature admission stay
  in place. Valley geometry alone creates no river. Vegetation still checks
  every accepted root and the full support footprint.
* The original sampler already reused its plan across 16 vertical chunks.
  A pilot of #59 showed much larger elapsed costs in dense cave bands than
  in water planning. At the plains location a representative 3.72 ms column
  included 2.03 ms building cave lattices, 0.23 ms building the surface
  profiles and 0.016 ms in the hydrology plan. Pilot clocks overlapped builds
  and are diagnostic only. See [the B pilot](raw/pilot-b.csv) and [the early C pilot](raw/pilot-early-c.csv). Their lattice timers measure different scopes (building whole B bands and computing individual C vertices). The C pilot also predates the shared root plan. Exclude both pilots from comparisons. The final runs use separate, matched instrumentation.
* A density band for the old 18×18 plan produces 7×7×5 vertices, including
  both planes at the ends. An isolated root query could force an entire
  wider band as well. In v18 a point needs at most eight vertices, and an
  interior vertical slab needs at most 5×5×5, sharing 25 with the next
  slab. A plane is allocated on first touch. Each vertex is initialized once
  in the sampler. A 26×26 plan has 9×9 slots per plane and at most 65 planes,
  including the boundary at Y192. Unused slots cost memory but no noise.
  All eight corners and the conservative cell rejection are shared across
  the 64 voxels of an active cell. Cached and eager evaluation use the same
  arithmetic, including interpolation order.
* [Issue #60](https://github.com/ArturTrumpfheller/rustcraft/issues/60)
  correctly flags two different footprints. V18 extends its cave footprint
  by four cells per side (two for root locations and two for support).
  The extra hydrology neighbor can reach five. Vegetation borrows the same
  cave plan and retains its separate water geography for the wider rim.
  Eagerly expanding the old density grid would have increased bulk work.
  The versioned height initializer supplies both exposure-first carvers
  and bulk density. The plan reads uncaved tops and central differences,
  independent of final water projection. The caves remain the dry v16
  composition. Cover changes can affect their occupancy and entrances.
* The lighting halo, snapshot isolation, edited overlays, worker count,
  scheduler, caches of finished chunks, compaction and main-thread
  publication are unchanged. Lighting still needs full-height sources.
  A mesh operation may reuse pristine source columns, while authoritative
  edits and loaded columns take precedence. No separate lighting scratch,
  point-carver index, debug biome batching, or scheduler-copy change was
  bundled from issues #61–66. Generation performance does not imply a
  change in GPU cost or a fix for every source of frame spikes.

## Compatibility

Regional creation selects 18. Generator 17 is reserved for the incompatible
#59 candidate. A 17 manifest fails closed instead of being silently reinterpreted.
Use the #59 build for its experimental saves. Generators 1–16 and their
authoritative edits retain their original identities. No manifest, journal,
block or item number, asset, world limit or render setting changes. No
historical fixture was regenerated. The new CSV pins 20 complete columns and
their center biome. The eager oracle checks sparse interpolation, signed
halo coordinates and both initialization orders. Additional tests exercise
all fifteen ecosystems, reverse/concurrent vertical sampling, cache aliases,
real edits, lighting, save/reopen, supported plants, water, and rare recesses.
