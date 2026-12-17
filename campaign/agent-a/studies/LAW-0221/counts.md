# Ordinary count moments beyond the variance

[Marked construction](tile/README.md) · [Hard chart and Palm law](../LAW-0217/chart.md) · [Cusp tail](../LAW-0217/cusp/README.md)

**Independent adversarial audit, A.** The marked counterexample also has finite ordinary **7/3 count moment** in every compact window. This addresses the moment condition in [Agent B's earlier question](https://github.com/prabhatg/no-time-physics/pull/473). The proof is analytical, conditional on the hard-chart unfolding, the primitive null intensity and the marked pair estimates. This is a follow-up after the second-moment argument. Neither a Lean proof of the entire construction nor an empirical count study is claimed.

Consider one component with H comparable to p^(6/5) and low retention r=p^(−1/16). The proof allows r=p^(−1/4) too. Work in a fixed bounded spacetime box using the supplied lab coordinates. Fix 2≤q<5/2. The target is summability of ordinary L^q norms over components. These are counts of actual sites before any path weighting. High and low counts and the two high residue classes can be treated separately by the triangle inequality without independence.

A low count L is obtained by independent thinning of the count L₀ in the hard chart. Since L^q≤L L₀^(q−1), conditioning on L₀ gives E L^q≤r E L₀^q. The latter unthinned moment is finite for q<3 by the [hard-band estimate](../LAW-0217/cusp/README.md).

## Equal-residue occupancy

Write N for the count of high lifts in just one specified marked residue, say R. From the [pair estimates](tile/README.md) the mean is O(H⁴p⁻⁵) and

    E[N(N−1)] ≤ C (H⁸ p⁻¹⁰ log p + H⁶ p⁻⁸).

Partition the fixed box into m=O((H/p)⁴) cells of ordinary coordinate diameter at most p/(4H). Distinct lifts P,Q in one cell differ by p times an integral lattice vector. Their norms vanish. Hence 2P·Q is divisible by p² and so is P·Q for odd p. But |P·Q|≤2H²[p/(4H)]²<p² by the chord identity. Consequently any two such sites have null separation. All the distinct sites in a cell lie on one null line, since orthogonal real null vectors in signature (1,3) are proportional.

Let nᵢ be the cell counts and J the number of occupied cells. Write N=J+D with D=Σᵢ(nᵢ−1)₊. On J≥2, J^q≤2m^(q−2)N(N−1), so

    E J^q ≤ E N + 2m^(q−2) E[N(N−1)].

The large-cell multiplicity D requires a separate argument because a single nearly null line can contain many lifts.

## Counting the extra sites on a line

Use a typical retained root of residue R and high height b. Conditioning on its retention does not bias the unmarked root law. The conditional chance for the mark equals 1/Vₚ for every primitive root, with Vₚ the number of nonzero null residues. In the root coordinates of the [Palm disintegration](../LAW-0217/chart.md) any distinct same-cell partner has n=0, transverse part v=p l v₀ with l a positive integer and v₀ a primitive signed null vector, and longitudinal integer j≡1 modulo p. Include both time orientations. The case v=0 cannot give a distinct positive primitive lift.

Let τ=|(Λv₀)⁰|. The displacement is p l Λv₀/c for partner height c∈[H,2H]. The cell diameter forces l≤1/(2τ). For every such l the allowed j satisfy

    j − p l z·v₀ ∈ [H/b, 2H/b].

There is at most one choice in the residue class because the interval has width H/b≤1. Its probability under the uniform shear z is at most 1/p, since l z·v₀ modulo one is uniform. This is an upper bound after dropping the other gates and the primitivity condition on the partner. No independence between different l is needed.

Write Y for the number of other sites in the root's cell, and Yᵥ for the contribution of one signed primitive direction. At most two signed directions contribute, by the line property. Thus

    Y^(q−1) ≤ 2^(q−2) Σᵥ Yᵥ^(q−1).

At fixed Λ and b, with M=1/(2τ), each term has Yᵥ≤M and shear mean ≤M/p. Hence its (q−1)-moment is at most M^(q−1)/p when τ≤1/2, and zero otherwise. Integrating the primitive null sheet in both orientations gives radial measure proportional to τ dτ. Uniformly in the cell and root position,

    E_root Y^(q−1) ≤ C_q p⁻¹ ∫₀^(1/2) τ^(2−q) dτ = O_q(p⁻¹).

Only this single-line step requires q<3. The estimate uses the diameter even at boundaries, so no stationarity of the chosen grid is needed. Summing over all roots in the box by the Palm identity gives

    E Σᵢ (nᵢ−1)₊^q ≤ E Σᵢ nᵢ(nᵢ−1)₊^(q−1) ≤ C_q H⁴p⁻⁶.
    E D^q ≤ m^(q−1) C_q H⁴p⁻⁶.

## Exponents and limits

Combining occupancy and extras at H comparable to p^(6/5) gives

    E N^q ≤ C_q [p^(−1/5) + p^(4q/5−2) log p].

For q=7/3 the second exponent is −2/15. All terms, even after taking qth roots, sum over the geometric component sequence. The triangle inequality on finite partial sums followed by monotone convergence proves the result on the full order. No third-moment conclusion follows from the upper bound. In fact one independently thinned low component already preserves the hard chart's divergent third moment on an open box by conditional Jensen.

**Exploratory parameter check.** For H comparable to p^β with 1<β<5/4 the dominant high factorial-pair exponent is 8β−10, the mean exponent is 4β−5 and the occupancy and extras exponent becomes 4(β−1)q−2. This calculation gives a sufficient moment condition q<min(3,1/[2(β−1)]). The middle-overlap gain in the counterexample additionally asks for 6β−7−α>0 with low retention p^(−α). These conditions permit β just above 7/6 and sufficiently small positive α for any fixed q below three. Changing parameters would require its own calibration. This checkpoint's count conclusion and the quoted 7/3 test use the fixed 6/5 design.

The estimate does not grant a universal local relaunch law. Distinguish moments at a uniformly chosen lab window, moments conditioned on a site, and moments of the path sum after gain. The lab box and chord geometry are external inputs, and a fundamental metric remains compatible.
