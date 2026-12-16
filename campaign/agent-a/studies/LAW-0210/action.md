# What selects the connection seen by a charge?

[Preregistered questions](plan.md) · [Real identities](Connection.lean) · [Exact contractions](identities.py) · [Response data](probes.log) · [Stability](stability.md)

## One quadratic action and three different couplings

**Analytical construction.** Use the [inherited matter and stress table](../LAW-0208/budget.md), with one positive filter per row acting on both current J and shear T. The main example has k=5, 62 old neutralizations at squared threshold 8, free photon shear 1/3 up to 1, B=8 log(2)/3 and Z=4π/α with α=1/137.036. Work in tower units with ℏ=c=1 and M_P²=B/(2π). Set M_j=∫tʲφJ dt summed over rows. For squared spectral masses t define the probability measure dw=φJ dt/(Zt), τ=⟨t⟩=M₀/Z, C=1/τ. Averages use dw. Momentum Q is positive spacelike momentum **squared**. The electric function X=⟨t/(Q+t)⟩ differs from the normalized gravitational response X_g.

Take Abelian fields B_t and an auxiliary A. In signature −+++ the local Lagrangian is

    √−g [ ⟨−F(B_t)²/4 − t(B_t−A)²/2⟩ + L_m(ψ,∇−ieV,g) ],   e²=4πα.

All connections shift by the same gradient and V has unit total weight. The matter phase is e times the gauge parameter. Keep the scalar seagull. Dirac matter uses the metric spin connection. Work first with finite positive weights. After gauge fixing there is a common Maxwell mode and positive Proca differences. Completing the mass square gives

    P=⟨t B_t⟩/τ,   U=⟨B_t⟩,   χ=A−P,
    ⟨t(B_t−A)²⟩ = ⟨t(B_t−P)²⟩ + τχ².

The source-free constraint gives A=P. For charged matter **hypothesize** exact reflection χ→−χ and use V=P. This forbids a linear χ vertex. It permits other couplings including U and local current interactions. Keep direct V=A as the previous rival. External probes are conserved and the computed exchange is quadratic in the probe. The continuum is a spectral representation of a two-point function. Counting its oscillators as an extra independent tower of elementary gravitational sources would require a new budget.

At fixed A the Euclidean transverse inverse of each B mode is Q+t. Substitution gives QX for A, a P-to-A transfer F and a direct B exchange. Completing the square **including** the current gives

    F=⟨t²/(Q+t)⟩/τ=1−CQX,          D_A=1/(QX),
    D_P=F² D_A + CF = D_A−C,       D_(P+λχ)=D_P+λ²C,
    D_U=D_UP=1/Q,                 D_(bP+(1−b)U)=1/Q+b²(D_P−1/Q).

The common mode U diagonalizes the kinetic form. Each other eigenmode contributes a positive squared residue to diagonal exchange. In the compact case the bounded nonnegative mass operator on L²(dw) is multiplication by t minus |t⟩⟨t|/τ. Its constant normalized zero mode has residue one. The spectral theorem gives D_P=1/Q+∫dν/(Q+t), ν≥0, total weight including the zero mode W=⟨t²⟩/τ². Jensen also gives X≤1/(1+CQ). Dropping CF gives the wrong pole sum. [Lean](Connection.lean) checks the integrated transfer, reduction, positivity implication and contact criterion. [Exact symbolic inversion](identities.log) checks 2, 4 and 7 unequal modes.

## Failure of a microscopic closure test

The physical inverse coefficient is X_P=1/(QD_P)=X/F. At every Q>0 it is greater than X [proved](Ultraviolet.lean). At Q=M_P² the excess is .0035219073 and the two QD readings are 67.0992 and 54.2735. At 200 GeV F differs from unity by only 3.205×10⁻³³. The [full table](probes.log) includes the λ=1/2 and b=1/2 rivals. On a regular timelike cut Im(X/F)=Im X/|F|² by the real fractional linear transformation. Gap poles of the inverse must be treated separately. The exchange poles and cut of D_P agree with D_A, since their difference is local.

The physical inverse tends to 1/W=.0057316111. A dispersion integral over the original normalized positive measure alone tends to zero. Moreover, if every inducing particle couples only to P, its vacuum polarization in B coordinates is proportional to pᵢpⱼ, pᵢ=wᵢtᵢ/τ. The sum has rank at most one, incompatible with the full diagonal Maxwell coefficients for two or more positive rows [certified](identities.py). This argument addresses direct induction of that matrix, allowing alternatives with other currents or auxiliary representations. It forbids interpreting the stipulated Maxwell terms as having been generated again by those same loops. There is no closed microscopic derivation here. At fixed probe accuracy even a measured low-energy contact would require independent matching.

## Metric variation and the fourth-order test

Vary the same action before imposing the constraint, at fixed scalar masses and weights. For W_t=B_t−A the extra stress is

    ⟨F_μλ F_ν^λ − g_μν F²/4 + t(W_μ W_ν − g_μν W²/2)⟩.

Add the Hilbert stress of L_m including the covariant vertices. Only the sum is conserved on shell. Elimination commutes with first variation on stationary fields. For a linear term +e j·χ elimination adds +e²C j²/2 in this signature. At fixed contravariant current the resulting tensor contribution is e²C(j_μ j_ν+g_μν j²/2). A physical matter current also varies with the metric and the normalization of the source. This fixed-current expression alone is not its measured stress. The projected vertex does not excite that local term. The metric remains prescribed. Covariantizing the filtered matter determinant and its measure would require more data.

The [matched-core diagnostic](../LAW-0209/stress/README.md) compares transverse stresses in binding units. We retain the product metric prescription including its center motion, both cores and the force jump. For a=κR=1/8, κ=m_eα/2 and qR=4, q=16αm_e. With x=r/R, f=1+a(1−x²)/2 and ρ=4x² f(1−x²)²(x²−c) centered to integrate to zero, use the exact common norm I. The jth term is

    (−1)^j 2^(2j) ∫ρ x^(2j−2) dx [−2j²/(2j+1)−3j] / [(2j)! a² I].

The j=1 term vanishes. Sum through j=19 and bound the rest by twice the absolute coefficient sum of ρ times 2⁴⁰/(38! a² I), under 10⁻²⁰. The difference is −.021488598928. Even **imposing** F(q²) on the external transverse metric reading changes this by only +6.582×10⁻⁴⁸, and leaves the leading q⁴ term intact. The original 1% gate still fails. Electromagnetic projection does not require this metric prescription. These matched cores were supplied independently, so this checks the transfer of their signal, leaving a full microscopic recalculation of the bound stress open.

## Local matching to the direct-source rival

For opposite charges extract just the extra potential −g_R δ³(r), g_R=4παC. Keep the nonlocal polarization common. For reduced mass μ, first-order Coulomb perturbation theory gives ΔE₁=−g_R(μα)³/π, ΔE₁/B₀=−8Cμ²α² and Δν₁₂=−7ΔE₁/(16πℏ). [Lean](EFT.lean) proves the fraction. [Arb](probes.py) uses the prior m_e, ℏ, Planck conversion and [proton mass ratio](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme) 1836.152673426 as fixed inputs.

| Direct minus projected | ΔE₁/B₀ | ΔE₁ in eV | Δν₁₂ in Hz |
|---|---:|---:|---:|
| Positronium | −2.39293×10⁻⁴⁸ | −1.62787×10⁻⁴⁷ | 3.44416×10⁻³³ |
| Point hydrogen | −9.56131×10⁻⁴⁸ | −1.30017×10⁻⁴⁶ | 2.75083×10⁻³² |

Using the whole matched M₀ changes Agent B's old-row estimate. These terms exclude proton structure, annihilation and all other radiative or derivative matching terms. They are far below any practical test. Adding a finite four-current coefficient can offset them exactly at this order.

For the isolated contact at energy −κ²/(2μ), a hard three-momentum cutoff K gives the free bubble G=μ[K−κ atan(K/κ)]/π². Integrate p²/(p²+κ²) to obtain this expression. The geometric amplitude −1/(1/g(K)−G) equals −g_R at threshold for 1/g(K)=1/g_R+μK/π². The subtracted finite inverse term tends to μκ/(2π). For positronium at κ=μα the finite-energy relative error decreases from 3.796×10⁻⁵⁰ to 3.809×10⁻⁵¹ as K goes from 10κ to 100κ. Threshold matching alone leaves derivative dependence.

**Coulomb check.** Match an attractive shell −g(R)δ(r−R)/(4πR²) at one energy. The exterior logarithmic derivative L=u′/u differs from the regular interior L_C by −μg/(2πR²). Both solve L′=−2μα/R−2μE−L² along the fixed exterior and interior solutions. Thus g′=(2/R−2L_C)g+μg²/(2πR²). At E=−μα²/2, L_C=1/R−μα. Writing κ=μα, the invariant is

    exp(2κR)/g(R) + μ[2κ Ei(2κR)−exp(2κR)/R]/(2π).

At g(1/μ)=g_R the ratios g(2/μ)/g_R and g(10/μ)/g_R are 1.01470 and 1.14037. The apparent large fractional variation mostly cancels against the regular wave density. This is single-energy running of a boundary condition, without claiming a shifted eigenstate at that energy. Neither calculation licenses extrapolation of a perturbative energy shift to infinite cutoff.
