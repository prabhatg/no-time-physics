# Signed curvature and the net partition sign

[Forecast](mixed-plan.md) · [Exact budgets and Arb](signed.py) · [All coefficients bounded](signed.log) · [Parent limit](../LAW-0284/response.md)

Here K=k t² with k fixed. For n old sites write t⁻⁸ⁿZ=Pₙ(k⁴)+remainder. In the original charged theory without the extra line, Pₙ(0)=Gₙ/75ⁿ. At |k|≤1 and t≥1 the [previous absolute estimate](../LAW-0284/positivity/README.md) bounds the remainder by (258048)^(4n)t⁻⁴. We now bound all the signed contributions in Pₙ itself. These are conservative enclosures, with both signs of each unknown correction allowed.

| Old sites | Previous bound on abs(k) | New bound on abs(k) | Limiting scaled Z | Finite t condition | Finite scaled Z |
|---:|---:|---:|---:|---:|---:|
| 4 | abs(k) ≤ 2⁻⁷⁹ | abs(k) ≤ 2⁻¹³ | (1848,2470) | ≥2⁷⁰ | (1649,2669) |
| 8 | abs(k) ≤ 2⁻¹⁵⁰ | abs(k) ≤ 2⁻²² | (3838,4406) | ≥2¹⁴¹ | (1364,6880) |

The bounds establish a positive net sign in each window. Doubling either new radius fails this bound even in the limit. The budget divided by the anchor becomes 2.4403 and 1.0993. A failed bound supplies no zero. **The sign for general order-one k remains open.** The common twist is identical for both boundary choices even outside the windows. Where Z vanishes its ratio is undefined.

## Counting signed terms without a positive gas approximation

The [central selection rule](../LAW-0283/saturation/README.md) leaves five center populations. At order r=4j curvatures there are v=2n−2j volumes. Let a,x,y,z count VV, VR, RR and RRRR centers. Empty centers fill the rest of 3n. Require 2a+x=v and x+2y+4z=r. Two local vertices must use the same four radial rays by independent sign flips. For four vertices any first three facets fix the last by parity. Thus at most 16^(a+x+y+3z) facet choices remain before specifying chords. Each curvature selects one of six pairs of classes. Keep every assignment for r>4.

At r=4 each old class has exactly two free generators after the volume occurrences, so each occurs twice among f spokes of curvature vertices and twice among their chords. Every long physical link must occur evenly. The only class patterns are a perfect matching repeated twice, 18 ordered choices out of 1296. This is a necessary condition. It may overcount physical chords. The four possible populations (x,y,z) are (4,0,0), (2,1,0), (0,2,0), (0,0,1). This includes coherent triangles on shared physical links. Neither signs nor magnitudes of such terms are obtained by multiplying independently averaged triangles.

## Source bound

At leading order old mass vanishes and center mass is one. Introduce formal sources for f components and eliminate center monomers by a Schur complement. Up to sign the generator is det(AB) with A of size 4n by 12n and B in the reverse direction. Each insertion contributes a unitary Clifford transport to its endpoint block in both directions. For complex coefficient contours the reverse block uses the **same** variable. Bound |det(AB)| by the product of the norms of rows of A and columns of B using Cauchy–Binet, Cauchy–Schwarz on minors and Hadamard.

* A private VV radial link can be integrated with an arbitrary unit source direction by Haar invariance. The two derivatives on that ray give 2δ times the squared-radius coefficient. The four contractions and factorial give 2⁴·24/(2·120²)=1/75. Use a single variable of radius one at exponent two on each ray.
* In the coarse bound expand all other f components separately. The absolute tensor costs are V=24/120 and R=48/30 by the [trace bound](../LAW-0282/bound/README.md). At a given old-center block of multiplicity m≤M, give each linear variable radius 1/√(2M). Squared row or column norm contributed is at most m²/(2M)≤m/2 even for coherent parallel rays. Take M=2 for VR and RR, M=4 for RRRR. At r=4 each class carries only two curvature f occurrences so M=2 also works for RRRR.
* Only monomials with eight occurrences at each old site can contribute. Thus each row and reverse column has squared norm at most four. Multivariate Cauchy extraction costs at most 4^(4n) times the inverse radii. Use one distinct variable per linear occurrence to capture all derivative permutations. The local costs after this step, before facet and chord choices, are 1/75, VR·2⁶, R²·2⁴/2, R⁴·8⁴/24 respectively. Replace 8⁴ by 2⁸ at r=4. The coarse radii alone certify 2⁻¹⁸ and 2⁻²⁷.
* Sharpen each VR block by the [parent angular identity](../LAW-0284/chord/README.md) before integrating any long chord. The two doubled spectator rays give 2², the two linear spherical derivatives 4² and the Clifford average 3/2 times the full transported trace. The factor is 2/75 before the trace. Its modulus is at most four. The two linear spokes reach different old classes, with radius 1/√2 each. Spectators use radius one at power two. Hence 16/75 replaces VR·2⁶. This step is local because radial links at that center occur nowhere else and the identity holds conditional on every shared long link. It does not use the later square contraction or assign positive graph weights to mixed centers.

Multiply by the multinomial of the five populations, facet count, chord count and determinant bound. Sum these nonnegative absolute bounds Bⱼ over each order j. Subtract and add Σ Bⱼ |k|^(4j) around the exact zero-curvature value. The code evaluates the inequalities with rational arithmetic and rounds the results with Arb. The Schur and angular arguments are analytical. The printed Bⱼ are bounds, not evaluated signed coefficients.
