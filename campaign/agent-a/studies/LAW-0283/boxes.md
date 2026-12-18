# Two complete finite contractions

[Graph enumeration](graphs.py) · [Class weights](counts.log) · [Second contraction](block.cpp) · [Assembly](ensemble.py) · [Site matrix](matrix.py) · [Full blocks](site-blocks.txt) · [Fits](gates.log)

## Geometry and exact counts

Take the odd integer vertices with the three center cosets of [the coned construction](../LAW-0282/lattice.md). Work modulo the period lattice 2ℤ⁴+ℤ(1,1,1,1) for n=4 and modulo 2ℤ⁴ for n=8. Keep parallel winding links distinct. These are small quotients of the four-dimensional cover, with 16 or 32 total sites. The first preserves F₄, the second only the signed permutations in these coordinates. They sample different momentum sets. The computation is the leading [fixed-K strong limit](strong.md) with no collective coupling. It sums every allowed facet and chirality, including center reassignments.

For n=4 each facet reaches all four old sites. Choose four active centers in 495 ways with sixteen ray choices each. The remaining graph is K₄,₄ with weight 2106. For n=8 name the old pairs eᵢ and its complement mod 2. Every facet is a four-bit mask selecting one member per pair. Each of eight integer centers supplies its own even mask with degeneracy sixteen. Each of sixteen half centers supplies every mask once. For each sorted mask multiset choose which available integer centers to use. For s such centers and h residual half centers the multiplicity is

    16ˢ · 16! / [(16−h)! ∏ multiplicity_remaining(mask)!].

At saturation all four mask columns balance. With one star missing the column totals are three or four, identifying four distinct old sites with one hole each. There are 1450 balanced multisets and 9232 one-star deficits. Permuting and complementing columns reduces them to 26 and 62 classes for abstract graph calculations. Restore each assignment before applying directions. The [independent old-first contraction](block.log) agrees on every class, including the three possible pairings of the four holes.

## Retained states

Each occupied edge has two chiralities and a cycle label with three values. Sum over red pairs at each center and prune impossible remaining degrees. Close each cycle with weight three and each open path with weight two. The independent C++ contraction starts at old sites, eliminates the chirality capacity constraints in reverse order and traces components by union-find. Counting connected cycles in each lift replaces explicit current sums without approximation. For the truncated checks give closed cycles one, two, then three label choices while leaving open-end weights unchanged. Closing a path replaces 2 by the retained multiplicity. Reduced label counts are diagnostic deformations at zero phase.

| Old sites | Edge labels | Gₙ | Uniform plus coefficient |
|---:|---:|---:|---:|
| 4 | 2 | 2,919,628,800 | −169.70 |
| 4 | 4 | 18,685,624,320 | −109.09 |
| 4 | 6 | 68,319,313,920 | −78.11 |
| 8 | 2 | 68,639,633,825,356,800 | −839.95 |
| 8 | 4 | 770,204,057,594,757,120 | −485.28 |
| 8 | 6 | 4,126,865,529,514,466,304 | −335.97 |

Large truncation bias is visible before exact closure. These are discrete contractions of the saturated tensor. There is no converged Grassmann renormalization flow for general finite L,K on growing four-dimensional boxes here. The [separate strip transfer](loops/README.md) keeps all 1296 states for an explicitly restricted family.

## Restoring the metric

Use one missing star. Each hole receives a factor 8 for a mark from a free center, and two distinct holes give 64. Add 32 if both marks use the same free center and the holes end the same chiral path. The same hole cannot be used twice. See the [local proof](holes/README.md). For n=8, if l of sixteen half centers are unused, availability of one specified half center has fraction l/16 and two distinct ones l(l−1)/240. This keeps the finite-population correlation exactly. Multiply by 75/Gₙ and divide by n and tr h² for the two-mark response. The single Q mean, averaged over all short links and multiplied by t⁸, tends to 50/9 and 42.01061 respectively. Individual half and integer orbits differ at n=8.

Use unit short rays r and weight each mark by rᵀhr times the average endpoint phase. The [40 by 40 output](site-blocks.txt) is lossless. Within each size the header reports the number of lookup rows, then a common scale. Each row gives site types a,b, four displacement components d in half units and a block ID. Types are old, integer center and the two half types in that order. Multiply each row's 10 by 10 block (row major, diagonal strains then lexicographic symmetric off-diagonals) by the scale and exp(i q·d/2), and sum by a,b. The two phases of a mark are separately indexed this way. At **every allowed momentum** the matrix has 3 positive, 28 zero and 9 negative directions by exact symmetric elimination, with an independent numerical spectrum check. This matrix includes coincident terms. Its full inverse is singular. The common projected trace and shear matrix can be regular.

For n=4 the zero-momentum response in units t⁸ is U tr(h²)+V(tr h)² before dividing by tr(h²), with U=−23200/297, V=1094800/297. For n=8 the shear coefficients differ, as the cubic box allows. The unscaled responses go to zero as t⁻⁸.

| n=8 strain | Uniform | First mode |
|---|---:|---:|
| Axis cross | −306.875 | −76.719 |
| Axis plus | −335.973 | −265.808 |
| Diagonal cross | −306.875 | −306.875 |
| Diagonal plus | −328.698 | 39.912 |
| Longitudinal | 26168.676 | 115.078 |
| Mixed gauge | −306.875 | −76.719 |
| Transverse rank one | 26168.676 | 290.924 |
| Two diagonal units | 52673.324 | 365.011 |
| Oblique | 8518.308 | −292.924 |
| Reflected cross, plus | −306.875, −328.698 | −306.875, 39.912 |

Momenta are π times the [test directions](ensemble.py). The nonflat plus difference of +70.164 survives summation. The free collective extension of #604 had a different kernel. The first lattice momentum here is far from a continuum dispersion measurement. A forced two-point fit C=R/(4 sin²(q/2)+ξ⁻²) without contacts at q=0,π gives (ξ,R)≈(.866,−409.17) and (.257,−5091.14) for cross and plus. Exact signs and [Arb intervals](gates.log) reject that simple positive fit. Allow a contact and both parameters become underdetermined. No graviton residue or four-dimensional correlation-length scaling fit with meaningful errors follows.

## What can be said about five derivative coefficients?

On the F₄ quotient average equally over minimum-norm images of every displacement. Expand its phase to second order, then fit all eleven tests to the five parent invariants. All residuals vanish exactly. For this interpolation of the scaled **connected** response,

    (A,B,C,D,E) = (725/99, −32975/54, −6700/297, 3250/33, −3125/594).

The fifth coefficient of the inverse of the projected common response is −E/U²=1485/1722368. But the extension to continuous momentum is not unique. For example Σshort (1−cos(2q·r))(rᵀhr)² vanishes at every allowed momentum of this quotient since 2r is a period. Its q² Taylor term changes the fifth invariant. Replacing r by 2r in the argument also gives a null interpolation for the eight-site period. Similarly the vector Σ r sin(4q·r) vanishes at the measured momenta but starts linearly, so plugging it into each rotational kinetic structure supplies four further ambiguities. No physical continuum coefficients are identified by these finite spectra.

## Winding in the same sum

For holonomy θ along a period-two axis, set A=θ/2 per coordinate unit. Conditional on a two-coloring, the second derivative of −log Z is 8/3 times the sum of squared loop windings. Divide the sum of squared displacement norms by 16 for average over four axes and period squared. For n=4 all ray signs are independent and the curvature is 8/3. For n=8 an integer row contributes four to the expected sum of squared displacements, with zero cross terms. Half centers are sampled without replacement. Their coordinate signs have off-diagonal covariance −1/15. For an ordered loop segment between old endpoints i,j the half-center displacement uses the coordinatewise sign times the difference of the antipodal vectors (1−2i)/2 and (1−2j)/2, with i,j as four-bit vectors. Sum the dot products within each loop to form the row Gram matrix in [counts.log](counts.log). Its row sums are zero by closure. Thus the half-submatrix sum equals the integer-submatrix sum. This gives θ curvature 5.47153178 for n=8. No extrapolation uses these two numbers as a size sequence.

On the separately selected periodic strips, fitting C_N≈A exp(−N/ξ) by consecutive doublings gives ξ=3.05828,3.08884,3.09210 at N=32,64,128. Errors against the exact transfer value 1/ln(76/55)=3.09214447 are −.03386,−.00330,−.0000474 steps. Amplitude approaches 96. This measures a winding channel. It supplies no tensor correlation length.
