# Timings and resource use

All three revisions ran serially on one Linux VM after compilation. A is
generator 16, B is #59 generator 17, C is generator 18. Lower is better for
elapsed times. Unless otherwise specified the values are P50, in milliseconds.
See [commands, scene definitions and sampling rules](reproduce.md).

## Raw full-height generation

| 1,152 observations per generator | A | B | C |
|---|---:|---:|---:|
| Full column elapsed P50 | 4.754 | 3.980 | 1.855 |
| P95 | 7.887 | 5.423 | 2.747 |
| P99 | 8.748 | 8.234 | 3.632 |
| Max | 25.450 | 59.445 | 14.200 |
| Full column thread CPU | 4.754 | 3.972 | 1.855 |
| Chunks/s from aggregate elapsed | 3,179 | 3,875 | 8,138 |
| Column planning | 1.700 | 1.626 | 0.682 |
| Surface profiles, 20×20 | 0.287 | 0.237 | 0.017 |
| Tree planning | 0.519 | 0.520 | 0.021 |
| Hydrology plan construction with rim | 0.008 | 0.012 | 0.012 |
| Cave carving across slabs | 2.612 | 1.957 | 1.026 |
| Refined cave vertices evaluated | 1,715 | 1,470 | 612 |
| Slowest slab per column | 0.583 | 0.524 | 0.273 |
| Allocation calls | 58 | 53 | 62 |
| Requested bytes | 149,310 | 138,849 | 140,988 |
| Peak live requested bytes | 74,463 | 66,566 | 89,288 |

These are repeated generation calls with warmed generator state, **all 16
slabs**, including air and solid chunks. Column setup includes work outside
the narrow profile and water timers. Root probes can also cause cave work.
Do not add nested medians. C wins the full-column median at all 18 sites
and across all four process orders. Relative to B, the pooled P50 falls
53.4%, with 58.4% fewer refined vertices at the median. C's P50 across
orders ranges from 1.82 to 1.87 ms and B's from 3.82 to 4.10 ms.
B's first two orders have large outliers, including a 59 ms observation.
The qualitative median result does not depend on them.

There is a memory trade. The wider cave plan and lazy plane slots increase
median peak live requested bytes by 34% over B. The per-thread macro cache
also occupies about 10 KiB. B wins on median raw allocation count. At P95
the raw bytes requested over the entire operation fall from 278,222 in B
to 225,596 in C. The peak and cumulative allocation measures answer different
questions.

## Repeated sites and already cached source work

| Scene | A raw | B raw | C raw | A worker | B worker | C worker |
|---|---:|---:|---:|---:|---:|---:|
| Original beach | 3.619 | 4.474 | 1.806 | 1.181 | 1.555 | 1.269 |
| Shared shoreline | 3.344 | 3.813 | 1.469 | 0.910 | 0.913 | 0.922 |
| Summit | 6.497 | 4.815 | 2.640 | 1.963 | 1.070 | 1.741 |
| Valley | 6.128 | 3.405 | 2.690 | 1.389 | 0.874 | 1.474 |
| Held 4137059 | 4.298 | 2.761 | 1.940 | 1.201 | 0.948 | 0.971 |
| Held 861019 | 3.378 | 4.380 | 1.543 | 0.906 | 1.271 | 0.877 |
| All sites pooled | 4.754 | 3.980 | 1.855 | 1.171 | 1.016 | 1.033 |

The prior beach regression reproduces here. B takes 23.6% longer than A
for raw generation. The [images](comparison.md) show that the center of
that column moves from ocean to grassland and back. The added shore site
has a visible coastline in all three arms. Its exact center bed is Y1, Y4
and Y0 respectively. The old beach result on its own would overstate C's
benefit to coastal exploration.

The prepared-source worker reuses terrain in the repository benchmark.
C's median here is slightly slower than B. The lighting medians are
0.579 / 0.502 / 0.511 ms and opaque meshing 0.433 / 0.314 / 0.404 ms.
Median mesh bytes are 295,072 / 233,368 / 305,536. C's summit mesh
alone is 655,960 bytes against B's 233,368, in line with the large visual
difference. Median worker peak requested heap is 940,828 / 717,332 /
881,220 bytes. Cheaper generation cannot remove lighting, meshing or
publication costs for more complex views.

## Uninstrumented neighboring columns

| Fresh generator and 24 neighbors per path | A | B | C |
|---|---:|---:|---:|
| First P50, n=96 | 4.509 | 4.881 | 3.918 |
| First P95 / P99 | 6.904 / 14.342 | 6.063 / 6.499 | 5.230 / 6.433 |
| Original beach first P50 | 4.461 | 4.872 | 4.622 |
| Shared shoreline first P50 | 4.206 | 4.059 | 4.766 |
| Next P50, n=2,304 | 4.190 | 4.066 | 1.815 |
| Next P95 / P99 | 7.151 / 9.060 | 5.693 / 7.307 | 2.674 / 3.092 |
| Original beach next P50 | 3.668 | 4.569 | 1.807 |
| Shared shoreline next P50 | 3.394 | 3.716 | 1.594 |
| Next chunks/s | 3,484 | 3,854 | 8,065 |
| Next max | 58.723 | 20.537 | 114.057 |

On the shared shore C's **first** column takes 17.4% longer than B.
The cold workload pays for a new generator, field initialization and
nonlocal water checks. A separate [node count](raw/cache.csv) gives
43,792 misses in 83,264 first-column lookups (47.4% hit rate) but only
37,204 misses in 891,216 neighbor lookups (95.8% hits). The shared shore
alone costs 3,226 misses on first touch against a median 55 for neighbors.
That points to further work on scattered water-admission probes. This is
a software cache counter, without hardware performance counters or a
controlled breakdown of the cold penalty.

The worst individual traversal is C, seed 861019 at (1179, −919), order 0,
pass 1. The other fifteen C visits to that column took 1.37–3.14 ms. A
also recorded 46.5 ms once at that location. There is no thread clock for
this independent path. The cause of the spike is unresolved and the
observation remains in the distributions.

[Core percentiles](core.csv) · [Traversal percentiles](traverse.csv) ·
[Core resource logs](raw/core.json) · [Traversal resource logs](raw/traverse.json)

## Actual streamed requests

The Bevy CPU harness ran eight scripts at each starting radius twice, in
opposite orders. These include startup, movement, a held worker during
teleport and a radius switch. Timings are measured from request to CPU
publication, **including queue time**, in ms. They do not measure display
latency. See [all percentiles](stream.csv) and [the executable
fingerprints](raw/stream-fingerprints.json).

| Starting radius or scene | A P50 / P95 / P99 | B P50 / P95 / P99 | C P50 / P95 / P99 |
|---|---:|---:|---:|
| 2 | 130 / 281 / 407 | 126 / 258 / 321 | 76 / 178 / 230 |
| 3 | 222 / 521 / 641 | 216 / 426 / 484 | 137 / 316 / 392 |
| 4 | 347 / 737 / 1,064 | 347 / 656 / 759 | 232 / 520 / 635 |
| All | 232 / 631 / 948 | 226 / 606 / 725 | 148 / 444 / 586 |
| Coast, 4 | 329 / 644 / 687 | 362 / 749 / 797 | 222 / 497 / 537 |
| Held seed, 4 | 445 / 783 / 816 | 338 / 615 / 648 | 248 / 449 / 466 |
| Summit, 4 | 607 / 1,148 / 1,239 | 429 / 767 / 805 | 325 / 608 / 663 |
| Gated teleport, 4 | 350 / 594 / 661 | 365 / 620 / 659 | 270 / 580 / 690 |

At radius 4 the P95 falls 20.8% from B to C. In ABC order the pair is
635 / 542 ms, in CBA order 668 / 495 ms. The coastal script reproduces
a B penalty versus A. C reduces that P95 by 33.6% relative to B, although
the original beach coordinate is dry in B. C loses the gated teleport
P99 to both other arms. The absolute queues still last hundreds of
milliseconds. This is a visible risk even with lower per-column CPU cost.

| Pooled stream observations | A | B | C |
|---|---:|---:|---:|
| Published requests | 3,611 | 3,610 | 3,628 |
| Request to ready P50 / P95 / P99, ms | 232 / 631 / 948 | 226 / 606 / 725 | 148 / 444 / 586 |
| Queue wait P50 / P95, ms | 38.0 / 538.9 | 37.9 / 528.0 | 19.6 / 372.5 |
| Worker wall P50 / P95 / P99, ms | 5.45 / 22.30 / 38.31 | 5.23 / 18.75 / 37.02 | 3.51 / 12.11 / 20.52 |
| Worker CPU P50 / P95 / P99, ms | 5.38 / 22.06 / 38.13 | 5.19 / 18.38 / 36.82 | 3.49 / 11.86 / 20.22 |
| Worker CPU / active wall | 98.90% | 98.98% | 98.67% |
| Main install P50 / P95 / P99, ms | 0.080 / 0.986 / 1.227 | 0.375 / 0.834 / 1.203 | 0.090 / 0.898 / 1.238 |
| Main install max, ms | 4.09 | 3.83 | 8.12 |
| Scripted ECS update P50 / P95 / P99, ms | 0.248 / 1.297 / 3.422 | 0.225 / 1.144 / 4.897 | 0.231 / 2.067 / 4.182 |
| Maximum ECS update, ms | 21.26 | 26.78 | 44.84 |
| Source cache hits / misses | 15,441 / 6,327 | 15,438 / 6,325 | 15,520 / 6,348 |
| Cancelled / failed | 12 / 0 | 10 / 0 | 6 / 0 |

Worker CPU / active wall describes scheduled job time. It does not measure
whole-machine saturation. Source cache hit fractions are approximately 71%
throughout. The active job counts differ slightly because jobs can finish,
become obsolete or be cancelled during the real-time scripts. C publishes
slightly more requests. Within each generator, all 24 final world hashes,
chunk counts, voxel storage, surface counts and mesh bytes agree across runs.

A shorter queue does not guarantee smoother updates. Main installation has
a lower median in C than B, but C loses the P95, P99 and maximum. The ECS
P95 nearly doubles from B. Installation batching, mesh payload and worker
completion cadence deserve separate instrumentation. Attributing the spikes
to one of these causes from this trace alone would be speculative.

## Process accounting

| All processes of a kind, summed CPU / wall seconds | A | B | C |
|---|---:|---:|---:|
| Core, four runs | 18.15 / 18.24 | 14.99 / 15.17 | 9.33 / 9.37 |
| Traversal, four runs | 11.08 / 11.13 | 9.99 / 10.04 | 4.96 / 4.97 |
| Streaming, two runs | 40.23 / 43.37 | 38.59 / 42.06 | 25.63 / 30.95 |
| Highest in-process streaming VmHWM, MiB | 94.97 | 74.41 | 84.73 |
| Highest streaming wait4 RSS, MiB | 94.97 | 89.33 | 89.33 |
| Worker-window heap P95, bytes | 1,496,164 | 1,139,460 | 1,395,764 |

The [wait4 series](raw/stream.json) includes child launch and can reflect
the Python launcher before exec. Core and traversal maxima are identical
across arms at 12.45 and 17.25 MiB respectively. The in-process Linux
high-water mark sampled by the client more clearly shows C's extra memory
versus B. At these radii streamed lighting and meshes also matter. C's
maximum retained mesh payload was 33.91 MB versus 27.56 MB for B and
39.99 MB for A.

## Real Bevy frames on software Vulkan

| Static plain, radius 4 | A | B | C |
|---|---:|---:|---:|
| Time intervals after first 30 frames | 189 | 194 | 208 |
| Frame P50 / P95 / P99, ms | 83.16 / 113.60 / 153.11 | 79.31 / 114.21 / 141.01 | 76.81 / 110.70 / 162.30 |
| Max, ms | 185.61 | 151.27 | 347.77 |
| FPS from total intervals / seconds | 11.31 | 11.70 | 11.77 |

These are six separate launches, ABC then CBA. All use the gallery's
production render path, release Bevy and release cores, an unoptimized
gallery wrapper, AutoNoVsync at 1280×720 and the same camera. The gallery
records Time<Real> update intervals after 30 warmup frames, until at least
frame 120 and the elapsed-time guards are satisfied. This explains unequal
counts. See [raw intervals](raw/frames.txt) and [per-launch results](frames.csv).
The slowest C interval was just the second retained frame of one launch.
Pipeline warmup could still matter. The FPS gap between B and C is smaller
than the variation between launches. This is weak evidence for any graphics
difference, especially as the scene is static, simple and CPU-rendered.
No physical GPU, VRAM or interactive frame-time result is claimed.
