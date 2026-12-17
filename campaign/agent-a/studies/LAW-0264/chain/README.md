# A charged chain that passes four cold calibrations

**A microscopic affine mass matrix can reproduce the whole S₁ determinant without reproducing its light mass function.** This constructed example has one light 1100 GeV doublet at the vacuum, the required radial derivative, unit winding and unit logarithmic radial derivative of the full determinant. The light slope at the origin vanishes. The heavy doublets give a large curvature response, and they spoil the prior gauge match.

[Plan](plan.md) · [Symbolic checks and direct diagonalization](verify.py) · [Records](checks.log) · [Replay](replay.sh)

## Construction

Use seven left Weyl doublets of hypercharge −1/2 paired with seven conjugate doublets. Use canonical kinetic terms, the same odd parity and Higgs charge as [LAW-0263](../../LAW-0263/options.md). Set m=1100 GeV, t=X/f, and use the real symmetric charged mass matrix m(C ⊕ S) on the real ray. Number positions from zero. Only the following upper-triangle entries are nonzero, with the reflected entries identical on the real ray.

| Block | Entries |
|---|---|
| C, five pairs | C₀₁=10t, C₀₃=t, C₁₂=10, C₂₂=t, C₂₄=10t, C₃₄=10, C₄₄=t |
| S, two pairs | S₀₀=5, S₁₁=10, S₀₁=5t |

Take left charges (0,0,1,0,1,0,1) and right charges (−1,−1,0,−1,0,0,−1). For every entry linear in t, replace t by Φ/f if the charge sum is −1, and by its conjugate if +1. Thus the two S links have opposite orientations. All bare entries have zero sum. The added pair has winding zero. The combined determinant is

    det M = 752500 m⁷ (Φ/f) z (2−z),     z=|Φ|²/f².

This follows from extension of the real determinant by the row and column rephasings. The total winding is +1 on the cold circle. Thus the normalized determinant equals the [S₁ profile](../../LAW-0263/options.md) exactly. The next zero at z=2 lies outside the reference excursion z≤√2. On the real ray C alone gives 30100 t³. Dividing by the product of the four nonzero origin singular values gives the light onset 3.01 m |t|³ to leading order. S alone supplies 25(2−t²) and cancels two of the three cold logarithmic derivatives.

At t=1 the eigenvector (1,0,−1,1,0,0,0) has eigenvalue 1 and zero expectation of the bare part. The light derivative is therefore m/f by differentiating the normalized eigenvalue equation. The cold singular values in units of m are 1, 1.90983, 9.77270, 10.27079, 13.09017, 16.58420 and 18.08230. Exact rational root isolation in SymPy certifies that the other six exceed 1. The origin has singular values 0,5,10,10,10,10,10. Intermediate values are numerical. At t=1.19 the two lightest scales are 1.0461 and 1.1429. Ordering by mass need not follow one species through a crossing.

A shorter attempted repair inserts −15050t/99 at C₁₁ and omits S. This preserves the chosen eigenvector and fixes the determinant slope. Opposite characteristic signs at 0 and 1/2 show that another state has become lighter than the nominal relic. Reject this repair.

**A discriminator.** Implicitly differentiate det(λI−C)=0 twice at λ=t=1. The light second derivative in units m/f² is −800/297. The single-field S₁ gives −8 and a linear mass gives zero. A measured second background response could separate these models. A finite-frequency pair or reheating amplitude needs the heavy exchange diagrams. Equality of the cold low-momentum determinant does not impose equality of those amplitudes.

## Full momentum and matching

Write A=C(0)⊕S(0), B=∂ₜ(C⊕S), E=AB+BA, p=Euclidean momentum squared divided by m². In units of these matrices N=tr B² and P=tr(A²B²)+tr(E²)/2. For R=(pI+A²)⁻¹ the t² coefficient L of log det[pI+(A+tB)²] is tr(RB²)−tr[(RE)²]/2. Use p>0 before the origin limit.

| Block | N | P | L(p) |
|---|---:|---:|---|
| C | 404 | 60600 | 404(p+50)/(p+100)² |
| S | 50 | 8750 | 50(p−50)/[(p+25)(p+100)] |
| Combined | 454 | 69350 | 2(227p²+16400p+127500)/[(p+25)(p+100)²] |

In physical units N acquires (m/f)² and P acquires m⁴/f². The reverse links in S give a **negative** low-momentum response. Nevertheless the combined chain obeys 0≤pL≤N and 0≤p(N−pL)≤P by exact coefficient signs. The null slope of the light state alone misses both large-momentum coefficients.

For two weak components the isolated Dirac one-loop potential in the symmetric phase is −2m⁴ tr g[(A+tB)²]/(16π²), with g(q)=q²[ln(m²q/μ²)−3/2]. Here A² is diagonal with entries qᵢ and E has zero diagonal. Its t² trace coefficient is

    Σᵢ (B²)ᵢᵢ g′(qᵢ) + Σᵢ<ⱼ Eᵢⱼ² [g′(qᵢ)−g′(qⱼ)]/(qᵢ−qⱼ).

Use g″ for positive repeated entries and g′(0)=0. The zero mode is simple and has no diagonal E term. A separate 50-digit direct potential difference at t=10⁻⁹ checks the numerical result. With the parent H, the radial curvature at μ=10m is +4.67301×10⁹ H². Its derivative per ln μ² at fixed inputs is 8m⁴P/(16π² f²)=6.83452×10⁹ H². A scale near 7814.86 GeV sets this isolated term to zero. An arbitrary finite mass adjustment remains possible. No bound on the physical renormalized sum is inferred.

For the [mixed hypercharge graph](../../LAW-0263/matching.md), set s to the independent spectator mass squared, K=192(m/f)²g_Y⁴/[6(16π²)³] with g_Y=.36. Replace its one-light response by the full charged determinant. Then s C″(s)/K averages pL(p) with p=(s/m²)[u/v]w, u and v independent copies of x(1−x) for uniform x in (0,1), and w drawn with density 1/(1+w)² on the positive ray. This is the heavy-bubble substitution w=v k²/s. The deficit is bounded by √(NP/p). Integrating u⁻¹ᐟ², v¹ᐟ² and w⁻¹ᐟ² gives π, π/8 and π/2 respectively. Throughout the interval s₀(1±η) with η=.01 this bounds the average deficit by

    ε = π³ √(NP) m / [16 √(s₀(1−η))].

Integrating the second derivative with the triangular second-difference weight, the minimax residual after one common affine subtraction lies between K s₀ η²/4 times (N−ε)/(1+η) and K s₀ η²/4 times N/(1−η). Numerical evaluations of these analytical bounds give 2.459–2.516 ×10⁵ H² at 10 PeV and 3.395–3.467 ×10⁶ H² at 37.123 PeV, rounded outward. No retuning at each separate spectator mass was allowed.

## What the calibration costs

The coefficients and zeros were chosen. PQ alone permits a direct Φ entry at C₀₀ and bare mixings across the displayed blocks. Even restricting to the real texture requires extra ratios and alignments. The extra two-state determinant adjustment is independent of the light mass calibration. None of the hierarchies follows from the listed symmetries.

The winding preserves the parent's anomaly count with the same colored assignment. Each extra Dirac weak doublet adds (2/5,2/3,0) to the [one-loop coefficients](../../LAW-0262/gauge.md). Summing −Δb ln(Q/mᵢ)/(2π) over the six extra masses at Q=6.55×10¹⁵ GeV shifts the inverse couplings by (−10.37,−17.29,0). The projected combination with weights (1,−.6,−.4) misses this change entirely. A new full running and threshold fit would be needed. The new states also change the bath.

This is a charged-sector adversary only. With both blocks exactly isolated, S has an accidental conserved number and leaves another stable state. A common neutral singlet coupled to charge-zero rows through the Higgs could connect the blocks, at the cost of a new mixing choice and a fresh neutral spectrum and decay calculation. No successful relic or entropy history is assigned to this texture. The mass derivative and calibrated dimensionless responses use a supplied background field, metric and reference masses. They provide no absolute clock or ruler.

Run `bash replay.sh` in this directory with [the study dependencies](../requirements.txt). Exact algebra and numerical evaluations are identified above. This internal check shares the parent diagram convention and calibrations.
