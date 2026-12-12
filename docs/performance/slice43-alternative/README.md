# Slice 43 · Independent terrain alternative

[Side-by-side gallery](comparison.md) · [Terrain and caves](geography.md) ·
[Runtime](performance.md) · [Design](design.md) · [Checks](validation.md) ·
[Reproduce](reproduce.md) · [Raw observations](raw/)

| Arm | World generator | Exact implementation commit |
|---|---|---|
| A · Merged Slice 42 | 16 | [1f60f01a50f44c6d4acab613ec45845c4ef04a30](https://github.com/ArturTrumpfheller/rustcraft/commit/1f60f01a50f44c6d4acab613ec45845c4ef04a30) |
| B · [PR #59](https://github.com/ArturTrumpfheller/rustcraft/pull/59) | 17 | [71b75c10229a4ca84fadf7b14ae9b0938bdb0418](https://github.com/ArturTrumpfheller/rustcraft/commit/71b75c10229a4ca84fadf7b14ae9b0938bdb0418) |
| C · This branch | 18 | [b15a2af8b51450e3095feb9de338ca01da04d8fe](https://github.com/ArturTrumpfheller/rustcraft/commit/b15a2af8b51450e3095feb9de338ca01da04d8fe) |

A is the direct parent of C and the merge base with B. No intervening
changes on main were present at comparison time. The later evidence commit
does not change game code. All three builds use the locked dependencies
and the same host. Only C selects 18 for new worlds. It keeps 1–16 and
rejects experimental ID 17 to protect saves from the incompatible branch.

## What changed

C builds warped divides with two directions of grain. An independent field
gives the valleys broad floors, with stronger density detail restricted to
high shoulders. Absolute four-block samples feed both the local sampler and
standalone queries. A shared, demand-driven cave plan supplies tree support
checks and all vertical slabs. Existing water, biome rules, editing,
lighting, streaming and playable radii remain in place.

## Comparison

| Metric | A | B | C |
|---|---:|---:|---:|
| Held central gentle land | 22.96% | 40.31% | 37.88% |
| Held central rugged land | 39.37% | 22.28% | 18.52% |
| Held central Y99 | 116 | 105 | 89 |
| Held valley width, blocks | 112 | 128 | 144 |
| Held narrow deep transect minima | 325 | 53 | 10 |
| Distant rugged land | 41.62% | 18.20% | 22.92% |
| Visible entrances in 36 windows | 70 | 43 | 34 |
| Entrances connected to deep cavities | 19 | 14 | 21 |
| Supported routes at entrances | 7 | 5 | 2 |
| Warm full column P50, ms | 4.754 | 3.980 | 1.855 |
| Warm raw chunks/s | 3,179 | 3,875 | 8,138 |
| First shared shore column P50, ms | 4.206 | 4.059 | 4.766 |
| Following shore columns P50, ms | 3.394 | 3.716 | 1.594 |
| Warm generation peak live bytes P50 | 74,463 | 66,566 | 89,288 |
| Streaming P50 / P95 / P99 at radius 4, ms | 347 / 737 / 1,064 | 347 / 656 / 759 | 232 / 520 / 635 |
| Coastal streaming P95 at radius 4, ms | 644 | 749 | 497 |
| Main install P95, ms | 0.986 | 0.834 | 0.898 |
| Worker CPU P50, ms | 5.38 | 5.19 | 3.49 |
| Software-rendered FPS, static plain | 11.31 | 11.70 | 11.77 |

Streaming here measures request to CPU publication. Timing percentiles pool
the repeated scripts. Geography uses four development and two validation
seeds plus distant windows. The held rows use the two central validation
squares. The sparse survey and local cave graphs are proxies with different
sample units. The [method](reproduce.md) explains the distinction.

## What the camera shows

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![A broad floor](captures/broad-floor-16.png) | ![B broad floor](captures/broad-floor-17.png) | ![C broad floor](captures/broad-floor-18.png) |
| ![A summit](captures/summit-16.png) | ![B summit](captures/summit-17.png) | ![C summit](captures/summit-18.png) |

The first row shows a wooded bowl around an exposed cave on seed 861019.
C has readable slopes leading into the floor. In the second row, seed 42,
B gives the more convincing summit and C fills the view with gray stone.
The [full gallery](comparison.md) includes all seventeen matched views and
two regional maps. These are selected examples, without a human preference
study or a claim of parity with a commercial game.

## Recommendation

**Choose C for further integration, withhold a default-world merge pending
cave access and visual review.** It substantially cuts narrow deep terrain,
warm generation cost and queue latency, including coastal streaming. The
advantage holds on neighboring columns and across both stream orders.
The implementation stays local and leaves gameplay radius and lighting work
intact. The cold shoreline penalty and higher peak requested memory are
specific costs to watch.

B is a credible alternative for players who value long uninterrupted plains
and pronounced ridgelines. It also has lower P95 main-thread installation
cost and more supported entrances in this sample. The cached-source worker
medians and software FPS are close. C's entrances connect to deep systems
often, yet only one window has a supported route. That is the most important
unresolved gameplay risk. A has more supported entrances and remains the
safe shipping choice during review. I would not merge both experimental
generators as successive defaults.

The next decision should use a wider supported-route sample, in-game walks
at the divergent sites and a physical-GPU run through the installation
spikes. Retain the current coordinate and save contracts if addressing
cold scattered water probes or the wider cave plan's memory cost.
