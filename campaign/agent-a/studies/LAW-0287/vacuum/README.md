# Eight old sites break the cancellation at fixed graph

**Adversarial result, exact arithmetic conditional on the preceding local reductions.** The graph with four distinct mixed centers at four old sites has lift weights (−16,+16,+16,−16). A legal eight-site graph has **(0,104364,104364,0)** in that order. This disproves termwise cancellation. The sum of all graphs, including other four-mixed-center graphs, remains unevaluated.

[Forecast](design.md) · [Replica audit](witness.py) · [Independent component check](paths.py) · [Placement count](population.py)

Use the parent zero-phase, leading strong-volume expansion with two repeated physical chords in complementary classes. Pick one old site per class to form A and put the other four in B. The two chords join the first two and last two A sites after naming the classes. Use three doubled volumes on A and two on B. Use two different mixed centers per chord with both spectator spokes on B in the remaining classes. Thus all four mixed centers are distinct and separate from the five volume centers. Each A site gets three ordinary edges and two coherent spokes. Each B site gets four ordinary edges. There are fourteen volume and four curvature insertions.

* If both chords choose the same lift, the other lift requires eight ordinary edges from A. Only three centers supply them, each with capacity two. This kills both equal assignments.
* The [replica calculation](witness.log) adapts the row integrals of LAW-0286/cross/four.py to sixteen old columns per lift. It keeps both permutation signs and multiplies the two rational lift contractions after assigning all ordinary edges.
* The [separate path calculation](paths.log) uses LAW-0284/chord's four-corner rule. In opposite lifts each A subgraph has exactly one path between the two active old endpoints. Strip off the remaining cycles at weight three, leaving a sum of 39 across the two lifts together. In B all ordinary paths have center endpoints. In each lift the two mixed centers on its selected chord can have at most one ordinary edge each. If these centers are connected by an ordinary path the two same-side paths together weigh three. If they are not connected the one same-side A path gives two. Each additional path with no coherent endpoint gives two. Cycles give three. These independent B assignments sum to 2676. Hence each opposite choice contributes 39 × 2676 = 104364. The two calculations share the parent local assumptions.

The [geometry calculation](population.log) enumerates the two mixed-center pairs using actual displacements on the cover, allowing a pair only when the chord and its winding agree. After four distinct mixed centers are fixed, each doubled-volume mask can use its own integer center, if available, with multiplicity sixteen, or any remaining half center with multiplicity one. These integer centers are disjoint from both mixed masks. For each of sixteen A masks take three unordered class partitions. A is distinguished by the three volume centers. The first chord always contains class zero, so there is no further ordering factor.

| Quartet masks | Cases | 0 integer centers | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|---:|
| Even | 24 | 3421440 | 68808960 | 457374720 | 1205428224 | 1073479680 |
| Odd | 24 | 3611520 | 0 | 0 | 0 | 0 |

A preliminary assertion of equal half-only counts across all masks failed. The odd masks change chord support and the number of disjoint assignments. The table retains both. The total 67490989056 placements times 208728 gives **14087259163680768 / 75⁹** as this graph family's contribution to the coefficient of k⁴ in the limiting scaled partition. The denominator uses five doubled-volume and four mixed factors of 1/75. Divide by 4126865529514466304 / 75⁸ to express this partial contribution relative to zero curvature. It is neither a lower bound on the signed sum nor a partition sign.

All three scripts use the standard library. Compare each script's output with its corresponding log.
