# Can shear count invisible particles?

[Forecast](plan.md) · [Checks](check.py) · [Results](check.log) · [Follow-up](tail.md) · [Vector bound](tail.py) · [Certificate](tail.log) · [Replay](replay.sh)

**Decision.** [Agent B #484](https://github.com/prabhatg/no-time-physics/pull/484) reproduces the zero-mass ratio. The inference of a hidden flux from it fails. Even **four** massless vector kernels exclude the two inherited gravity targets together in this model. No number of additional minimal neutral scalars can repair that conflict. This is a constraint on one proper-time prescription and its fixed calibration. It does not exclude the Standard Model.

## What is counted

Use the [LAW-0223 kernels](../../LAW-0223/shear/README.md) in 3+1 dimensions continued to a Euclidean metric. All masses and frequencies use one cutoff, set to one, with c=ℏ=1. Write t for squared mass and Q for squared external wavenumber. Use

    A(Q) = ∫₁^∞ exp(−tτ) K(Qτ) dτ/τ²,
    B = A(0),    N = A(1) − 4A(1/4) + 3B,    p = N/B.

The simultaneous 1% targets are B* = 8 ln(2)/3 and p* = .44392331348. These are inherited model benchmarks. There is no fit to experimental gravity here. Denote a=(1−y²)/4 and let F,T be the integrals of exp(−ua) and y² exp(−ua) on 0≤y≤1. K equals T−2ξ for one complex scalar, F−2T for a Dirac field and T−2F+1−uF/2 for a real Maxwell field including ghosts. A real scalar counts half. No additional curvature contacts of order Q² or higher in A are included.

**Analytical counting.** For a free massless Weyl determinant, the chiral projector inserts (1±γ₅)/2. The γ₅ trace is parity odd and cannot contribute to this parity-even response on the chosen shear. Equivalently, the two conjugate chiral blocks of the squared Dirac operator have paired nonzero eigenvalues. Count half a Dirac field, excluding zero-mode and phase effects. This is a parity-even free response. Gauge and gravitational anomalies are outside this test. The assumed three-family counts are 3×(6+3+3+2+1)=45 Weyl fields, or 48 with right-handed neutrinos. The four real Higgs components count as two complex scalars. Treat the 8+3+1 adjoint generators as free Maxwell kernels in the quadratic flat-connection approximation. This neglects strong coupling, thresholds from confinement and gauge self-interactions.

For a massive free vector use the constrained determinant ½ Tr log(Δ₁+t)−½ Tr log(Δ₀+t) for the one-form and scalar Laplacians. The scalar subtraction removes the exact longitudinal modes since Δ₁d=dΔ₀. Thus add one real minimal scalar to the mass-shifted vector-plus-ghost kernel. Giving a mass only to the gauge kernel would miss this contribution. The mass panel uses 9 massless vectors, 3 massive vectors, 1 radial real scalar, 21 charged Dirac fields and 3 massless neutrino Weyl fields. The t values are dimensionless proxy choices. No individual observed masses or dynamical Higgs mechanism are inferred.

## Separate the ratio from the normalization

**Certified algebra and intervals.** In [check.py](check.py), integrate the heat time first. Use J(x)=exp(−x)−x E₁(x), x=t+Qa, and the vector extra term −QE₁(x)/2. At t=0 expand J and E₁ through order 25 and integrate angular powers. The logarithmic moments use ∫₀¹ y²ᵏ log(a) dy = −2 Σⱼ₌₀ᵏ (2j+1)⁻¹/(2k+1), obtained by differentiating the beta integral. For 0≤x≤1/4 the first omitted regular terms are below 10⁻²³. At t>0 use complex Arb quadrature on the analytic right half-plane.

| Zero-mass content, complex scalar / Dirac / vector | B | p | Extra minimal complex scalar weight for p* |
|---|---:|---:|---:|
| 5 / 1 / 1 | 1.33333 | .444913 | already within 1% |
| 4 / 7 / 1 | 3 | .443146 | already within 1% |
| 2 / 22.5 / 12 | 1/6 | 35.428523 | 56.341215 |
| 2 / 24 / 12 | 2/3 | 9.149896 | 56.082398 |

For a proposed extra scalar with Bₛ,Nₛ the continuous weight is (N−p*B)/(p*Bₛ−Nₛ). Rounding to 56 in the 45-Weyl example gives p=.445798 and B=18.8333. As another way to fit p alone, adjusting ξ on the two original scalars to −3.283656 shifts B by −4ξ and leaves N invariant. This changes the action, and neither choice matches B*. For the minimal scalar and Dirac class without vectors, the previous upper bound .390354 excludes p* by convexity.

### Why masses cannot repair the joint test

**Analytical with exact rational and interval certificates.** For u=τa write g(u)=3−4 exp(−u/4)+exp(−u), h=g′≥0. The vector integrand of N before multiplication by exp(−tτ)/τ² is

    f(τ) = ∫₀¹ [(y²−2)g(u) + τ h(u)/2] dy.

The constant in K cancels. Always f≥−5 since g≤3. For τ≤12, u≤3, and uh−g≥0. Its derivative uh′ changes sign only from positive to negative and the endpoint values are 0 and .1074176. With 2a≤1/2 this gives f≥0 there. Hence Nᵥ(t)≥−5/12. Scalar contributions to N are nonnegative since the improvement term cancels. For Dirac, 1−2y² and g(τa) are both decreasing in y. Their integral product is at least the product of their means, by integrating the product of pairwise differences. Thus Nᴅ≥0 too. Nine massless vectors and three massive vectors already give N≥9(.2406780056)−15/12>.916, exceeding the simultaneous upper target B*p*×1.01²=.83703746.

**Exploratory stronger result.** [tail.py](tail.py) expands f(24x)/x² through degree 48 after removing the double zero. The degree-n coefficient of f(τ) for n≥2 is

    (−1)ⁿ (1−4/4ⁿ) [∫₀¹ ((y²−2)aⁿ + n aⁿ⁻¹/2)dy] / n!.

On 0≤x≤1, τa≤6x. The exponential remainders through degree 50 for g and 49 for h, divided by x², are bounded together by 10·6⁵¹/51!+24·6⁵⁰/50! < 7×10⁻²⁵. The exact minimum Bernstein coefficient exceeds 1.17. Therefore f≥0 through τ=24. The integral of f/τ² on [1,24] exceeds .24631659. Multiply this lower bound by exp(−24t) and deduct at most 5 exp(−24t)/24 from the tail. We obtain

    Nᵥ(t) ≥ .037 exp(−24t) > 0.

Consequently four massless vectors alone force N≥.962712, nine force N≥2.16610. All further fields of the stated types add nonnegative N. Z3 checks the two contradictions and the convex bound under the reported rational bounds. Rescaling the cutoff relative to the shear wavelengths, allowing new higher-curvature terms, or replacing the free determinants changes the comparison. Passing the A(1)>0 screen in a ratio fit does not prove positivity at every frequency.

## Thermal and electrical cross-checks

At ordinary massive squared mass .001 the baseline B=.125124, p=46.3111. The table changes only the mass of the extra neutral species. The 15 cases and rounded-count failures are in [check.log](check.log).

| Neutral squared mass | Rounded added count | p | Added pressure / photon pressure at T=1/8 |
|---:|---:|---:|---:|
| 0 | 55 | .446476 | 55 |
| .001 | 54 | .445147 | 52.8723 |
| 1 | 268 | .444250 | 1.46844 |

**Numerical.** For one free complex species in equilibrium at zero chemical potential the ideal pressure relative to photons is −45/π⁴ times the integral from zero to infinity of u² log[1−exp(−√(u²+t/T²))]. Two integration ranges check convergence. This is the ordinary uncut gas with the same mass and temperature units, not a proof that the regulated gravity kernel generates thermal occupation. No thermalization is imposed on a real hidden sector.

**Conditional.** For the external Abelian current, use the charged-fermion contribution only. The sum of squared charges for 21 Dirac fields is 3[1+3(4/9+1/9)]=8. The Feynman parameter integral ∫₀¹ 2x(1−x) dx=1/3 gives the induced inverse fine structure contribution 8 E₁(t)/(3π) at zero momentum. This ranges from 11.2370 to .186219 on the five masses. At t=.001 it is 5.37438 for every neutral choice. This partial contribution misses 137.036. Charged gauge fields, bare terms and running are excluded from this diagnostic. Adding neutral pressure alone leaves the electrical result unchanged.

## Flux bias and the missing information

For the [LAW-0224 pulse](../../LAW-0224/theory.md), let F be the entrance visible squared derivative, H the hidden contribution and ΔH=k ΔF. At fixed shape contrast with K=1, d=1/2, Δs=1/2, ΔF=2/(1+k), the switched inference divided by K is 6(1+k)/(6+k). The short-width limit is 1+k. With k=0 a fixed hidden beam cancels. With k=1 the finite estimate is 12/7 and the short estimate 2. An exact copy of the *whole* profile, including the quadratic stress component, instead admits half K at every width. This calculation assumes the required flux is available. A free massless real scalar depending only on the null coordinate supplies stress Tₓₓ=(∂ₓφ)² and solves the massless wave equation there. Massive species are not exact null beams.

Vacuum determinant multiplicity specifies none of the occupations, coherent routing, geometric overlap or conditional drift. At fixed matter spectrum the shear calculation has zero Fisher information about the independently varied routing coefficient k. Neither a hot gas nor a vacuum contribution automatically forms a null pulse. A ratio fit can coexist with zero or nonzero bias. The joint gravity fit fails even before bias. These are analytical and synthetic checks of supplied metric, mass, temperature and frequency scales. Durations and lengths use background inputs throughout this module. A fundamental metric remains allowed.
