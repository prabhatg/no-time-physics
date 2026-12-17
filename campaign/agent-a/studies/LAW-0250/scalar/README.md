# A scalar route out of the empty state

**Four out of twenty local passages transfer over 1% of the initial hilltop energy into real excitations in a reciprocal mode model with a one-loop vacuum term.** The same vacuum term lifts the intended final well. This supplies a counterexample to a general claim of negligible cold production, conditional on the shape of the mass function. It leaves reheating and the final vacuum unresolved.

[Design](plan.md) · [Modes](production.py) · [Scores](production.log) · [Bounds](check.py) · [Certificates](check.log) · [Lean](Barrier.lean) · [Axioms](Barrier.log)

## A bound independent of any quartic tuning

Use [instant preheating](https://arxiv.org/abs/hep-ph/9812289) with N independent minimally coupled real scalar fields initially in their local vacuum. Begin with mass g|φ−2M| and write L=2M, z=|φ−2M|/L. On the full rolling interval 0≤z≤1 the static [one-loop correction](https://arxiv.org/abs/hep-ph/0111209) plus arbitrary renormalizable counterterms has the form

    δV = N(gL)⁴ z⁴ ln(z²)/(64π²) + polynomial of degree ≤4.

The fifth forward difference over z=j/5 kills the polynomial, including the dependence on the subtraction scale. If |δV|≤A throughout, that difference has magnitude at most 32A. The difference of z⁴ ln(z²) alone is D=0.03332581750… . Thus N^(1/4) g ≤ (32×64π² A/D)^(1/4)/L < 8.60×10⁻¹⁵. This weak height test already forces the excitation scale down. Extra light fermions, non-polynomial counterterms, or dropping the full-interval premise could evade the bound.

For an isolated approximately linear mass crossing with speed v≤√(2A), the parabolic scattering occupation is exp(−πk²/k₀²) with k₀²=gv. Grant subsequent mass gain to gL. The inequality √(k²+mass²)≤k+gL gives energy density ≤N[k₀⁴/(4π⁴)+k₀³gL/(8π³)]. Even separately maximizing g and using 32 species gives <4.83×10⁻²¹ A in this prescription. No such bound is proved here on repeated resonant passages or on a nonadiabatic cosmological mode outside the local approximation.

## A finite-width interaction

Change the mass function to mχ²=m∞² tanh² h, h=(φ−2M)/F. Its slope scale is g=m∞/F=1. This introduces a new field scale and a whole function, so it deliberately exceeds the information budget of the polynomial rival. Far from the minimum the scalar mass saturates and the potential correction is exponentially flat after subtracting a constant. No change of clock or explicit time switch is needed.

I used the parent's Jordan equations and initial conditions, implementing the cold evolution independently in [production.py](production.py). The first unperturbed q=1 point occurs at mt_J=438.97159, with v=1.0966666×10⁶ GeV² and K=v²/2=.118783 A for A=(1500 GeV)⁴. Two step caps agree to the displayed precision. Use this speed as incoming data at h=−8 in a local inertial patch. The input plateau has mass m∞ to relative error below 3×10⁻⁷. The unperturbed crossing determines the local speed only. At h=−8 the static energy mismatch is below 6×10⁻⁶ K over the grid. The reduced calculation can reverse before q=1. Across these widths the tree potential changes by <10⁻²⁵ K, and the short duration (<200/m∞) gives H₀Δt<1.1×10⁻¹³. This matching neglects expansion and the motion of the metric scalar over the passage. It does not reset or evolve its outgoing state.

Set λ=m∞F/v. On a straight orbit h=x/λ with x=m∞t_local the oscillator equation is scattering from a [Pöschl–Teller barrier](https://arxiv.org/pdf/gr-qc/0605118#page=21) of height λ² in h. Writing p=k/m∞ and w=√(1+p²), the temporal occupation is the reflection/transmission ratio

    |β|² = cosh²(π√(λ²−1/4))/sinh²(πλw).
    ρ_out/K = B ∫ p² w |β|² dp,   B=Nλ²/π².

Arb encloses this integral on 8192 cells through p=8. Above that point the integrand divided by the numerator is ≤18 p³ exp(−2πλp), integrated analytically. For λ=1 even the lower bound with 16 species and K>.118 A exceeds 1% A. A constant mass gives zero production. All four fixed-speed numerical controls agree with the analytic answers within 10⁻⁴ relative. In those controls the external drive supplies all work.

## Reciprocal equations and consequences

Use s=tanh²h and ω²=p²+s. Each complex oscillator satisfies y″=−ω²y with initial data 1/√(2ω), −i√(ω/2), where primes mean d/dx. Subtract instantaneous vacuum energy, then restore a specified static vacuum potential at scale m∞. In units of K the energy is

    E=λ²h′² + U(s) + B ∫ p² (|y′|²+ω²|y|²−ω)/2 dp,
    U=B[s²(ln s−3/2)+3/2]/32.

The force 2λ²h″=−∂E/∂h at fixed h′,y,y′ is reciprocal. The Wronskian gives the nonnegative particle term |y′+iωy|²/2. The energy identity and Wronskian are checked algebraically in Lean. The field supplies the work. The log uses time m∞t_local for this part, with its incoming origin at h=−8. Residuals in fixed rows are supplied work. The interacting model keeps the mean field and free modes with a finite physical momentum band. It omits spatial inflaton fluctuations, rescattering, higher loops and derivative matching to any ultraviolet completion.

| λ | N | Vacuum term | Outgoing particles / A | Outcome |
|---|---:|---|---:|---|
| 1 | 16 | one loop | .0106842 | transmitted |
| 1 | 32 | one loop | .0201917 | transmitted |
| 2 | 16 | one loop | .0145581 | transmitted |
| 2 | 32 | one loop | .0188802 | transmitted |
| 4 | 16 | one loop | <10⁻⁶ | reflected |
| 8 | 32 | cancelled | .0757059 | transmitted |

The coarse momentum ceiling and mesh are 5 and .04, the first refinement uses 8 and .02 and the second uses 12 and .01. Selected refinements are the first, fourth and last rows. Their last two estimates differ by less than .01% relatively. The [pilot](pilot.log) failed its 10⁻⁶ energy tolerance on the final tuned row with residual 2.02×10⁻⁶. The coarse guard was widened to 3×10⁻⁶ and both refinements retained, reaching 1.65×10⁻⁷. Tiny reflected yields have no high relative precision. The full evolution is numerical.

For λ=4, N=16 the central barrier U(0)=1.216 exceeds incoming dimensionless energy, even allowing U at h=−8 (<10⁻⁶). The scalar reflects. At λ=1, N=16 it can cross but U(0)=.07599. The energy ten widths away is far lower than at the designed minimum, since the tree cost is below 10⁻²⁵ K and the plateau subtraction leaves <10⁻⁹ K there. The local second derivative of the one-loop term at h=0 vanishes, so the nominal tree mass √6 H₀ there misses this global instability. There is no reliable final-vacuum mass or force prediction from this model. The tuned controls remove the entire static correction by hand. Boson–fermion cancellation could suppress the potential, but a real completion must include the extra produced modes and supersymmetry breaking. No protection is demonstrated.

The model predicts a near-TeV pair scale in the local frame and a calculable outgoing spectrum. A pure squeezed state has no fine-grained entropy increase. No decay or detector coupling is given, so thermalization, a visible temperature, a collider reach and the relic density remain unpredicted. Metric time and physical momentum are supplied, and a fundamental metric is compatible with all records. This independent internal challenge shares the parent cosmology and analytical initial data. Run `bash replay.sh` or `bash replay.sh --skip-lean`. The eight Lean results check algebra. Four Z3 exclusions and two witnesses check the explicit budgets. Arb controls the stated bounds, leaving physical applicability open.
