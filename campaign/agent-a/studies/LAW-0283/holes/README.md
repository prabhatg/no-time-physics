# The occupied volume and the radial metric probe have different strong limits

[Initial forecast](design.md) · [Extension](extra.md) · [Lean](Holes.lean) · [Dependencies](Holes.log) · [Z3 and exact checks](holes.py) · [Output](holes.log)

Use a fixed coned D₄ torus with M old vertices, monomer mass one, K=0, L=t⁴, t→∞. The parent supplied the saturation hypothesis and probe, and [LAW-0282](../../LAW-0282/gas/README.md) supplied the chiral determinant reduction. The responses here are neutral, without a background flux. The limit is taken **before** any volume limit. For the local selection arguments periodic incidences must be retained as distinct links when they have distinct winding.

## The budget

Take b marks Q=f·f on short edges in the numerator, a old-rooted V factors, c center-rooted V factors and m old monomers. A central sign on any single Spin(4) link forces an even number of occurrences of its f. At each center, the parity of all short links ending there therefore requires an even number of old-rooted factors touching the center. Under a Clifford reflection at all sites the dot products, link measure and masses stay fixed and each V changes sign. Hence a+c is even. The eight Grassmann generators at each old vertex give

    8M = 7a + 4c + 2b + 2m
    a+c = 2M−2k
    8k = 3a + 2b + 2m.

The inequality a+c≤2M follows from the first equation. Each allowed term thus scales as t^(8M−8k). The unmarked denominator has positive leading coefficient at k=0. For example activate every integer center and choose the four positive directions. This gives a degree-four bipartite graph. Two complementary pairs of directions form two cycle systems with positive weights. At this order the center parity forces identical doubled stars and all coefficients are nonnegative.

One, two and three short radial marks all require k≥1. Thus the t²Q normalization suggested by scaling old fields by 1/t gives zero limiting moments through order three. A four-mark product can be nonzero at its natural scaling. Remove the star at one center in the positive-direction packing, and mark its four spokes. The same underlying chiral graph gives a positive contribution. The Lean and Z3 checks cover the integer implications after the physical degree and parity reductions.

For a **pair** of marks the first allowed order t⁻⁸ relative to the denominator requires a=0, m=2. The unmarked graph in that contribution consists of M−1 active centers. Each active center is saturated and cannot accept a mark. At a single mark a=0,m=3 or a=2,m=0 is allowed. In the latter case the two old roots must have identical sets of three long links by link parity, hence the same old root. The even count at each center requires the same apex. Such terms need separate accounting in the one-point function. In any case the product of single means starts no earlier than t⁻¹⁶. The leading two-point coefficient equals the raw pair coefficient divided by the unmarked leading partition coefficient. This derivation does not apply when K grows with t.

## Chiral rule for the missing four slots

Fix a configuration of M−1 active centers with nonzero unmarked weight. Each uses four distinct spokes in a doubled volume. Fix also the allocation of these spokes to the two chiral lifts. Per lift, every active center has degree two, and old vertex i has deficit rᵢˢ=2−dᵢˢ. Write hᵢ=rᵢ⁺+rᵢ⁻. Exactly two old slots remain per lift, four in total. If distinct old vertices carry positive deficits in one lift, they are the endpoints of its unique open path. Otherwise there is a single free old vertex in that lift. The extension factors below multiply the unmarked defect weight, meaning the coefficient with the same active stars and the four slots filled by old monomers. The former and latter use the same mass-one convention. A single insertion from an inactive center into i contributes 8hᵢ.

| Two link variables to old vertices i,j | Relative factor |
|---|---:|
| Different inactive centers | 64 hᵢ(hⱼ−δᵢⱼ) |
| Same inactive center, i≠j | 64 hᵢhⱼ + 32 Σₛ rᵢˢrⱼˢ |
| Same inactive center and old vertex, distinct parallel edges | 64[hᵢ(hᵢ−1)+number of lifts with rᵢˢ=2] |
| Same edge twice | 96 hᵢ(hᵢ−1) |

For a single edge, adding to an isolated vertex creates a path of weight 2, and extending an endpoint preserves the path weight. For two distinct old vertices in the same lift, closing their path replaces weight 2 by 3. The uniqueness of the path is essential. With more holes one could instead merge two paths, replacing 4 by 2. Distinguishable parallel edges in the same lift produce a two-cycle of weight 3, obtained by expanding the mean of det(xU+yV)² for independent SU(2) links. One repeated radius variable instead permits one doubled edge of weight 1 per empty lift. The radial derivatives give 8·8 for two different variables and 192 for a repeated variable. The [local formula](../../LAW-0282/metric/README.md) explains these derivatives.

The evaluator checks 3,600 placements including repetitions and parallel edges using explicit lift extensions for all two-slot deficits on four labels. An initial test compared the doubled-edge rule in the unused lift too. Correcting that branch yields agreement. This checks the formulas conditional on the same chiral gas input.

## Flatness fails configuration by configuration even after the dual sum

Take h=diag(1,−1,0,0) and momentum q along axis four. Only integer centers with ±e₁,±e₂ spokes have nonzero weights, +1 and −1 respectively. Endpoint and midpoint phases agree on them. Define Sᵢ as the signed count of such links from i to **inactive** centers. For each unmarked defect the q-dependent part of its leading pair factor, before division by M tr(h²), is

    64 |Σᵢ hᵢ Sᵢ exp(i q i₄)|²

up to an additive constant. Every correction in the table is confined to one center or one old site and therefore to equal phase. By contrast, an occupied-volume stress sums over a whole active star. That sum vanishes on this polarization, since the two opposite-signed axial contributions have equal phase and all half-integer contributions vanish. There is no identity equating these observables.

**The stronger challenge.** An oriented defect with nonzero slope need not survive averaging over center labels. The four leaves c+sᵢeᵢ of an integer star can use either c itself or c+s/2 as apex. These are the only choices on the infinite cover, as the perpendicular line to the leaf tetrahedron meets the unit sphere twice. They also suffice on the periods tested. At most one doubled star uses a given apex. The graph joining the two possible apices of each tetrahedron has at most one edge assigned to each vertex. A tree component of n vertices has n choices, one free apex and then a unique assignment. A unicyclic component has two choices, with no free apex. Denser components have none. These choices have equal unmarked weight because changing the apex relabels the same active hub, the volume is squared and the independent link integrations erase directional tags.

Activate all integer centers except zero. Normally choose +eᵢ, but reverse a direction along a complete line at fixed other coordinates. Each reversal preserves incoming degrees since the two neighbors on that axis switch together. Avoid lines through the origin. Precisely e₁,e₂,e₃,e₄ have one hole each. Each group of centers sharing their half-integer dual is a tree. Its d integer vertices each have probability 1/(1+d) of being free. The zero center remains free. All dual choices, including the all-integer placement, enter the calculation.

| Reversed lines, written (axis, ordered other coordinates) | Coefficient of cos q |
|---|---:|
| None | 0 |
| U = (1,011), (3,201) | 0 |
| U plus (1,210), (3,120) | −32/9 |
| U plus (2,210), (3,210) | +32/9 |

The cross term is 128 times the mean product of the signed totals in the two occupied hole layers. Each nontrivial case has two degree-two dual groups. In the layer containing e₄ the mean signed sum is −1/6. In the other layer it is ±1/6, independent under the apex average. The code convolves every locally relevant assignment at periods 6, 8 and 10. A positive common chiral weight exists by assigning directions 1 and 2 to one lift and directions 3 and 4 to the other, unchanged under hub relabeling.

These opposite signs rule out an argument based solely on flatness or sign for each defect, even with the full apex sum. The untagged ensemble includes additional leaf sets. A nonzero slope in that sum and a positive massless pole would be separate claims. No statement about physical durations or lengths follows from a Fourier label.

Run `bash replay.sh` from the parent environment. Add `--skip-lean` to omit recompilation.
