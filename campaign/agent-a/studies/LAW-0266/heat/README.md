# How much does the angular mode change the final expansion?

**A rapid angular excursion can do very little work and still change the observed curvature perturbation if it modulates the conversion itself.** In a local decay model the mean expansion needs a prompt fraction between .956 and .985 at central matching. At exactly the same background fraction a field-dependent conversion can move the predicted scalar power out of range.

[Design](design.md) · [Transfer](test.py) · [Numerical outcomes](test.log) · [Bounds](bound.py) · [Arb and Z3](bound.log) · [Parent dynamics](../../LAW-0265/dynamics.md). Run `bash replay.sh`. This is an independent challenge to extrapolating a first-arrival spectrum to a late surface. The background and transfer are numerical. Energy and rate inequalities are analytical with selected Arb and Z3 reductions.

## From one surface to another

Use GeV, G=1555848.307, f²=.938272 M and M=2.435×10¹⁸. Take the [parent](../../LAW-0265/bridge.py) middle seed X/a=.1, natural QCD force and linear continuation. [cone.py](cone.py) is copied from the parent, [bridge.py](bridge.py) extends the parent evaluation to return the energy and the two-mode covariance at three wave numbers. At first arrival include radial and angular kinetic energy plus the remaining cold potential. The arrival density is within 10⁻⁸ of G⁴ in relative units. The rms log-density gradient response is below 10⁻⁸ per log k for this calculation, numerically near 8×10⁻¹³ with some step noise. This is a numerical smallness test. No physical precision is attached to the last digits.

Take the first arrival at physical radius f as a local burst. Retain the angular velocity. Convert B of the remaining energy to visible fluid and 1−B to radial dust at the same local scale factor. Freeze the radial expectation at f and average the residual oscillations as pressureless. This approximation is most plausible for a small residual fraction. It assumes rapid dephasing, excludes new coherent returns and neglects cold susceptibility in the hot interval. The burst and damping law are additional inputs. No physical model for such efficient first-pass transfer has been established.

Let n be expansion after the burst, U dust energy density, R visible density, K=f² θ̇²/2 and H²=(U+R+K)/(3M²). Dots use proper time and primes use n. Let ξ=1−3w be constant, ε=f/(√6 M), T=ε ξ sin θ, Q=Γ U/H, Γ=(1 or 3)Γ₀ and [Γ₀](../../LAW-0264/thermal/README.md)=9059.32³/(32π f²)≈.00564 H₀. This is a scale proxy for a visible decay, not a predicted branching ratio. Use

    U′=−3U−Q,     R′=−(4−ξ)R+Q+R T′,     K′=−6K−R T′.
    θ̈+3H θ̇=−ε ξ R cos θ / f².

The reservoir is in the Einstein sector. A dust component with matter trace charge would change the equations. Sum the three equations to obtain total work with no missing exchange term. Stop every patch at a common independently chosen density ρ_f=10⁻⁸ G⁴, equivalent to roughly 6 TeV for a relativistic gas of order 100 species. All tested final dust fractions in the kinetic-free fluid run are below .0001. This is an early uniform-density surface. Later reheating products, changes in the equation of state, angular relics and their isocurvature are uncomputed.

## A history-independent bound on angular work

Write R=exp(T)R̄. Then R̄′=−(4−ξ)R̄+exp(−T)Q and exp(6n)R̄ increases. Integrating the K equation by parts against exp(T) bounds

    0 ≤ K(n) ≤ exp(−6n) K(0) + [exp(2εξ)−1] R(n).

This holds for every angle history satisfying the work equations. The kinetic energy cannot exceed a fraction 1.521×10⁻¹¹ of total energy for ξ≤.03 and initial fraction below 10⁻¹⁸. The initial velocity in the inherited example is much smaller. This protects the background even when the angle itself changes rapidly.

For y=ln(G⁴/ρ), m=U/ρ and k=K/ρ, use

    D=dy/dn=4−ξ−(1−ξ)m+(2+ξ)k ≥ 3,
    dm/dy=m(1−L/D),    L=3+(Γ/H₀)exp(y/2),    dn/dy=1/D.

Compare the same initial densities with and without the k term, at fixed total. The solution m with the positive correction is at least the one m₀ without it, by scalar ODE comparison. For positive initial m, d ln(m/m₀)/dy ≤ e L/9 where e bounds (2+ξ)k, since the term −(1−ξ)(m−m₀) opposes it. Thus m−m₀≤ln(m/m₀)≤q=e∫L dy/9. For initial m=0 both remain zero. Through the final slice, |∆n|≤(q+e)∆y/9 < **2.83×10⁻⁹** by [Arb](bound.log), allowing |ln(ρ_i/G⁴)|≤.001. K discarded in the numerical fluid closure is initially assigned to radiation. Its initial fraction below 10⁻¹⁸ has negligible effect. In the k=0 equations a change in the initial y shifts log m by at most .26 times that change locally. Subsequent log differences contract because D decreases with m. Including the change of integration interval gives |∂n/∂lnρ_i|<.87. The numerical density perturbation is negligible on the tested scale.

The angular bound controls finite patch expansion errors. It does not bound derivatives of a rapidly oscillating residual by itself. Report linear response for the k=0 closure. The bound on a finite difference of two complete patch expansions is twice the single-patch bound. No small bound applies to a burst fraction or width that changes as a function of the angle.

## The cost of the mean match

Subtract ln(10⁸)/4 from the expansion after the burst to compare with prompt radiation. This reference uses the same total density and fixed downstream mapping to the parent pivot. It omits additional entropy and species corrections. Require the parent 32.93444 plus this excess to match 33.0203971±.1. At Γ=Γ₀, ξ=.01 and B=0 the excess is .88965, missing the reference by .80369. At B=.9 the miss is .18849. B=1 passes. The six independently calibrated fractions below match the center, and each uses up the expansion test.

| Γ/Γ₀ | ξ | B at center | ∂n/∂B | ∂n/∂θ per unit d₁ |
|---:|---:|---:|---:|---:|
| 1 | 0 | .97540 | −3.115 | .295 |
| 1 | .01 | .97857 | −3.144 | .264 |
| 1 | .03 | .98508 | −3.201 | .196 |
| 3 | 0 | .95561 | −1.728 | .271 |
| 3 | .01 | .96146 | −1.750 | .243 |
| 3 | .03 | .97334 | −1.793 | .182 |

Use a rival with a brief dissipative pulse whose positive integrated width is (d₀+d₁ cos θ)². For an effectively instantaneous pulse conserving local energy this gives B=1−exp[−(d₀+d₁ cos θ)²]. Fix d₀ so the parent angle θ₀=1.56411945 gives the same positive square root of the optical depth for every d₁. The coefficient d₁ is an additional phase-sensitive interaction. It can violate shift protection and is not supplied by the universal conformal factor. A microscopic realization needs a finite pulse, a counterterm and a scattering calculation. The stress assumes no angular impulse during the burst. A separate carrier stream controlled by the angle would be another paid input.

With t=∂n/∂θ and parent cross correlation c, the resulting linear power is

    P_f=P_N+2tc √(P_N P_θ)+t² P_θ.

At Γ=Γ₀, ξ=.01, d₁=0 the numerical power in 10⁻⁹ units is 2.10196 with tilt .96520. At d₁=20 the same mean history gives t=5.283 and power 2.23785 with tilt .96502. All ±2 trials pass, all ±20 and ±100 trials fail the 1% amplitude test. [Z3](bound.log) checks rounded conservative coefficient boxes from both initial mode cutoffs. |t|≤1 passes the amplitude gate and |t|≥2.3 fails. This conclusion is for the inherited covariance and linear conversion only. No data prefer a value of d₁ here.

The code checks K=130 against 350 for the mode starts, two finite-difference steps on arrival, a factor of ten in solver tolerance and the burst variation against a centered derivative. A decay requires a specified proper-time scale, N is measured relative expansion and the final density sets a supplied physical scale. A metric model with identical burst statistics produces the same records.
