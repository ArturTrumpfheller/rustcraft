# Same world coordinates, three generators

All 51 images are 1280×720 lossless Bevy readbacks. Open an image to inspect
the blocks. A is the last merged generator, B is #59 and C is this branch.
The 78° perspective camera stays fixed in **world space** even where the terrain height or
biome changes. The view looks quite different from a height-normalized flyover.
An eye over the sea in A can be looking directly into a hill in B.

The [camera list](raw/views.csv), [three additional survey views](raw/survey-views.csv)
and [engine logs](raw/cameras.txt) give the positions, direction vectors,
biomes and radii. Independent point queries found air at every camera in each core. All use the same RustCraft gallery, textures, materials,
terrain meshes, lighting, fixed sky and water, without diagnostic lighting.
The batch adapter reuses pipelines across scenes, replaces meshes and cameras,
and waits 95 updates for the first capture and 14 for subsequent ones. These
are real, static in-engine renders under Xvfb with Mesa software Vulkan.
GPU timings, interactive play and streamed pop-in cannot be inferred here.

**Selection.** I searched sampled heights for representative terrain classes
and locations where a common camera had clearance. Most searches start on
seed 42 and use C's ecology or relief. I added a B mountain, a high-exposure A
window, the prior beach benchmark, validation-seed examples and counterexamples.
The final three searches after inspecting the first batch asked for high
opposite flanks, water between low shoulders, and a plains-to-forest change.
Every selected view is shown. This is a deliberately selected contact sheet.
Use the full maps below for frequency and geographical context.

Radius 4 uses ordinary fog. Radius 8 uses development survey fog from 160
to 320 blocks, beyond the rendered footprint. Straight edges and sky behind
the last chunk at that distance are capture limits. Both settings keep a
complete generation and lighting halo. The main fourteen views use debug
Bevy dependencies, the three follow-ups use release Bevy. Both batches use
optimized, uninstrumented voxel cores, with identical builds across each row.

## A broad floor and a large entrance · 861019

This is my strongest example for C. The grass shelves lead down into a
wooded bowl. The entrance anchors the near slope, and the opposing hillside
stays visible. A reads as a cut in a plateau. B has a striking cliff at left
and a high isolated tree. I prefer C's continuous transition from the middle
distance to the right shoulder.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![broad-floor v16](captures/broad-floor-16.png) | ![broad-floor v17](captures/broad-floor-17.png) | ![broad-floor v18](captures/broad-floor-18.png) |

## The pass · 4137059

In C the two walls rise much faster than the floor. The opening at lower
left, ledges and offset shoulders give this route scale. A has a long exposed cut and B has a single wall at left. The gray flanks
still look too smooth and steep.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![pass v16](captures/pass-16.png) | ![pass v17](captures/pass-17.png) | ![pass v18](captures/pass-18.png) |

## Lowland · 42

All three have room to build. B has several regular parallel steps. C
holds a nearly level field right up to a low curving edge. A is quiet too.
Standing here would not by itself reveal a major improvement.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![plain v16](captures/plain-16.png) | ![plain v17](captures/plain-17.png) | ![plain v18](captures/plain-18.png) |

## Rolling ground · 42

A looks like a low platform with a sharp cut on the left. B has repeated
short steps. C carries a longer arc around a modest dip. At ordinary radius
fog hides much of the larger-scale variation.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![hills v16](captures/hills-16.png) | ![hills v17](captures/hills-17.png) | ![hills v18](captures/hills-18.png) |

## Woodland boundary · 42

C has sparse deciduous trees along the far ridge and a distinct group of
conifers at right. A and B also have trees at the right edge, with the most open center in B.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![woodland v16](captures/woodland-16.png) | ![woodland v17](captures/woodland-17.png) | ![woodland v18](captures/woodland-18.png) |

## Forest search · 42

The center in C is classified as forest, but the single conspicuous tree
makes the transition hard to read. A and B have strong snow boundaries and
steeper terraces. A biome label alone overstates the visual result.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![transition v16](captures/transition-16.png) | ![transition v17](captures/transition-17.png) | ![transition v18](captures/transition-18.png) |

## Snow line · 42

B has the clearest green crest and a visible change to snow on the left.
A has several overlapping spurs. C gives a useful close-up of stepped
grass, stone and snow but the far side of the bowl blocks the skyline.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![foothills v16](captures/foothills-16.png) | ![foothills v17](captures/foothills-17.png) | ![foothills v18](captures/foothills-18.png) |

## Summit from the slope · 42

B wins this silhouette. Its triangular spine and lower green saddle are
legible together. C trades the nearly vertical wall in A for a huge, still
rather featureless rock face. The sparse snow bands emphasize the steps.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![summit v16](captures/summit-16.png) | ![summit v17](captures/summit-17.png) | ![summit v18](captures/summit-18.png) |

## A lone peak · 4137059

C preserves substantial relief here while B has open rolling land and A
a snowy shoulder. The almost conical outline and concentric terraces in C
are exactly the kind of residual regularity that a global ruggedness score
can conceal.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![range v16](captures/range-16.png) | ![range v17](captures/range-17.png) | ![range v18](captures/range-18.png) |

## A narrow pass that survived · 42

This adverse site matters. A points into a wall. B has low sand and sea.
C is inside a sharply incised gray slot with a projecting lip. Its floor is
visible, but this would still be a harsh route to traverse. The small number
of narrow transects in C does not rule out such places.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![valley v16](captures/valley-16.png) | ![valley v17](captures/valley-17.png) | ![valley v18](captures/valley-18.png) |

## B mountain search · 42

The steep stone face in B carries a dark fissure. The same coordinates in
A and C show openings in sand, with a large stone-lined cut on the right.
The abrupt rim in C is distracting. The changed mountain location makes
these poor candidates for a pure rendering-cost comparison.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![rival-range v16](captures/rival-range-16.png) | ![rival-range v17](captures/rival-range-17.png) | ![rival-range v18](captures/rival-range-18.png) |

## A shared shoreline · 42

B shows a long beach strip across a narrow divide with water on both
sides. A has a similar divide. In C the sea comes farther inland and the
sliver of sand breaks around a headland. B shows the clearer beach here.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![coast v16](captures/coast-16.png) | ![coast v17](captures/coast-17.png) | ![coast v18](captures/coast-18.png) |

## Sheltered water · 861019

A has a small pool and B is an open field. C curves around a shallow bay. The sand follows one side and disappears
under the opposite grassy bank. The repeated steps on the submerged bed
remain visible.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![inlet v16](captures/inlet-16.png) | ![inlet v17](captures/inlet-17.png) | ![inlet v18](captures/inlet-18.png) |

## Prior beach cost site · 42

The heavily fogged A and C frames really do look out over water. B faces
dry grass terraces. This is a useful adverse timing site, and a weak
aesthetic comparison. It is included to show the workload change.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![beach-cost v16](captures/beach-cost-16.png) | ![beach-cost v17](captures/beach-cost-17.png) | ![beach-cost v18](captures/beach-cost-18.png) |

## River · 42

A and C show a narrow channel against snow, lined with exposed blocks.
B has snow terraces without the channel in view. Much of the resemblance
between A and C comes from retaining the earlier water system.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![river v16](captures/river-16.png) | ![river v17](captures/river-17.png) | ![river v18](captures/river-18.png) |

## Lake · 42

The round basin and rings in A remain quite obvious in C. B shows grass
and a tree instead. Shape and admission of water features are still major
constraints on greater geographical realism.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![lake v16](captures/lake-16.png) | ![lake v17](captures/lake-17.png) | ![lake v18](captures/lake-18.png) |

## Exposure stress window · 4099

The camera looks down into a rocky depression in A. B and C both open
into woodland. The near-vertical camera hides many wall apertures. The
first two views show entrances much more clearly. Use the paired volume
analysis for what a player can actually reach.

| A · 16 | B · 17 | C · 18 |
|---|---|---|
| ![exposure v16](captures/exposure-16.png) | ![exposure v17](captures/exposure-17.png) | ![exposure v18](captures/exposure-18.png) |

## Regional context

The upper maps use absolute elevation. The lower maps show the largest local
cardinal step. The orange line locates the section beneath each column.
All three use identical scales. C has longer unbroken stretches of low steps
than A, with local groups of strong gradients. Some of its high areas still
form separate rounded islands. B has broader uninterrupted gentle country in
several regions. The distant sample also shows that C can be rougher than B.

![Seed 42 terrain and gradients](atlas-42.png)

![Seed 861019 terrain and gradients](atlas-861019.png)

[Statistics and trade-offs](README.md) · [Reproduction](reproduce.md)
