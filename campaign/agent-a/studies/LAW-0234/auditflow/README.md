# Which modes encounter the kinetic pole?

[Protocol](plan.md) · [Independent interval implementation](critical.py) · [Kinetic test](proof.py) · [Canonical controls](canonical.py) · [Gradient control](gradient.py)

**The momentum sign change is confined to wavelengths much longer than the Hubble radius throughout the parent’s positive-gradient window.** It cannot describe a locally prepared short-wave ghost there. This does not decide the fate of a pre-existing cosmological perturbation.

## Bounds at every wavelength

Use the [parent scalar formulas](../../LAW-0233/scalar.md) as inputs. Write q=k/B for the physical hub wave number and H for the hub expansion rate in mass units. Let R be the supremum of q/H over nonpositive S directions on the interval from positive infinitesimal loading up to the first gradient boundary. The numbers in the first two columns are [interval certificates](proof.log) conditional on this action, the background branch and the [parent endpoint bounds](../../LAW-0233/certificate.md). The lower witnesses have negative determinant and hence indefinite S.

| Family | R bracket | Maximum duration of sign-loss window in ln B | Maximum light phase during a continuous nonpositive episode |
|---|---|---|---|
| Reference f≈.991396911 | [.3506,.351] | <.299 | <.105 radians |
| f=27/32 | [.330,.332] | <1.015 | <.337 radians |

The proper ratios coincide in all three metrics since qᵢ=k/(Byᵢ) and Hᵢ=H/yᵢ. In particular a wavelength 2π/q at the pole exceeds 17 Hubble radii. This is a local hierarchy, with no identification of a Hubble radius with a particle horizon.

**Derivation.** Let S(q)=S₀+q²S₁+q⁴C⁻¹. Test S₁, C⁻¹ and S(αH) for positive first minor and determinant. These tests suffice for all q≥αH by adding positive semidefinite matrices. Set α=.351 and .332 respectively. The proof covers d=y_R−1 from 0 to 4.6796875 and 4.359375, just past each gradient upper bracket. Test det S<0 directly at d=4.6778 and 2.34 for the lower witnesses. At zero density only the limiting formulas are used. The expanding gauge degenerates in vacuum.

The code solves the background equation for z=(y_L−1)/d by strict interval endpoint signs with 128-bit Arb. Float bisection merely proposes the center. Write u=1+zd, v=1+d, λ=e_L/e_R and x=3H²=c(u³+v³−2) with c=p/(1−2p). The residual divided by d has derivative in z equal to 2ux+u²[12u−9+3c(u²−λv²)] for d>0. This is positive for u>.8, v≤7.75 and λ≤5/27 since x≥−c and c<.009. The d=0 limit is linear. Brackets are required to lie inside the uniqueness domain. The matrix solve for −yᵢ′/d uses the differentiated two leaf equations. Positivity of −y_R′/d enforces monotone loading. The identity

    wᵢ = (3+2D/yᵢ)/Jᵢ,       Jᵢ=6yᵢ−3+2[x+3yᵢ(yᵢ−1)]/yᵢ

avoids subtracting two nearly equal terms in the lapse. Here D=−x−x′/2 and primes denote ln B derivatives. [Z3](canonical.log) checks the cancellation. An initial exploratory attempt using the difference form and loose root radii exhausted a 100000-subdivision budget on f=27/32. The new enclosure passes a stricter bound with 9013 subdivisions. No failure is interpreted as an exclusion.

**Operational consequence.** Assume no faster transfer than a null ray on one of the three supplied metrics. In the sign-loss range wᵢ<1 on both leaves, checked above d=1, with load at d=1 below either kinetic threshold. E∝B⁻⁴ bounds the total ln B interval by ln(2645/803)/4 or ln(2433/42)/4. A comoving spatial phase kΔχ along a radial light ray is bounded in magnitude by ∫(q/H) d ln B. During a continuous nonpositive episode its bound is the upper α times the relevant duration. This rules out assembling a full-wavelength baseline by one-way causal exchange during such an episode. Pre-existing correlations, observations of a local gradient, and later collection of data remain possible. A sign inferred from global Fourier amplitudes requires additional observational assumptions. Durations and lengths in these estimates come from the background. A fundamental metric with the same record law remains possible.

## Why regularity and sign are different questions

Consider one normalized canonical pair with Hamiltonian (a p²+2bpx+cx²)/2. The generating function F₂=xP+f(t)P²/2 gives Q=x+fP, p=P. Including ∂F₂/∂t, the transformed momentum coefficient is a−2bf+cf²+f′. At a chosen time set f=0. Choosing f′ changes the sign arbitrarily while the measured x=Q−fP and its velocity stay fixed. This requires mixing position with momentum. A nonsingular point transformation alone preserves the sign.

For a unit oscillator over −1≤t≤1, take f=−2t(1−t²)². The transformation and Hamiltonian agree with the originals at both endpoints. The transformed coefficient becomes negative at the center, despite exact bounded oscillator motion. Conversely H=t p²/2+b x p gives smooth equations and a sign crossing for **every** b. With p initially zero it stays zero and x grows by exp(bΔt), arbitrarily large at fixed interval. Its triangular transfer has reciprocal diagonal entries and determinant one. [Z3](canonical.py) tests the shear identities, both signs, invariant zero momentum and the compatibility of large gain with unit symplectic area. The oscillator and triangular-flow solutions are analytical examples. They do not remove or prove a physical instability of the actual metric solution. They invalidate a conclusion based solely on pole regularity, chart sign or symplecticity.

## Separate short-wave challenge

Exploratory interval screen for the reference split over expansion from d=6.75 to 4.675, spanning the high-load B⁻⁴≈10⁶ example and the first gradient zero. Supply q_initial=117m at E_initial/p≈9762.64. This is a conditional ceiling motivated by the earlier flat benchmark. A cosmological cutoff could differ. The negative principal speed squared starts at −.002331 and the nominal instantaneous Γ/H starts at 4.77, where Γ=q√max(0,−λ_min) and λ_min is the smaller generalized gravity eigenvalue of G relative to K. For fixed comoving k the hub q scales as E^(1/4). On 4096 d intervals [Arb](gradient.log) encloses

    1.11 < ∫ Γ dt_hub = ∫ (Γ/H) |d ln E| /4 < 1.14.

Thus exponentiating this principal diagnostic alone gives a factor below 3.14 in that interval. Lower initial q scales the integral linearly. The code evaluates the entire integrand on each interval and multiplies by its positive log-loading width. The 1024-cell control gives a wider enclosure. Near the turning point the adiabatic approximation fails. The integral is **not a bound on physical amplification**. Evolving eigenvectors, constraints, friction, finite-frequency terms and initial data can change the transfer. A physical test needs the full retarded dynamics and a controlled cutoff.

Run `bash replay.sh` with the parent Python dependencies. The three generated logs and hash checks use no external data.
