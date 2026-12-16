# Does the 49.525 ppm margin survive Dirac currents?

[Forecast](plan.md) · [Cutoff forecast](cut-plan.md) · [Lean](Spin.lean) · [Exact currents](formal.py) · [Thresholds and boosts](rates.log) · [Planck bound](cut.md) · [Replay](replay.sh)

**Independent physical challenge.** The compensated projected photon of [LAW-0210](../../LAW-0210/action.md) gives a critical ratio .99995048 for spinless point charges. For the instantaneous transverse Dirac reduction below, it gives **1.702558**, far above the critical value one. The singlet collapses in the infinite momentum model. With momenta restricted to the unreduced Planck mass, the [binding interval](cut.md) still passes 1%. A different reduction agrees for every elastic Born amplitude and is subcritical and within the 1% binding gate even when uncut. The ultraviolet conclusion depends on the off-shell interaction.

## One conservation test

Start with two distinguishable equal-mass Dirac fields of opposite charges ±e minimally coupled to P. Omit annihilation, subtract isolated one-particle self energies by using their specified masses, retain the positive-energy two-body subspace in the CM, and evaluate the quadratic exchange without further loops. Use the LAW-0210 D_P(Q)=∫dμ(t)/(Q+t), μ=δ₀+ν ≥0, W=∫dμ. Metric contractions below use (+−−−). Let incoming momenta be ±q and outgoing ±p. Bold directions are implicit and p,q without vector operations denote magnitudes. Write E_p=√(m²+p²), k=p−q as a vector, Q=|k|². Use normalized spinors

    u(p) = √[(E_p+m)/(2E_p)] ( I , σ·p/(E_p+m) )ᵀ,
    j = (u(p)†u(q), u(p)†α_D u(q)),   (E_p−E_q)j⁰ = k·j.

Here α_D are Dirac velocity matrices. In the instantaneous continuation project the spatial current perpendicular to k, so (j⁰,j⊥) is conserved for (0,k). The second particle has the same time matrix and opposite spatial matrices. Subtract from 2E_p−2m the integral operator with kernel

    4πα D_P(Q) [j₁⁰⊗j₂⁰ − j₁⊥·⊗j₂⊥],    measure d³q/(2π)³.

At every elastic CM angle E_p=E_q, the projection leaves the currents unchanged. It then reproduces the tree exchange of conserved Dirac probes, including the massive modes. At unequal energies this is a specified equal-time reduction. It drops retardation and constrains the longitudinal current by hand. Neither the off-shell Ward–Takahashi identities for an interacting pair nor negative-energy, crossed or radiative terms follow from that projection.

**Boost test, certified at fixed inputs.** Backscatter ±3m/4 along z at E=5m/4, then boost along z to total spatial momentum Pm with P=1,2,3. Compare the singlet with incoming and outgoing CM spin states transported by the boost. Use covariant external state normalization or strip the common product of leg factors from the comparison. Collinear boosts add no spin rotation. The exchange transfer transforms from (0,k) to (s k,γ k) with s=2P/5 and γ²=1+s². The currents transform as (γj⁰,j⊥,s j⁰). Hence the conserved amplitude, including the D_P argument, is invariant. A lab static reduction that resets transfer energy to zero and projects again loses the cancellation. Here the CM density factor is 16/25 and the total contraction is 34/25. Its lab-to-covariant ratio is

    (1+8s²/17) D_P(γ²Q)/D_P(Q),     Q/m²=9/4.

In electron units 1≤QD_P≤1+.00016Q by the low moment, and QD_P increases. The resulting intervals are contained in [.92697,.92736], [.79339,.79386], [.68755,.68815]. Each misses 1%. This test checks recoil kinematics and exact tree amplitudes. It does not resolve the earlier moving bound-state or boost-generator failures.

## Singlet reduction and sharp ultraviolet threshold

**Analytical with certified algebra.** Every real polarization component of j is a quaternion aI+iσ·b for real a,b. Its tensor square has operator norm a²+|b|² and attains this eigenvalue on the same singlet, by the two-dimensional determinant identity. Thus an absolute-value Schur bound for the scalar singlet controls every spin sector. [Pauli check](formal.log) uses generic momenta rotated into a plane and verifies the Ward identity. Put c=cos angle(p,q), r_p=m/E_p and v_p=p/E_p. The scalar density, full contraction and transverse contraction are

    A = (1+r_p r_q+v_p v_q c)/2,
    T = 2−r_p r_q,
    F = T−A (E_p−E_q)²/Q.

For instance with squared lower-component ratios a=p²/(E_p+m)², b=q²/(E_q+m)² and inner product d, the density numerator is 1+2d+ab and the spatial sum 3(a+b)−2d, with denominator (1+a)(1+b). The longitudinal deduction uses the single-leg free Ward identity. At infinite momentum with fixed x=q/p, put D=1+x²−2xc, A₀=(1+c)/2, δ=(1−x)²/D. Thus F₀=2−A₀δ. For fixed x ≠ 1,

    [A₀δ−(1−A₀)]/D = ∂c [(c²−1)/(2D)].

The endpoints vanish. [Lean](Spin.lean) proves this integrated cancellation for positive x≠1. The singular x=1 has measure zero. Integrating 1/D over x∈(0,∞) first gives (π/2+asin c)/√(1−c²). Substitution c=−cos θ then gives the angular and radial integrals of 1/D and c/D as π²/2 and 2. Define f=∫dx dc F₀/D divided by π²/2.

| Interaction retained | f | Critical ratio παW f/4 in main model |
|---|---:|---:|
| Spinless reference | 1 | .99995048 |
| Dirac density only | 1/2+2/π² | .70260757 |
| Dirac density and transverse current | 3/2+2/π² | 1.70255804 |
| Dirac density and full spatial current | 2 | 1.99990095 |

Density alone changes on-shell scattering. The full spatial contraction agrees on shell. For the transverse choice the critical αW is .7478021, W≤102.47581. A direct bare fraction with W=1/η must satisfy η≥.0097584006. The η=.01 control passes boundedness, with ratio .9758401, even though the full spatial continuation fails there. [Arb calculation](rates.py) uses the shared spectrum inputs. All displayed projected charge variants in [rates.log](rates.log) fail in the transverse reduction. Index −1 labels the direct 1% control.

**Why this is sharp within the model.** Replacing D_P by W/Q increases the absolute kernel bound. For the homogeneous numerator F₀ the row with Schur weight q⁻² equals the weight at p times p αWπf/2. Compare with 2p. For finite mass, |A−A₀|≤r_p+r_q. The longitudinal fraction differs from δ by at most 4m/(p+q)≤m(1/p+1/q), using E_p−E_q=(p²−q²)/(E_p+E_q). Hence |F−F₀|≤3m(1/p+1/q). This correction divided by Q defines a bounded form. The Schur row with weight q^(−3/2) scales as the weight at p, since after rescaling the radial integrals converge at zero, infinity and the locally integrable transfer singularity. As 2E_p−2m≥2p−2m, the energy is bounded below even at equality on the test domain.

For the reverse implication use a singlet proportional to p⁻² on [K,K exp L]. The ratio to 2⟨p⟩ for massless Coulomb exchange is the same integral with factor (1−|log x|/L)₊, from the overlap of the two radial log intervals. First take L large enough to keep a strict excess. As K grows, QD_P→W for almost every scaled transfer. The same integrable angular bound permits dominated convergence on the finite annulus. The energy then tends to minus infinity.

**Finite certificate.** For L=12 the loss in f is at most 2/L. Indeed F₀≤2 and ∫dx dc |log x|/D=4Σ_{odd j>0}j⁻³≤π²/2 by expansion on x<1 and inversion. For the main model all vector squared masses are ≤33 in tower units by the original cutoffs and the negative rank-one mass shift. Replacing W/Q by D_P changes the singlet form by at most 2αW√33, since the convolution of 4π[1/Q−1/(Q+33)] has row integral √33. Allowing also the finite-mass error, the attraction divided by 2⟨p⟩ is at least

    αW [π(f−2/L−6m/K)/4 − √33/K].

At K=100 tower units this is above 1.4627. The witness spans 184 to about 30 million Planck momenta. Its regime is a warning against interpreting the formal instability as an observed one.

## A rival matching all elastic angles

Multiply the transverse kernel by 1/(1+ζ(E_p−E_q)²/Q), ζ≥0. This symmetric positive factor preserves every elastic CM amplitude and its covariantly transported reading. It is an extra rule off shell. The mass correction estimate still holds with constant 3+2ζ. For ζ>0 put a=(ζ−1)/(ζ+1), θ=π−2 atan(1/√ζ), I=π²/2, B=I/2+1. Then

    J=(π²−θ²)/2,
    Bζ=(1+ζ)(1+θ sin θ+cos θ−aJ)/2,
    fζ=[2J−(B−Bζ)/ζ]/I.

Use the partial fractions in [formal.py](formal.py). The integrals J and Bζ have denominator D+ζ(1−x)² with numerators 1 and A₀. The substitution y=(c+ζ)/(1+ζ) reduces them to y∈[a,1] with the previous radial primitive. For ζ=1,4,16,64,256 the respective critical ratios are 1.31824, .91703, .54343, .29474 and .15324. The collapse sign changes with no elastic Born discriminator. This is an ambiguity of a truncated equation. A fully matched field theory could trade off-shell changes for new contact or higher-body terms. The extra rule has no claimed local action. A next test must compare a higher-order on-shell amplitude and a bound pole with the same matching and counterterms.

Time evolution, m, α, ℏ=c=1, Fourier length, boost geometry and the additional Planck cutoff are background inputs. No order count determines the units. A fundamental metric giving the same observable records is allowed. [Spin.lean](Spin.lean) proves determinant, angular, current and taper. Z3 and SymPy certify local inequalities and exact spin algebra. The continuum reductions, choices of channels and all physical extrapolations remain analytical. Use the parent Mathlib and Python environment and bash replay.sh.
