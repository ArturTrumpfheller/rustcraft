# Terrain, surface water and underground access

See the [matched Bevy renders](comparison.md) and [sampling rules](reproduce.md).
Columns A, B and C refer to main 16, PR #59 17 and this alternative 18.
The 16-block survey measures the dry surface before water and cave excavation.
Area fractions use comparable windows, but the coastline changes the amount
and location of land.

## Development squares

| Four central windows | A | B | C |
|---|---:|---:|---:|
| Land samples after margin | 698,343 | 688,342 | 667,877 |
| Gentle land | 23.44% | 38.71% | 39.14% |
| Rugged land | 37.72% | 21.70% | 17.16% |
| Land at Y62 or higher | 7.76% | 4.25% | 3.76% |
| Surface Y P50 / P95 / P99 | 18.5 / 66 / 111.5 | 13.5 / 46 / 98 | 13.5 / 45.5 / 95 |
| Local step P99 | 3 | 2 | 1.5 |
| Valley samples | 12,963 | 6,327 | 3,237 |
| Narrow and deep | 603 | 110 | 7 |
| Median depth / width | 20 / 112 | 17 / 128 | 15.5 / 144 |
| Largest gentle patch, million square blocks | 2.04 | 4.22 | 3.41 |
| Largest high patch, thousand square blocks | 242 | 134 | 134 |

## Validation squares

| Two held central windows | A | B | C |
|---|---:|---:|---:|
| Land samples after margin | 356,932 | 360,967 | 341,254 |
| Gentle land | 22.96% | 40.31% | 37.88% |
| Rugged land | 39.37% | 22.28% | 18.52% |
| Land at Y62 or higher | 8.41% | 4.58% | 3.67% |
| Surface Y P50 / P95 / P99 | 19.5 / 68.5 / 116 | 14.5 / 48.5 / 105 | 14 / 45 / 89 |
| Local step P99 | 3 | 2 | 1.5 |
| Valley samples | 7,081 | 3,512 | 1,846 |
| Narrow and deep | 325 | 53 | 10 |
| Median depth / width | 20 / 112 | 17.5 / 128 | 15.5 / 144 |
| Largest gentle patch, million square blocks | 1.72 | 6.74 | 3.44 |
| Largest high patch, thousand square blocks | 205 | 145 | 121 |

| Twelve distant windows | A | B | C |
|---|---:|---:|---:|
| Gentle land | 24.68% | 38.59% | 39.09% |
| Rugged land | 41.62% | 18.20% | 22.92% |
| High land | 10.70% | 3.17% | 6.06% |
| Surface Y P99 | 120.5 | 95 | 102 |
| Valley samples | 2,734 | 956 | 725 |
| Narrow and deep | 146 | 11 | 3 |
| Median depth / width | 21 / 96 | 17 / 128 | 15.5 / 144 |

C gives fewer, broader, shallower cuts. Across all areas only 20 of 5,808
qualifying depressions (0.34%) are narrow and deep, against 174 of 10,795
(1.61%) in B and 1,074 of 22,778 (4.72%) in A. The distinction survives
normalizing by the much smaller number of depressions. This is a strong
specific result for C. It comes with a risk of too little local relief.
On the held central squares C's Y99 falls 16 blocks below B. The best
unbroken plain is also much smaller. Comparing only the four development
seeds would hide these costs. The distant reversal in ruggedness is consistent
with stronger regional contrasts but could simply reflect the small sample.

C still produces 150-block summits. Erosion selects broad shoulders and the
separate valley field can open a low route through them. Their location and
extent matter more to the view than the maximum. Some peaks look like domes,
and a pair of flanks can still form a very steep pass. B's strongest views
read more like a crest against a saddle. See [specific counterexamples](comparison.md).
The gallery and maps support a preference for C's broad floors, with mixed
results on range silhouettes. There was no blinded panel or direct visual
benchmark against commercial games.

## Water, vegetation and biome shifts

All 15 biome IDs occur in each arm. At 110,592 ecology sites per arm, the
aquatic IDs correspond exactly to beds below Y2. Individual biome counts
are in [terrain.csv](terrain.csv). The following are counts of sites,
including the distant squares.

| Sampled surface | A | B | C |
|---|---:|---:|---:|
| Plains | 25,621 | 29,213 | 27,688 |
| Forest | 12,125 | 12,200 | 13,279 |
| Snowy slopes | 6,954 | 3,354 | 3,114 |
| Stony peaks | 444 | 275 | 252 |
| Beach | 573 | 522 | 356 |
| Ocean | 24,953 | 26,678 | 28,278 |
| River | 59 | 141 | 144 |
| Lake | 254 | 553 | 510 |
| All wet | 25,266 | 27,372 | 28,932 |

| Separate complete-block census, 600 columns per generator | A | B | C |
|---|---:|---:|---:|
| Wet locations out of 153,600 | 36,261 | 36,523 | 42,104 |
| Water voxels | 588,609 | 564,496 | 556,833 |
| Ordinary / birch / spruce wood voxels | 375 / 252 / 571 | 532 / 318 / 655 | 565 / 332 / 608 |
| Leaves | 10,305 | 12,679 | 12,838 |
| Plants | 8,341 | 9,183 | 8,814 |
| Water depth or aquatic ID inconsistencies | 0 | 0 | 0 |

This is a fixed spatial grid. Counts of wood blocks depend on tree height.
These numbers rule out obvious disappearance of vegetation in the sample.
C has 4% fewer plants than B, 32% fewer beach samples and more shallow
water. Existing hydrology keeps a conspicuously round basin at the seed 42
lake. A different coastline changes which features are admitted. There is
no claim of equivalent rivers, coasts or underground water redesign.

[Per-window data](raw/geography.csv) · [A census](raw/ecology-16.csv) ·
[B census](raw/ecology-17.csv) · [C census](raw/ecology-18.csv)

## Caves

The full raw volume checksums and the aperture, visibility, navigation
and deep-mask counts reproduce the #59 archive on all 32 overlapping sites
for each of A and B. These are fresh exports. Four further sites use the new
validation seeds. See [cohort totals](caves.csv) and [definitions](reproduce.md).

| 36 fixed windows per arm | A | B | C |
|---|---:|---:|---:|
| Qualifying entrances | 76 | 48 | 34 |
| Visible from a sampled standing position | 70 | 43 | 34 |
| Connected to a deep system | 19 | 14 | 21 |
| Supported route to depth | 7 | 5 | 2 |
| Windows with at least one such route | 5 | 4 | 1 |
| Deep cavity cells | 1,463,245 | 1,305,863 | 1,348,683 |
| Deep geological cells | 11,155,198 | 11,213,677 | 10,043,261 |
| Deep void fraction | 13.12% | 11.65% | 13.43% |

There is a real warning for play. The two routes in C are both in s01-3.
On the first sixteen independent windows A and B each have five supported
entrances and C has zero. On the sixteen primary windows the numbers are
two, zero and two. The four new sites have zero supported entrances in every
arm and no qualifying entrances at all in C. Changing the penetration cutoff
from three blocks to two or four changes C's total by at most one. That does
little to address the much larger uncertainty from location and route censoring.

C exposes fewer superficial holes, and a high fraction of the remaining
entrances connect to large cavities. A connection can be a shaft, abrupt drop
or low ceiling. Even with the same cave fields, changing the elevation and
slope changes the roof, admission, erosion of entrances and possible walking
paths. The underlying deep masks also differ. Neither the sparse-versus-eager
oracle nor the void fraction is evidence for equally easy access. Before
adoption, repeat the supported-route study on larger windows with entrances
near borders followed into neighboring windows. Play through the cases
where B has a path and C has none. If the shortfall persists, change the
terrain coupling near natural carver mouths and rebaseline the candidate
with fresh validation seeds. Do not silently reinterpret released worlds.

[Window plan](raw/sites.csv) · [A apertures](raw/caves-16.jsonl) ·
[B apertures](raw/caves-17.jsonl) · [C apertures](raw/caves-18.jsonl)
