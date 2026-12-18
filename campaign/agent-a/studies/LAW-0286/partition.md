# The first net signed curvature coefficient

[Global evaluator](quartic.py) · [Exterior products](exterior.py) · [Raw terms](quartic.log) · [Independent derivation and evaluator](cross/README.md) · [Enclosures](radius.log)

Fix the four-old-site F₄ quotient and zero applied phase. Use the same t⁴V+k t²R action and take t→∞ at fixed k. Define P(s)=lim t⁻³² Z for s=k⁴. This is a degree-at-most-four polynomial. The result is

    P(0) = 68319313920 / 75⁴,
    P′(0) = 1249043615318016 / 75⁵,
    P′(0)/P(0) = 117647488/482625 ≈ 243.765838902.

This derivative is also the leading log-partition coefficient. Two implementations give the same result after restoring a missing factor of 1/75 in the independent conversion to a ratio. The local Clifford, Haar, orientation and graph reductions are analytical, with finite checks. The final sums use exact integers and rational numbers.

## Exhaustive placements

At r=4 curvature insertions, old saturation requires six volumes. Each of the four old classes needs two additional f occurrences, so it appears twice among chord endpoints. Each physical chord must occur evenly by Haar sign. This forces two complementary pairs P,Q of classes with a single physical chord repeated twice in each pair. Keep the displacement on the cover to distinguish windings.

There are 12 centers with 16 facets each. Each class pair admits eight physical chords, each incident at six centers with four choices for the other rays. A center with two interactions must use identical facets by radial parity. At a four-curvature center each repeated chord fixes its own two rays, and radial parity fixes identical spectator rays for the two copies. The two chord pairs can choose facets independently there. A repeated chord at a single center leaves an ordinary pair of squared radii after its long link is integrated. Two different centers sharing that chord produce a coherent pair of linear spokes at each. A three-interaction center is forbidden by parity.

| Pattern | Code | Placements including background | Contraction | Local multiplier before 75⁻⁵ |
|---|---|---:|---:|---:|
| Two separate repeated pairs | VVVDE | 49,828,331,520 | 1326 | 16 |
| Two repeated pairs on one center | VVVZ | 6,228,541,440 | 2106 | 16 |
| One repeated and one split pair | VVSSD | 16,986,931,200 | −276 | 4 |
| Both split, four centers | VSSTT | 972,029,952 | 0 | 1 |
| Both split, three centers | VVSTX | 1,868,562,432 | 408 | 1 |
| Both split, two centers | VVVXX | 424,673,280 | 0 | 1 |

Here V is one doubled volume center. D and E are direct repeated curvatures on complementary chords. S,T are mixed volume-curvature centers. X denotes a common center of two different chords and Z a four-curvature center. The enumeration accounts for unordered identical factors by subsets of centers and the local factorials. The nonzero terms without either split contribute 3128481021952/5859375. Coherence changes this by −74037854208/9765625, a reduction of 1.419945%. In particular, counting every triangle as an independent repeated pair would give a different result.

## Local factors and determinant signs

A doubled volume center contributes 1/75. A direct repeated curvature contributes 4/75 by the [radial calculation](../LAW-0284/direct/README.md). A mixed center contributes 1/75 after the [coherent Haar reduction](../LAW-0284/chord/README.md). The new shared center with two different chords selects the same chirality for both pairs and contributes 1/75. The [independent angular calculation](cross/README.md) verifies the local tensor on all eight quaternion basis directions, giving 48 times the sum of two products of traces in matching blocks. Each trace supplies a factor 1/2 and 48/(4·30²)=1/75. A pair of shared centers can have a relative holonomy. Replacing it by identity would change local test factors 3,21,21 to 30,30,30.

For the global sum use the two chiral determinants. In each lift expand the squared minors in two replicas. Each replica uses all eight old columns and a common set of center rows. On an ordinary squared-radius edge the possibilities are a determinant double on either replica, or one entry per replica, with the same colors and weight 1/2. For two coherent linear rays sharing one Haar block the cross-replica contraction is δδ/2 and the within-replica one εε/2. Keep all row and column permutation signs. The [main program](exterior.py) first sums the center rows and retains four eight-bit old-column masks. Disjoint masks multiply with their inversion signs. Fully saturated assignments are paired by bit complement. All patterns have 16 Haar pair denominators of two after local radial reduction.

The [second evaluator](cross/four.py) fixes the old lift allocations first and enumerates injective row-to-column assignments. At four distinct mixed centers equal chirality assignments contribute −16 each and opposite assignments +16 each, an exact cancellation. At two shared centers the unselected lift needs eight ordinary incidences and only has capacity six. At one shared center the two allowed lifts give 204 each. The aggregate numerator and common normalization have an additional Lean arithmetic check.

## Beyond fourth order

Use the [previous signed majorant](../LAW-0285/mixed.md) for the unknown coefficients. Tighten its chord count at r=4j. Chord class multiplicities must be even and have equal degree 2j at every class. Opposite edges have equal multiplicity, giving three doubled counts 2a,2b,2d repeated twice with a+b+d=j. The number of allowed ordered class words is bounded by the sum of (4j)!/[(2a)!(2b)!(2d)!]². It is 18, 7770, 8734572 and 7060572090 for the four orders. This counts necessary conditions only. No triangle factorization is used in the tail.

[Exact arithmetic and Arb](radius.py) give the following outward enclosures. For |k|≤2⁻¹¹ the limiting P lies between 1774 and 2544, a factor four increase in certified radius from 2⁻¹³. At t≥2⁷⁰ the previous finite tail (258048)¹⁶ t⁻⁴ gives 1575 < t⁻³² Z < 2743. The next tested radius 2⁻¹⁰ fails the estimate, with absolute remaining budget over 46 times the anchor. This does not imply a zero.

For |k|≤2⁻²⁰, P′(s)>329747 by differentiating the finite tail bound term by term. At |k|=2⁻²⁰ the increase in the limiting scaled partition lies between 3.54·10⁻¹⁹ and 5.17·10⁻¹⁹. This difference is bounded directly, without subtracting rounded partition values. The sign at order-one k and the corresponding fourth coefficient on eight sites remain open.
