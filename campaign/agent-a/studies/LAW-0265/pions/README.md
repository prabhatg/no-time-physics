# Can electroweak interactions stabilize the pinned condensate?

**Vector gauging leaves a neutral unstable direction. Higgs links can remove it but cost a new quadratic matching term.** With all allowed Higgs textures among the new fermions, a rank-six origin leaves one light flavor. At the DUUQQL benchmark its leading signed source reaches at most 18.24% of the inherited target if the one-loop curvature log fits the tree budget and the stated one-flavor condensate model holds.

[Design](design.md) · [Exact checks](check.py) · [Results](check.log) · [Parent spectrum](../../LAW-0264/flavors.md) · [Parent curvature](../../LAW-0264/spectral.md)

## Gauge-neutral chiral modes

Use a leading SU(7) field with kinetic term F² tr(∂U†∂U)/4 and potential −Σ X Re tr(BU). B has five diagonal entries r=45000/f and two entries s=300000/f. Work in GeV. Treat Φ as a fixed spurion, use ordinary electroweak gauging of vectorlike matter and assume condensation. At X=0, omitting other flavor breaking, the Hermitian commutant of the full electroweak group on these seven flavors has real dimension 1²+2²+2²=9 from D, U and Q copies. Restricting to traceless generators leaves eight. These are directions insensitive to vector gauging in this truncation. After breaking, electromagnetism alone would allow 4²+3²−1=24 but weak interactions still matter.

The six traceless generators within the U and Q copy pairs have no triangle anomaly with two SM gauge currents. For the diagonal rotations (D,U⁺,U⁻,Q⁺,Q⁻) on just the PQ-charged Weyl members, the color, weak and squared hypercharge anomaly rows up to normalization are

    (1,1,1,2,2),   (0,0,0,1,1),   (2,8,8,1,1).

Only the two opposite-copy diagonal generators remain after imposing all three equations, already counted within the six. Within U choose the off-diagonal Pauli matrix T with tr T²=2. Along U=exp(iθT) the kinetic coefficient is F²/2 and the change in potential is 2Σ X s (1−cos θ). For X<0,

    m² = −2Σ |X| s/F².

The Q version acts on both weak components, doubling the kinetic and potential factors and replacing s by r. Neither the common anomaly term nor ordinary vector alignment supplies a restoring force on these paths. The linear cross term with the imaginary field Y vanishes since T is off-diagonal and the spurion derivative diagonal. This avoids the Y mixing of the opposite diagonal rotation. In the nominal stress Σ=Λ₇³, F=Λ₇=10.48 keV, |X|=.001 gives |m²|/H²=12.63 and 1.89 for U and Q. A tachyonic curvature alone gives no lifetime.

Allow the [parent decay couplings](../../LAW-0262/gauge.md) through the PQ-neutral members Uᶜ,Dᶜ,Q. Rotations on the untouched U or Qᶜ copy pairs stay available at zero with only external Φ, even when the partners couple to ordinary families. Kinetic constants, the aligned condensate and mass projections then need rematching. In particular this symmetry argument does not ensure the numerical eigenvalue above after mixing. Internal Φ exchange, further flavor operators, anomaly couplings to additional gauge sectors and nonzero Higgs links on the charged chiralities change the hypotheses. A chiral action with one source is a modeling choice.

## Constructive competitor

Set q=45000, d=45000, u=300000, t=Φ/f. The symbols + and − label mass winding, independent of electric charge. Assign PQ charge −w to the U,D or Qᶜ Weyl field of winding w and zero to the partner. With a neutral Higgs, the complete charged-chirality Higgs links in this sector are U⁺Q⁻ᶜH†, U⁻Q⁺ᶜH† and D⁺Q⁻ᶜH. The last link removes the final anomaly-free diagonal rotation if the first two are present. There are also four neutral Q Uᶜ H and two Q Dᶜ H† couplings. Their VEV insertions vanish for unbroken electroweak symmetry. Their interaction effects need not vanish.

At v=246, omit mixing to ordinary families in the following quantitative test. The entries pᵢ include v/√2 times the respective coupling. In both sectors the first two rows are Q⁺,Q⁻, the first two columns Q⁺ᶜ,Q⁻ᶜ. Append the corresponding singlets in the same order.

    up    [[qt, 0, p₀, p₁], [0, qt*, p₂, p₃], [0, p₆, ut, 0], [p₇, 0, 0, ut*]]
    down  [[qt, 0, p₄], [0, qt*, p₅], [0, p₈, dt]]

A polynomial-minor search at t=0 gives 21 of 512 supports with generic rank six. None gives rank seven because the down Q⁺ᶜ column vanishes. The light singular value grows no faster than r|X| by evaluating the matrix on that column. Set p₁=p₂=p₅=−h and p₆=p₇=p₈=h with all others zero. Exact factorization gives

    det M = qt (qu |t|²+h²)² (qd |t|²+h²).

There is just one origin zero for h>0. The light mass is qt on the isolated down block. The heavy pairs have minimum singular value at least 2√(qu)h/(q+u) for up and h for down. This follows from the nonnegative diagonal and determinant of the shifted two-by-two squared block checked symbolically on the real ray. Phase covariance extends it to complex t. The one-flavor branch permits a signed source without the seven-flavor saddle if the six other flavors decouple and one-flavor anomalous dynamics supports the assumed condensate. It preserves winding and nearly the same cold masses. The decay and abundance histories remain untested.

## Continuous cost of lifting six zeros

Write M=A+XB on the real ray. Use the parent explicit one-loop coefficient P=tr(A†A B†B)+tr(A†B+B†A)²/2. For an up link pair a,b denoting magnitudes of opposite entries, the opposite real signs minimize its contribution at

    s²a²+r²b²+(ra−sb)² = (r²+s²−rs)(a²+b²)+rs(a−b)².

This holds also if one link is absent. The down version has s=r. Let W=r²+s²−rs, and h_g the geometric mean of the six nonzero origin singular values. The Frobenius norms are sums of squares of the four up and two down masses. Weighted AM–GM gives

    P ≥ W ||A_up||² + r² ||A_down||² ≥ 6(W² r²)^(1/3) h_g².
    U_log = 12 P/(16π² H²) ≤ .052662  implies  h_g ≤ 1.936 MeV.

This is sharp in the texture family. Use the paired pattern with h_up=1.05215 MeV and h_down=6.55193 MeV at the budget. The fractional change in the cold determinant magnitude is about 2.14×10⁻¹⁴. The benchmark uses the parent rounded G=1555850 and H²=G⁴/(3 M_Pl²).

In the parent one-loop threshold convention with held cold masses, Λ₁³¹=Λ₇¹⁹ h_g¹². Assume the six scales admit decoupling, K≤10 and Σ₁=K Λ₁³. For Λ₇=10.48 keV even the upper envelope of the signed slope K Λ₁³ r is below .07318 times 2.0071×10⁻¹⁵ GeV³. The full parent Λ₃ and light-quark box at fixed DUUQQL masses gives Λ₇≤17.219 keV and fraction below .18233. At K=1 and nominal Λ₇ restoring the full slope instead requires h_g≥.13361 GeV and U_log>250.9. Equal h in all pairs gives U_log≈573.5 there.

These are bounds on a leading matching model, using analytical reductions and Arb arithmetic. They require no statistical prior over textures. They do not bound nonperturbative K or a physical renormalized curvature after cancellations. The threshold formula becomes unreliable if a heavy mode is too light, if cold masses move substantially or if the SM vacuum changes. Lower-rank origins, additional interactions, heat and UV subtractions are separate rivals. Electroweak breaking, masses and H are external inputs throughout.

Five Z3 tests cover diagonal phase rotations (three SAT, two UNSAT). SymPy checks polynomial identities and generic ranks. Run `bash replay.sh` with the parent dependencies.
