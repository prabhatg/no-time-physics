# What survives from the two-field fit?

**The first-arrival phase is π/2−.00667688 rad for the middle seed.** This is conditional on the selected launch, matching, and trajectory. The phase-blind burst gives a small squeezed response, about .0145. If the phase survives through the hot era, the subsequent cosine evolution gives .00151 of the target cold dark matter. The [hot torque](../../LAW-0265/joint.md) puts that assumption under pressure.

[Design](design.md) · [Mode and response code](response.py) · [Numerical results](response.log) · [Cosine calculation](yieldcheck.py) · [Yield results](yield.log). All results here are numerical. Run `bash replay.sh` with the neighboring [heat](../heat/README.md) files present.

## Squeezed response and running

Use the [parent portal](../../LAW-0265/dynamics.md) and the independent [uniform-density transfer](../heat/README.md), Γ=Γ₀, ξ=.01 and B=.978568 for the initial X/a=.1 case. Compute the mean burst fraction for each background once. Keep the burst law fixed for perturbations. The initial energy perturbation and angular kinetic work are neglected as in the leading fluid calculation. The small finite-work bound alone gives no guarantee about its second derivatives. There is no demonstrated physical channel for this large calibrated burst.

Let u=(X/a,Y/a,X′/a,Y′/a) on a flat slice, with primes in H₀ time. At expansion n=10 after the short pivot compute N(u), the remaining local expansion to the final fixed density. It includes field evolution to the first circle and the burst B(θ)=1−exp[−(d₀+d₁ cos θ)²]. The initial coordinate origin and short comoving k are shared across patches. Use the parent canonical mode matrix L(k,n) normalized per log interval. The final two-column curvature response is z(k)=∇N L(k,10), P=z z†. Estimate n_s−1 by the centered difference of ln P and running by its centered second difference at steps .1,.05,.025 in ln k. These are local derivatives, not fits across an observed band.

For k_L/k_S=exp(−10), form the initial long displacement per unit final long curvature on the short launch slice n₀=−ln K,

    v_L(n₀)=Re[L(k_L,n₀) z(k_L)†]/P(k_L).

Propagate the displaced states u(n₀)±δ v_L with identical short-mode vacuum normalization at K=130 or 350. Recompute the short-mode matrix and endpoint Jacobian for each perturbed path. In the ζ=δN convention a local term (3/5) f_NL ζ_g² modulates short power by (12/5) f_NL ζ_L. Hence use

    f_NL^resp=(5/12)[ln P_S(+)−ln P_S(−)]/(2δ).

The long wavelength is already outside the horizon at the short launch, k_L/(a_FLRW H)≤.0159. This calculation includes the modulation of short mode evolution by the homogeneous long background. It excludes initial long-short interactions, full gravitational corrections to the mode action, long gradients beyond the launch, and observer projection effects. It is a model estimate of the local squeezed limit, without a full quantum three-point calculation.

As a diagnostic replace the evolved modes by Gaussian data on the n=10 slice. Compute (5/6) v_L(10)ᵀ Hess(N) v_S(10) by mixed centered differences. This omits all earlier mode modulation. **Do not add** it to the first estimate. Endpoint Jacobian steps are .002 and .001, response steps four times larger.

| Case | 10⁹P | n_s | dn_s/d ln k | f_NL response | Late Gaussian only | 5(1−n_s)/12 |
|---|---:|---:|---:|---:|---:|---:|
| Blind, d₁=0 | 2.1020 | .96520 | −.000276 | .01450 | .02564 | .01450 |
| Modulated, d₁=20 | 2.2379 | .96502 | −.000784 | .04029 | .05065 | .01458 |
| No chiral source, blind | 2.1001 | .96500 | +.000467 | .01458 | .02564 | .01458 |

The last column is an adiabatic reference. Agreement for the blind case does not prove a single degree of freedom. The modulated rival fails the amplitude test. Increasing the mode start scale from 130 to 350 at fixed log step .05 changes the response by less than .000002. Halving .05 changes the numerical running by less than .000003 in both main cases. The no-chiral row uses only 130 and .05. Sign sensitivity to the near-origin potential is material.

## Angular isocurvature

The blind case gives σθ=2.1564×10⁻⁶ rad per log k, correlated with curvature at +.00583. For an illustrative survival test, take a pre-existing homogeneous angle, zero kick, no trace torque during misalignment, entropy-conserving radiation, no defects or fragmentation and an otherwise adiabatic cold component. This is an extra hypothesis. The positive high-temperature trace in the portal action destabilizes the near-π/2 direction. Even the first departure by one radian can be faster than .009 e-fold in the parent stress. Rapid departure and loss of all phase information are distinct possibilities.

Use the [LAW-0261 cosine convention](../../LAW-0261/angle/README.md), mass m(T)=m₀(.15 GeV/T)ⁿ above crossover. [cold.py](cold.py) reproduces the constant g=75 case. For variable radiation and entropy degrees of freedom use the [SM rational fit](../../LAW-0264/trace/README.md) from [the inherited coefficients](gstar.csv) in the approximately GeV era. With x=m(T)/[(n+2)H₇₅], v=θ̇/m, q=1+(d ln g_s/d ln T)/3 and C=q√(75/gρ), evolve

    dθ/dx=Cv,    dv/dx=−C sin θ−(3q+n)v/[(n+2)x].

Evolve the tangent equation in parallel. Average the cosine action J=8[E(p)−(1−p)K(p)]/π, p=sin²(θ/2)+v²/4, over the last fifth of the interval with the time-dependent conversion factor m₀mf²/(.44 eV s). E and K use the elliptic parameter p. Assume subsequent conservation of comoving action and entropy. At n=4, increasing x_end from 400 to 800 changes the fraction by less than .0001 relative. The constant-g result is .001546 against .001328 for its harmonic limit.

| n | Fraction F | dF/dθ | Axion entropy rms | Total cold entropy rms | β_iso |
|---|---:|---:|---:|---:|---:|
| 3.5 | .001057 | .001587 | 3.24×10⁻⁶ | 3.42×10⁻⁹ | 5.57×10⁻⁹ |
| 4 | .001508 | .002259 | 3.23×10⁻⁶ | 4.87×10⁻⁹ | 1.13×10⁻⁸ |
| 4.5 | .002052 | .003067 | 3.22×10⁻⁶ | 6.61×10⁻⁹ | 2.08×10⁻⁸ |

Axion rms is |d ln F/dθ|σθ. The total is F times smaller, assuming the rest is adiabatic and without compensating perturbations. β_iso is total entropy power divided by its sum with curvature power. None of these rows is an observational likelihood.

An alternative [sudden 15 TeV preparation](../../LAW-0264/trace/README.md) using that benchmark's trace and degrees of freedom, positive tilt and conserved libration action would give F=.000889 and β_iso≈2.45×10⁻¹³ from the inherited angle. This stress uses a different thermal history. Rotation, separatrix passage or scattering could invalidate action conservation. A full reset independent of θ_initial instead sets this primordial transfer derivative to zero while leaving any regenerated abundance and fluctuations undetermined. All cases need a supplied mode wavelength, expansion law and calibrated temperatures. The perturbations supply no independent clock or ruler.
