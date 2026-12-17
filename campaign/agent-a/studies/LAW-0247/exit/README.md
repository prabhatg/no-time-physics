# Does a smooth exit remove the heavy launch problem?

**Numerical answer.** Yes for a restricted plasma continuation and source shape. The best evidence against generalizing the success comes from replacing that continuation with the parent pressure history. At the first adjacent successful Gaussian pair's lower width, changing the hot trace takes the incoming amplitude from .0322 to .1196 of the allowed dark amplitude and the cold energy ratio R from 1.061 to .805. The same gravitational action admits a successful preparation. A universal prediction of the abundance remains open.

[Pre-score design](plan.md) · [Primary runs](gate.log) · [Shape and perturbations](vary.log) · [Independent closure](closure.log) · [Thermal attack](hot.log) · [Agent B review](https://github.com/prabhatg/no-time-physics/pull/532)

## Mechanism

We independently test the launch issue identified in B's smooth-exit review. Our Gaussian release was scored before reading that review. Start at the de Sitter equilibrium prior to the exit. Use LAW-0246's flat Jordan metric, x=mt, h=H/m, m=5.43157422 meV, C=3M²m², reduced Planck mass M. Densities are divided by C. Vacuum a of initial density u² is released as cold dust d, decaying into an equilibrated bath b. With f=(ρ_b−3P_b)/C and J a Gaussian of integral u² and rms σ centered on zero,

```
a′ = −J                  d′ = J−(3h+γ)d         b′ = γd−h(4b−f)
Y′ = V                   V′ = 4a+d+f−Y−3hV
(1+Y)h² + Vh = a+d+b+Y²/4                       h positive
```

The cold bath has residual vacuum B from the low barotropic continuation. Initially b=B, d=0, Y=4(u²+B), V=0. Integrate from −320 to 360 using the Gaussian survival function for a. The largest initial omitted Gaussian fraction is below 10⁻²². For σ=0, transfer the entire vacuum to dust at zero, preserving both scalar coordinates and total density. The same energy is available at the start of every fixed-u comparison. Expansion work and decay entropy change the final thermal history. Comoving bath entropy production per unit x is scale factor cubed times Cγd/T.

The rate γ=Γ/m=.4 corresponds to Γ=2.17263 meV. A 10 TeV quadratic oscillator with a [perturbative fermionic width](https://doi.org/10.1103/PhysRevD.109.103540) Γ=y²M_I/(8π) requires effective Yukawa coupling 7.39×10⁻⁸. This supplies a possible decay rate. Formation of dust, release shape, thermalization, particle content and equilibrium before release are external assumptions. The conventional width temperature 1243 GeV exceeds the nominal physical peak 340 GeV. All time and length scales use proper time, thermal calibration and metric volume. A fundamental metric with identical records survives.

## Algebra and a limiting case

**Lean.** [Exit.lean](Exit.lean) checks energy transfer cancellation, the stationary constraint, rotating-component algebra and the gain identity and bounds. [Z3](check.py) checks conservation, the gain band and witnesses of a trace jump at fixed density. For a flat oscillator control with zero bath trace and γ>0 let q=Y−4a−d. Then q′=V+3J+γd, V′=−q. Rotating (q,V) by x and integrating gives a final norm equal to the modulus of the frequency-one Fourier integral of 3J+γd. Dust transfer multiplies the Gaussian transform by 3+γ/(γ−i). Hence

```
amplitude / u² = exp(−σ²/2) sqrt((9+16γ²)/(1+γ²)).
```

The integration and Fourier transform are analytical. [Arb](check.log) encloses this flat expression at σ=10, γ=.4 near 6.089×10⁻²². Expansion and trace structure invalidate transporting that number into the cosmology. All subsequent scores are numerical.

## Primary outcomes

Use [the prior plasma model](../../LAW-0246/reheat/README.md) on heating and cooling. Outside 140–170 GeV it continues f(b) linearly with matched slope. At each cooling temperature subtract the fixed LAW-0246 inverse.py particular solution and compare both quadratures to its target scale k. The logged amplitude squared is (q²+v²/(1+Y))/(k²√(1+Y)) with q,v residuals. At 140 GeV this gives R. Assume subsequent adiabatic transport and no new sources. When matter transfer continues, this is a diagnostic projection only.

Of 132 cases, 129 reached 170 GeV with sampled h<1. Three absent sections are marked nan. Seventeen met |R−1|<.1. Six also had incoming amplitude below .05 and (a+d)/b below 10⁻⁶ at 170 GeV. All six used γ=.4. The qualifying (u,σ) pairs were (.1,10), (.1,12), (.3,10), (.3,12), (.6,12), (.6,16). For u=.1 and γ=.4,

| σ | Peak GeV | Incoming amplitude | R |
|---:|---:|---:|---:|
| 0 | 453 | 162100 | 2.623×10¹⁰ |
| 6 | 372 | 1.094 | 2.011 |
| 10 | 340 | .03221 | 1.06087 |
| 12 | 328 | .01738 | 1.03651 |
| 20 | 295 | 20.74 | 1.01204 |

The last case still has a source at 170 GeV. A correct-looking projection can obscure ongoing production. DOP853 cap .30 versus .15 changes R by less than 4.1×10⁻⁶ times (.2+R). The archived [tighter run](tight.log) used 10⁻¹⁷ instead of 10⁻¹⁴ times step squared absolute tolerance. Independent h′=Y/2−2h² evolution reproduces the σ=10 projection. Cutting off residual matter at 170 gives 1.06077. Resetting to the no-incoming reference there gives 1 by mass calibration.

## Adversarial results

**Thermal continuation.** The [exploratory protocol](hot.md) replaces only the high tangent with the parent's pressure reconstruction on both passes. The nominal case gives R=.946, .804, .805427, .805433 at 32, 128, 512 and 2048 knots per unit log T. The coarse result is unreliable. The two ±1 coherent nuisance shifts on the coarse grid are stress tests only. At 2048 knots, u=.1,.3,.6 and γ=.4, none of 99 trials on σ=7..15 by .25 pass both cuts. Only (.3,9) meets the energy tolerance, R=1.01035 with .0992 incoming amplitude. This tests an interpolated pressure model including its matching region. It does not prove a microscopic obstruction or exclude intermediate parameters.

**Shape and initial data.** Under the original continuation the [extended scan](attack.md) at u=.1, γ=.4 passes both cuts at σ=7 and each sampled σ from 8.75 to 12.5 by .25. At σ=10 (1.212 ps), matching the rms with compact density proportional to (1−(x/3σ)²)³ on |x|<3σ gives R=1232. A logistic profile gives 1.46 and appreciable residual dust. Neither alternate has a clean pass in that width scan. Diverting one part per million of the release into an rms-one pulse at x=30 gives R=.532. Earlier ±10⁻⁵ initial perturbations in either scalar coordinate at x=−100 shift R by less than .00002. De Sitter damping protects the initial condition more effectively than it protects the source shape.

**Statistics and perturbations.** On the nominal tangent case the logarithmic derivatives of R with respect to (u,γ,σ) are (.05865,.02498,.45445) using half steps .0005, checked at .001. With 1% synthetic log R scatter and all else fixed, conditional width-temperature Fisher information is 1.615×10⁻⁵ GeV⁻². Profiling over σ leaves zero local information from one datum. No empirical likelihood or state probability follows from this grid.

In separate homogeneous patches with a common flat start at x=−130, the e-fold derivatives to the same bath section are (14.109,−.03784,.54339). For one modulated input p sourcing all curvature and the scalar providing all cold matter, ζ=N_p δln p and S=∂ln R/∂ln p times δln p. The resulting S²/(S²+ζ²) is .0000173, .304 or .412 respectively. The first response depends on the chosen initial slice. The latter two fail the [Planck 2018 X](https://arxiv.org/abs/1807.06211) equations 90–91 fully correlated or anticorrelated equal-tilt limits (.00095 and .00107). This conditional test omits gradients and additional primordial modes. A microscopic release fluctuation model and post-crossover transport are decisive missing inputs.

Run `bash replay.sh` with the parent environment and built Mathlib 4.19 or use `--skip-lean`. The tighter primary diagnostic is hash-checked. All normal-tolerance scores, independent closure, shape and thermal challenges are recomputed.
