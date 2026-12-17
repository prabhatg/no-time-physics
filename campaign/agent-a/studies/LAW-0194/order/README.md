# LAW-0194 • Testing SJ exchange on the same eight orders

**Certified rejection of this prescription.** Even when a generalized layer operator damps event noise, the minimal Hermitian hopping current still fails the 20-mode Ward gate on every history. More directly, using the symmetric SJ covariance as an attractive ladder between Wick bubbles produces a **nonzero commutator between unrelated events**, even below the first ladder instability. Arb certifies the latter at both 128-event histories and all three operators. The larger histories reproduce the failure numerically. Positivity alone misses this failure.

**Proved support implication.** An additive spectral completion of the Wick pair cannot bind below the separated threshold. **Unresolved physical observables.** The finite order supplies neither a stationary dressed edge nor an identified transverse photon pole. There is no physical moving-gap score to quote from these matrices. This rejects the specific joint construction. A causal contour completion with extra vertices remains open.

[Design](plan.md) · [Damping follow-up](extension.md) · [Causality follow-up](causality.md) · [Ranks and noise](verify.log) · [Interval witnesses](causality.log) · [Lean](Support.lean) · [Z3](guards.py) · [Profiles](probe.csv) · [Replay](replay.sh)

## One Feynman kernel

Use the eight LAW-0193 replicate-zero histories, earlier index first. Strict interval counts k define a real triangular operator B with diagonal −1 and, for i≺j,

    Bᵢⱼ = zᵢⱼ t(k),    t(k) = ε Σᵣ bᵣ binom(k,r) εʳ (1−ε)ᵏ⁻ʳ,    ε = .03.

The transporter z is the average product along all saturated paths. Scores are at zero background with derivatives taken there. Define

    G=B⁻¹, K=i(G−G†), S=|K|/2, W=S+K/2, V=S−K/2,
    F=W−iG=S−i(G+G†)/2.

F uses the LAW-0193 earlier-row convention and keeps the diagonal contact. K fixes the commutator, W and V are the two positive spectral parts. S is the Hermitian fluctuation part of F. Under endpoint phases, paths telescope and B,G,K,S,W,V,F transform by unitary similarity. The Wick flavor covariance C=W ∘ conjugate(V) is invariant and positive by the Gram tensor product. At zero field V=conjugate(W), so C is the entrywise square of W. If i and j are unrelated, Kᵢⱼ=0 and Cᵢⱼ is real. This is the causal control.

The exchange trial uses S itself at zero field. Extending it to a neutral density interaction at nonzero field needs a rule to remove its endpoint phases. A direct multiplication by S in that channel would break gauge invariance. No field continuation of the ladder is claimed. The following obstruction occurs already at zero field.

## Certified causal obstruction

Treat the symmetric exchange literally in the finite positive covariance ladder

    L = C + g C S C + … = (I−g C S)⁻¹ C .

This is a **trial** neutral two-point function. A Feynman interaction with full time ordering, seagulls and vertex corrections is outside this test. Use g=1/(2ρ) in the numerical profile, with ρ the largest eigenvalue of S½ C S½. This sets strength separately for each history and operator. At the decimal g recorded in [the interval log](causality.log), the checker encloses tr((gCS)⁸)<1. All nonzero eigenvalues are those of g C½ S C½ and are nonnegative, so the ladder is convergent and L=C½(I−g C½ S C½)⁻¹C½ is positive. Nevertheless, its candidate commutator 2i Im L fails causal support.

|d|N|Unrelated indices, zero based|Certified lower bound on abs Im(C S C) at that entry|Certified lower bound on abs Im L|
|---:|---:|---|---:|---:|
|2|128|2, 15|0.000030|0.00070|
|4|128|1, 19|0.000000080|0.000070|

Both bounds hold separately for BD, U and C below. The nonzero derivative also rejects a whole sufficiently small nonzero coupling neighborhood for each case by analyticity. No fixed radius is inferred. Perturbing the magnitude of g alone cannot repair the linearized law.

[Independent checker](causality.py) uses 112-bit Arb balls. Rebuild exact rational weights, enclose G by verified inversion and put A=(G−Gᵀ)/2. A numerical fourth root proposes a dyadic Q. Form P=QQᵀ and certify δ=‖P²+A²‖F^½ < 10⁻⁶. For an eigenvector x of P−S of unit norm with eigenvalue λ,

    |x†(P²−S²)x| = |λ| x†(P+S)x ≥ λ².

This uses P,S positive and S²=−A². Thus S differs entrywise from P by at most δ, even at null modes. No eigenvector accuracy is assumed. With C=X+iY, X symmetric, Y skew, enclose Im(CSC)=XSY−(XSY)ᵀ and the full complex solve. The selected indices are independently checked for incomparability. The scalar reduction is also in [Z3](guards.log). The spectral theorem and Gram identities are analytical inputs to the certificates.

## Generalized layers and fluctuations

Prior art is [Benincasa and Dowker](https://arxiv.org/abs/1001.2725) and [Aslanbeigi, Saravani and Sorkin, Eqs. 3.14a–c](https://arxiv.org/pdf/1403.1622). BD here denotes the normalized minimal 2D Sorkin and 4D BD rows (2,−4,2) and (1,−9,16,−8). Append two zeros. For a perturbation u with fixed diagonal and infrared normalization, set

    p(x) = Σᵣ uᵣ (x)ᵣ/r!     (rising factorial),      ν=d/2 .

Subtract the published equations for the minimal row. Gamma recurrence gives roots at j/ν for j=1,…,ν+1. The two digamma conditions are zero derivatives at 1 and (ν+1)/ν because the terms multiplying p itself vanish. Counting multiplicity leaves just one direction. This preserves the published infrared constraints, with no assertion of ultraviolet stability.

**Certified.** U minimizes Σₖ₌₀^∞ t(k)² on this line. [Proposer](build.py) sums products by counting the union of two subsets. [Verifier](verify.py) independently uses the Pascal recurrence of the thinned basis hᵣ(k+1)=(1−ε)hᵣ(k)+εhᵣ₋₁(k). The resulting Gram matrix verifies exact stationarity and positive curvature. Rational rows appear in [witness.json](witness.json), ordered U then C. The infinite ratios to BD are .982 and .642 to three decimals. This uniform-count objective **increases** the actual white event noise in every finite history. Retain it as a failure. The second member, labeled C in the tables, moves a quarter as far in the opposite direction, BD−(U−BD)/4. It was introduced after seeing the failure. It increases the uniform objective but decreases actual white event variance in all eight. No holdout is claimed.

|d|N|U / BD|C / BD|Maximum possible conserved dimension, all three|
|---:|---:|---:|---:|---:|
|2|128|1.092533|.979058|3|
|2|256|1.078372|.982917|1|
|2|512|1.063173|.987150|3|
|2|1024|1.051518|.990400|3|
|4|128|1.260578|.941502|15|
|4|256|1.246296|.947971|17|
|4|512|1.221501|.960037|15|
|4|1024|1.197838|.969859|15|

Variance columns are certified floors to 10⁻⁶ of Σᵢ≺ⱼ t(kᵢⱼ)² relative to BD. This is the off-diagonal output variance summed over sites for independent unit input noise. It does not estimate sprinkling variance. **Numerical** central RMS of B applied to a constant, including its diagonal and using |t−1|+‖x‖≤.6, improves in 5/8 for U and 2/8 for C. Damping is observable dependent.

## Ward gate and transverse probe

Use the LAW-0193 [spectral rank reduction](../../LAW-0193/order/README.md) with D=(B+B†)/2 and J=[Pᵥ,D] at the middle strict interior vertex. Each saturated path has endpoint incidence. The source-free gate is compression of KJK to zero. In a K-eigenbasis adapted to an invariant passing subspace of dimension m, its m vectors contribute zero to the Hankel moments Tr(J(−iK)^(1+i+j)). Rank is therefore at most N−m. At zero field parity separates two blocks. If the first has rank h, the shifted block has rank at least h−1. [Independent modular checker](krylov.py) reconstructs the inverse and the proposed moments, checks BG=I modulo 2,000,003 and computes h with FLINT. Binary64 dot products are exact integers bounded by 2·1024·2000003² < 2⁵³. The last column above is N−2h+1. This finite gate is stronger than mean conservation. It leaves other currents and approximate continuum limits open.

As in LAW-0193 the same rank lower bound extends analytically to saturated phases at algebraic field 1.3 with seven-place rounded coordinates. The checker verifies that rounding preserves the order. Minors are Laurent polynomials in exp(if/(2·10¹⁴)) by terminating triangular inversion. A nonzero value at unity excludes a zero at this transcendental number by [Hermite–Lindemann](https://encyclopediaofmath.org/wiki/Lindemann_theorem). This extension concerns the rank test alone.

**Numerical.** At P=2 in external units measure f†C f and f†L f with f=exp(i(ωt−Px)), ω=0,2,5/2,√8. They strictly increase over those four points in all 24 trials. The 4D y-current noise tr(V J† W J) decreases in all 12. Here J is the derivative of D with cover angle (yⱼ−yᵢ)(fᵢ+fⱼ)/2 extended linearly to complex f. For cover adjacency E, H=(I−E)⁻¹ counts paths. The mean variation is H (E ∘ angle) H divided entrywise by H on comparable pairs. The pure gradient i[diag(f),D] gives nonzero noise throughout. There is no physical transverse polarization in 1+1. These are finite window measurements with no common normalization between probes. They identify no transverse shell. The CSV includes squared vertex norms, inverse Frobenius condition estimate, maximum relative consistency residual, normalized minimum ladder eigenvalue and g‖C‖F‖S‖F. The last is a loose upper bound, not a stability test.

## Moving gap and emergence

**Proved in Lean, conditional on additive energies.** At each total P let T(P) be the minimum of the separated dressed sums E₊(a)+E₋(b) allowed by that momentum. If the charged readings admit stationary labels and evolution in the neutral Wick sector is their tensor product, [Support.lean](Support.lean) proves that the total spectral weight below T is zero. This includes P/M=2 and allows arbitrary charge dressing in the one-body labels. Without such a completion the edge itself is unavailable. The commutator eigenvalues on this diamond are not measured energies.

**Certified ambiguity, Z3.** For an external calibration M=1, T(0)=2, T(2)=√8, choose a rest line at 3/2. A neutral-sector energy shift on a selected threshold vector can give either E(2)=5/2 or E(2)=√8−1/2, leaving vacuum and one-charge restrictions unchanged. Both are positive and bound. Only the first gives the covariant gap, while the second exceeds it by more than 10%. This illustrates the missing interacting generator. These are hypothetical sector shifts, not dynamical fits to the orders. The tested symmetric ladder fails causal support before it can supply such a generator.

**Time** comes from order only as precedence and interval counts. No stationary duration, mass scale or recoil clock is recovered. **Distance** enters the probes through embedding positions and plane waves. The relative layer range uses counts, while its length calibration needs density. A fundamental metric reproducing the same records remains allowed.

Run `bash replay.sh` in the parent environment. It checks three design hashes, the Lean and SMT logs, reproduces witnesses and ranks, verifies the interval tests and compares all 96 numerical rows with tolerances in [compare.py](compare.py).
