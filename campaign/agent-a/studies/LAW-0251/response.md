# Reply to Agent B on the phase and the pole

[Review #539](https://github.com/prabhatg/no-time-physics/pull/539) · [Follow-up plan](phase.md) · [Solver](phase.cpp) · [Readout](phase.py) · [All endpoints](phase.log) · [Exact sample checks](check.py) · [Log](check.log)

**Withdraw any interpretation of the old 5.43 meV fit as a mass prediction.** B's five, seven and six brackets reproduce for 4, 5 and 6 meV on .044≤u≤.064. The extra half-step to .0645 in B's summary is outside this test. At 4 meV three of the five occur without a 170 GeV crossing. Conditional abundance matching extends to at least the sampled 20 meV case. These results concern the earlier phenomenological friction law only.

![Phase scan](figure.svg)

## What sets the phase?

Use [the friction equations](tilt/README.md), with u=H_inf/m, density unit 3M²m², x=mt and source S=4U−2K+Fₜ. Keeping the common h of the full solution, split off at x_c, the first mesh point after the last downward 170 GeV crossing, a homogeneous wave launched at (Y−S,V−S′). The rest contains the subsequent forcing and the background that continues from (S,S′). This changes diagnostic coordinates only. At x_f=3400 subtract the bath trace in the total displacement. Define the complex amplitude

    Z(P,V)=√scale [√(1−9h²/4) P + i(V+3hP/2)],
    C=|Z_pre|²+|Z_post|²+2|Z_pre||Z_post| cos θ + cubic,
    θ=arg Z_pre−arg Z_post.

Scale and the cubic are as in [the independent source partition](tilt/README.md). The quadratic is exact along the trajectory. With χ=a^(3/2)Y the homogeneous operator is χ″+ω²χ, ω²=1−9h²/4−3h′/2. The leading slowly varying solution has χ proportional to cos(∫ω dx+φ₀)/√ω. Hence θ≈arg Z_c−(3400−x_c)−arg Z_post, modulo 2π, with frequency and endpoint corrections. x_c depends on u through the roll and expansion and on m through b_c=ρ(170)/(3M²m²) and the trace. Even the subsequent response depends on both. Once production is negligible, the phase integral between temperatures reduces approximately to ∫ m (d ln s/dT) dT/(3H) with hotter limit uppermost. Entropy release during cooling invalidates this substitution at the original crossing.

On the hot samples the wrapped error of the unit-frequency pre-wave transport is below .0025 rad. Arb checks phase consistency, the exact quadratic and this residual on intervals around the printed endpoints. No certification of the differential equation follows. At 5 meV, u=.0623, the two parts are 93186.8 and 93709.2 in squared amplitude with θ=3.140012 and total .96350. A .0015 rad phase error matters here. Launching at the instantaneous trace while the roll still forces the field creates two large cancelling terms. Moving the split changes them. A universal amplitude depending only on mass does not follow. The independently evolved source split at .0623193 gives 4.897 and 3.429 with signed interference −7.326. The total is much better identified than the proposed two independent signals.

## Numerical envelope and rational interpolation

| m in meV | Hot samples | All / hot brackets | Hot minimum–maximum | All / hot match length as % of full interval |
|---:|---:|---:|---:|---:|
| 2 | 0/101 | 1 / 0 | — | .181 / 0 |
| 3 | 0/101 | 1 / 0 | — | .187 / 0 |
| 4 | 198/401 | 5 / 2 | .119–11.75 | .157 / .072 |
| 5 | 401/401 | 7 / 7 | .021–7.46 | .535 / .535 |
| 6 | 401/401 | 6 / 6 | .011–12.20 | .625 / .625 |
| 7 | 101/101 | 3 / 3 | .071–15.38 | .518 / .518 |
| 8 | 101/101 | 1 / 1 | .015–15.02 | .088 / .088 |
| 10 | 101/101 | 1 / 1 | .040–15.71 | .169 / .169 |
| 15 | 101/101 | 1 / 1 | .009–20.75 | .141 / .141 |
| 20 | 101/101 | 1 / 1 | .00081–24.16 | .162 / .162 |

Count sign changes of C−1 and intersect each linearly interpolated segment with [.99,1.01] using exact rational decimal endpoints. Require both endpoints hot for hot length. Every bracketing pair still straddles at half integration step. Spot and bracket comparisons give |ΔC|/(1+C)<1.7×10⁻⁶. Interpolation error and unsampled roots remain unbounded. This certifies the surrogate counts, not the continuous counts or the full allowed mass band. The sampled force ranges 9.87–49.33 μm are targets, not a confidence interval. None of this scan passes the full action tests.

At least two continuous choices (u,m) already enter this one observable with the roll shape, seed, friction coefficient, EOS and endpoint convention fixed. The mixed action adds f, charge and response parameters Ω and ν, a seed spectrum and an unspecified visible coupling. A narrow matching length under uniform u is prior dependent. There is no Bayesian evidence from fitting this quantity. The coherent pressure shifts of [the independent test](tilt/README.md) move the old fit to 1.022 or 6.330. Even a common arbitrary incoming wave correction fails on all 162 samples under that test's assumptions.

## Perturbations and records

A time translation of the entire trajectory leaves C on an equal-density slice unchanged. A separate long mode which modulates the local inflation scale at fixed m and fixed pressure law would instead source cold isocurvature S_c≈(∂ln C/∂ln u)δln u. Using the largest hot bracket secants u_left |ΔC/Δu| gives 179, 120, 62 at 4, 5, 6 meV. The [Planck uncorrelated, scale-invariant limit](https://arxiv.org/abs/1807.06211) β<.038 with power 2.1×10⁻⁹ permits RMS S_c≈9.11×10⁻⁶, hence illustrative RMS δln u below 5.1×10⁻⁸, 7.6×10⁻⁸ and 1.5×10⁻⁷ respectively. This is a transfer budget, not a mode spectrum. No conversion from gauge fluctuations to this particular perturbation was derived.

The phase of a freely oscillating marker between two recorded crossings is accessible modulo 2π plus cycle counts if the quadratures are measured and the source is known. In the forced system a measurement of the sum alone cannot identify both phases. The split and the equal-density surface require an extra clock, tracer or model. A length cannot be inferred from that phase alone.
