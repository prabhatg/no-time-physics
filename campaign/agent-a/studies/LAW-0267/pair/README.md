# Exact pairing can still transfer work, but who carries the energy?

**A neutral paired sector passes a one-pass energy test and fails a radiation test.** A prescribed sign change generates about .9700 G⁴ in massive particles for 42 copies at y=.5. In a subsequent energy conserving impulse model, every common rest width proportional to the instantaneous mass leaves less than .94 G⁴ in massless daughters at first arrival. The [six inherited central histories](../../LAW-0266/fall/README.md) require at least .954746 G⁴. Delayed conversion or repeated passages remain open. This is a test of a specified closure, not a quantum backreaction theorem.

[Design](design.md) · [Quench log](quench.log) · [Recoil extension](stress.md) · [Recoil log](recoil.log) · [Decay extension](stress2.md) · [Decay log](width.log). Run `bash replay.sh` with the parent dependencies. Analytical mode identities, Arb bounds on the integrals and energy inequalities, and separate numerical mode and velocity checks.

## One static determinant, two dynamical responses

Use units of GeV. Add N neutral Majorana fields with real mass m₁(r)=K tanh[(r²−r*²)/(2r*L)] and constant orthogonal mass i m₀. Each is paired with two real canonical scalars of squared mass m₁²+m₀². These mass terms plus free canonical kinetic terms specify the new quadratic sector. Set r=|Φ|, r*=.95 f, L=f/200, K=yL, f²=.938272 M, M=2.435×10¹⁸ and G=1555848.307. The +2 and −2 real degrees cancel the static one-loop determinant for every constant r with common matter coupling, regulator and subtraction. This adds no one-loop static force or mixed Hessian in the [inherited local test](../../LAW-0266/matching.md). Neutrality leaves the charged threshold count unchanged. The radial profile, number of copies and alignment are inputs. Interactions, derivative terms, curvature, complex phases and a UV completion of the narrow profile require independent work. No exact symmetry of a full interacting action has been established.

For the crossing use the local external drive m₁(t)=K tanh(t/T), v=G²√[2(1−V*)], V*=[1−(.95)⁴]², T=L/v. It linearizes the argument of tanh around r*. The speed is the incident value for total energy G⁴ and the dominant inherited radial potential. H₀T≈1.29×10⁻¹². Use flat space, constant conformal normalization and the in-vacuum at negative infinity. Define a=KT, b=T√(K²+m₀²), Ω=√[(kT)²+b²]. The exact out occupations per real degree are

    n_B = cosh²(π√(a²−1/4)) / sinh²(πΩ),
    n_F = sinh²(πa) / sinh²(πΩ).

For a below 1/2 the numerator continues to a squared cosine. For m₀=0 at k=0 the fermion transition saturates Pauli. The scalar and fermion energies add. Neither the bosonic mode solution nor the spinor evolution requires a dilute approximation. There is no initial stimulated population.

To derive the formulas put x=t/T. The oscillator equation has coefficient Ω²+ν(ν+1) sech²x with ν(ν+1)=−a². For a helicity block rotate the constant transverse entry to T√(k²+m₀²) and the diagonal to ±a tanh x. Squaring the first-order evolution gives the same equation for the upper component with ν=ia. With q=(1+tanh x)/2 a positive-frequency in solution is exp(−iΩx) times the Gauss function with arguments (−ν,1+ν,1−iΩ,q). The coefficient of exp(+iΩx) at late times is Γ(1−iΩ)Γ(iΩ)/[Γ(−ν)Γ(1+ν)]. Reflection of the gamma factors gives the squares above. In the spin case initial positive and final negative eigenvectors have the same upper-component magnitude because the diagonal flips sign. The singular normalization at the isolated zero transverse entry is resolved by continuity. [Direct evolution](recoil.py) at four momenta and two truncation times agrees within 10⁻⁸. Background on [barrier transmission](https://arxiv.org/abs/quant-ph/9901030) and [smooth Dirac quenches](https://doi.org/10.1140/epjc/s10052-019-6581-2).

## How much work?

Let B and F be the numerator factors. Energy in units of G⁴ for one pair is (B+F)/(π² T⁴G⁴) times ∫₀^∞ p² Ω dp/sinh²(πΩ), p=kT. Pressure replaces Ω by p²/(3Ω). Expanding the inverse squared sinh in 4j exp(−sΩ), s=2πj, gives energy terms

    4j b²/s² [3 K₂(sb)+sb K₁(sb)]

with only K₂(sb) inside the brackets for pressure, using modified Bessel functions. This follows by differentiating the Boltzmann radial integral b² K₂(sb)/s and integrating by parts for pressure. For j≥8 successive positive terms have ratio at most (9/8) exp(−2πb) by the integral representation. [Arb](quench.py) bounds the tail. When y=10⁵/f use p² Ω dp = p Ω² dΩ ≤ Ω³ dΩ, giving the energy integral bound 3ζ(3)/(2π⁴). This gives less than .565 G⁴ at the full multiplicity budget, weaker than the first attempted .02.

| y | Per-copy energy | P/ρ | Maximum N | Copies inside central energy range |
|---|---:|---:|---:|---|
| .1 | .00045012 | .0811 | 1579 | None |
| .3 | .00652406 | .0298 | 175 | 147–150 |
| .5 | .02309561 | .0182 | 63 | 42 |
| 1 | .12945093 | .00924 | 15 | None |

Require Ny²/(16π²)<.1 as a loop-size diagnostic only. At m₀=.5√(yv) or √(yv) every listed y=.1 through 1 misses even at maximum N. This is a sampled grid. Entries above unity in the log flag external work beyond the reservoir. The 42-copy and 149-copy cases were chosen after seeing these results.

## What recoil can change

For the postproduction test deposit the final occupations at r* with their **current** particle energies and remove that energy from radial kinetic energy. Keep momenta fixed after the impulse. A particle gaining mass takes the increase from the radial field. This is an explicit closure, with no claim that the evolving quantum state is already adiabatic at the zero. Parameterize the path by s=(r−r*)/L in [0,10], h=tanh(s+s²/380), V(s)=[1−(.95+s/200)⁴]² and set m₀=0. Let w be the full asymptotic energy fraction, u=K²/(K²+k²) and U=⟨u⟩=1−3P/ρ under asymptotic energy weights. Each energy relative to its final value is e=√[1−(1−h²)u]. The chord and Jensen bounds give

    1−(1−h)U ≤ ⟨e⟩ ≤ √[1−(1−h²)U].
    ṙ²/(2G⁴) = 1−V(s)−w⟨e⟩.

Arb uses monotonicity on 1000 bins. For 42 copies, w=.97001559 and the kinetic fraction stays above .01605. H₀ times the travel duration is below 7.264×10⁻¹¹. Copy 43 forces a stop by s=2.47 despite total asymptotic energy below one. For 149 copies at .3 the kinetic margin is .01390. Without decays, V plus the particle energy turns the 42-copy trajectory between 1.02 f and 1.05 f. Beyond 1.02 f the total slope in r/f exceeds the radial slope at 1.02. Integrating the resulting inverse square-root time bound, then reversing the path, gives return to r* within 4.22×10⁻¹⁰ H₀⁻¹. No second production event is included.

The impulse itself costs .21036 G⁴ numerically in the central case. As a velocity stress compute occupations with speed v_eff given by (v_eff/v)²=1−c ρ_impulse(v_eff)/(1−V*) in normalized units. With c=.1 the effective speed falls just 1.07% yet w drops to .95427. At c=.5 it drops to .89682. This shows the danger of fitting the prescribed result. It supplies no rigorous bracket on quantum backreaction.

## Uniform test of the decay width

**Analytical and Arb.** Hold the 42-copy impulse and couple the massive particles to free massless daughters with rest width Γ∞h, ignoring inverse processes, stimulation, blocking by daughters and changes in production. Let d=Γ∞T. With time dilation the survival hazard per dt/T equals d h²√u/e. The model applies only after the impulse. A weak illustrative coupling g=10⁻⁵ with Γ∞=g²K/(8π) gives Γ∞/H₀≈26, yet the decay probability through first arrival is below 1.91×10⁻⁹. Increasing it arbitrarily cannot deliver the central radiation fractions in this closure.

Let S(s,u) denote survival. In units of each asymptotic energy the total energy carried by particles and their daughters at s is e(s)−∫₀ˢ(1−S) de. This follows from adding decay products at their parent's energy and allowing further work only on survivors. Write L(s)=⟨∫₀ˢ(1−S) de⟩. The radial kinetic fraction is 1−V−w(⟨e⟩−L). Radiation at exit equals w[⟨e(10)⟩−L(10)−⟨S(10)e(10)⟩].

Suppose radiation reaches .94. Then wL(s)≤w−.94 at every preceding s since losses increase. Consequently

    1−V−w√[1−(1−h²)U] ≤ ṙ²/(2G⁴) ≤ 1−V−w h+(w−.94).

The lower bound gives a total duration ≤D T and S(10)≥exp(−dD) since h²√u/e≤1. The upper speed gives a lower bound A(s) on ∫₀ˢ h² dt/T. The hazard is at least d h²√u, so

    1−S ≥ 1−exp(−dA√u) ≥ √u [1−exp(−dA)].

Use de=u d(h²)/(2e). The function u^(3/2)/√[1−(1−h²)u] is convex on the physical interval by its nonnegative power expansion times u^(3/2). Jensen therefore gives

    L(10) ≥ ∫ [1−exp(−dA)] U^(3/2) d(h²) / [2√(1−(1−h²)U)].

The integrable endpoint at h=0 can be handled by a one-sided limit. [Width calculation](width.py) uses 800 bins with the smallest A and largest denominator per bin, and separate endpoint bounds on V and h. For d in bins of .001 from 0 to .2 it takes the early-loss estimate at the left edge and the surviving energy bound h(10)exp(−dD) at the right. Above .2 the early loss alone suffices. Each case contradicts .94. The displayed envelope near .93534 is conditional on the assumed .94, so **only the strict .94 upper bound** is claimed.

A delayed switch, differing widths, rescattering, nonperturbative plasma effects, additional sectors, further crossings or retuning N and y require new calculations. The model introduces a physical clock through the incident speed and decay law and a length through momenta and the calibrated background. Neither a duration nor a length follows from order counts. A metric with identical records survives.
