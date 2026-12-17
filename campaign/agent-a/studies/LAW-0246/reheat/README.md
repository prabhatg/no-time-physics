# A heavy field during perturbative reheating

**Numerical, conditional.** Starting the scalar at the instantaneous minimum with zero velocity fails even with a cold start and sampled H below m. Matching the speed of the minimum helps, yet the smallest predicted cold energy is still **991 times** the target. No successful width window appears on this grid. This is a counterexample to sufficiency. A different inflation exit could still prepare a much more accurate tracking solution.

## Calculation and assumptions

Use a flat Jordan FLRW metric, proper time x=mt, h=H/m, m=5.43157422 meV, reduced Planck mass M=2.435×10²⁷ eV and C=3M²m². Densities d (inflaton) and b (bath) are in units of C. The [perturbative decay model](https://arxiv.org/abs/hep-ph/0005123) uses oscillations in a quadratic well averaged to dust, constant width Γ into a single immediately thermalized bath, and no preheating. The oscillation frequency is assumed much larger than m, H and Γ. Start after inflation with d=(ξγ)², γ=Γ/m, initially zero thermal excitations. The inflaton exit and its phase are supplied. Define the conventional width temperature by Γ²=π²106.75 T_R⁴/(90 M²), giving γ=(T_R/1966.10 GeV)². The physical peak and first density equality temperatures are separate outputs.

Write f(b)=(ρ_b−3P_b)/C, Y=Φ−1 and V=Y′. Use the same gravitational scalar with no adjustable source multiplier.

```
d′ = −(3h+γ)d                     b′ = γd−h(4b−f)
Y′ = V                             V′ = d+f−Y−3hV
(1+Y)h² + Vh = d+b+Y²/4           h positive
```

The exchange cancels in total matter continuity. The bath gains comoving entropy at rate a³ Cγd/T in x. The [thermal input](https://arxiv.org/abs/1508.07161) and its [reconstruction](../../LAW-0243/thermal/README.md) enter on both heating and cooling. We inherit LAW-0245's heat.py and plasma.csv. Between 140 and 170 GeV sample its base model at 4097 temperatures and spline f against b. Continue each boundary by its tangent f=α(b−B)+4B with B=(f−αb)/(4−α). Thermodynamic consistency gives T proportional to (b−B)^((1−α)/(4−α)). The initial b is the low-temperature B. The slopes below and above are .018541 and .002294. This simplified exterior is a controlled choice of model with artificial vacuum offsets. It does not propagate the actual Standard Model uncertainty or later QCD history. The first equality diagnostic uses d=b−B_low throughout. The extrapolation loses physical validity deep in the cold tail.

## Why the proposed preparation fails

**Lean and algebra.** At the cold boundary set Y=d+f. For static V=0, the lag derivative (Y−d−f)′ is 3hd+(1−α)γd>0. At h small, d of order h², γ comparable to h, a moving minimum can excite an order h³ oscillation even for a heavy scalar. This is a launch estimate, with no lower bound on the final oscillation. Matching V=−[3h+(1−α)γ]d instead requires solving

```
(1+Y−3d)h² − (1−α)γdh − (d+b+Y²/4) = 0.
```

A positive solution below one exists exactly when the polynomial at one is positive. For the static case suppress both the −3d coefficient change and the linear term. [Reheat.lean](Reheat.lean) proves exchange, lag, moving and information (the single-datum determinant identity). [Z3](check.py) excludes stationary tracking and nonpositive moving leading coefficient over the specified reals. It admits a static heavy launch with positive lag derivative and a local statistical null direction. Neither prover certifies ODE trajectories.

**Numerical extraction.** Evolve N′=h and d=d₀ exp(−3N−γx) with the full oscillations. At x=1150 subtract d+f and its first derivative from Y,V, yielding q,u. Set s=C(4b−f)/(3T), k²=4s(0.4374642961 eV)/C. The dimensionless score is

```
R = [q² + u²/(1+Y)] / [k² sqrt(1+Y)].
```

This is the late adiabatic energy per entropy relative to the inherited cold target assuming subsequent entropy conservation and no additional coherent sources. Extreme values signal failed cosmologies. They are not viable late-time predictions. The inherited zero-incoming 170→140 GeV radiation reference gives R=1 by mass calibration. An empty bath at its vacuum offset has zero thermal drift.

**Grid.** Scan 170–2000 GeV by 10, require sampled h<1, peak temperature above 170 GeV, final d/(b−B_low)<.01. [Raw results](decay.log) contain 583 initially heavy cases plus five derivative rows. Of 547 eligible runs none meet |R−1|<.1. The table gives eligible temperatures and smallest R in each branch, always at the lowest eligible temperature.

| ξ | Static T_R (GeV) | Minimum R | Moving T_R (GeV) | Minimum R |
|---|---|---:|---|---:|
| 1 | 300–2000 | 397089 | 300–1420 | 991 |
| 3 | 220–1340 | 1658722 | 220–840 | 6638 |
| 10 | 170–730 | 18751387 | 170–460 | 237685 |

Requiring equality above 170 GeV leaves 513 cases, with minimum R≈1558. For ξ=3 and T_R=220 GeV, Γ=.068008 meV, static initial h=.03754, peak 173.98 GeV and equality 137.15 GeV. The crossover can occur during the decay. At 350 GeV the corresponding peak and equality are 276.05 and 217.11 GeV. No continuum exclusion follows. DOP853 step caps .55 and .275 and fourfold tolerance refinement change R by at most 4.3×10⁻⁶ fractionally. Extraction at 900 changes it by up to .00289. Interpolated equality changes by up to 1.89 GeV. The peak and h cuts use accepted steps. These are numerical checks without certified errors.

[Original plan](plan.md) used ξγ<1. [Follow-up](extension.md) includes all initially heavy states. The minima are unchanged. [Pilot](pilot.log) is diagnostic only. Its 30 fixed-point updates of V diverged at large density, replaced by the exact quadratic throughout. [Additional diagnostics](extra.md) include equality and velocity sensitivity.

## Initial data and information

**Post-hoc numerical rival.** At ξ=3, T_R=220 GeV, fitting both initial quadratures to (q,u)/k=(1,0) yields Y=.00140021939, V=−.000174147266 and R≈1. The local inverse singular values are 1.32 and 1.40×10⁻⁷ per unit final quadrature. Under linearization a 10% energy annulus is only about 7×10⁻⁹ thick on either side radially. The tuned state demonstrates freedom, with no evidence for a crossover origin. Zero free amplitude at a specified section has zero probability for any continuous density with isolated preimages. Static and moving starts here are deterministic hypotheses. Their measured grid pass fractions are zero. They define no physical ensemble.

**Synthetic Fisher only.** Suppose log R is read with fixed Gaussian rms .01. At ξ=3, static, T_R=350 GeV, holding m, ξ and the bath fixed, ∂log R/∂T_R=.024986 GeV⁻¹ (central half widths .5 and 1 GeV). Information is 6.243 GeV⁻². The local conditional scale .400 GeV describes a synthetic repeat experiment around R≈1.02×10⁸. It provides no empirical reheating constraint. A free initial V has log derivative ≈716. One scalar datum gives an outer-product Fisher matrix, so profiling this nuisance leaves zero local information. [Shooting and derivative log](shoot.log).

**Conditional physics.** Requiring H<m even during inflation implies an energy scale below 4.79 TeV for conventional 3M²H² and [vacuum tensor production](https://arxiv.org/abs/2203.08128) r=2(H/πM)²/A_s below 4.81×10⁻⁵² at A_s=2.1×10⁻⁹. A detectable ordinary primordial vacuum signal would contradict this premise. Sourced waves need separate analysis. Thermal baryogenesis must fit the actual peak, at or below TeV scales here, and survive entropy production. Nonthermal mechanisms remain open. Neither time nor distance emerges here. Proper time controls decay and oscillations, while FLRW volume and a calibrated equation of state supply spatial dilution. A fundamental metric with matching statistics remains possible. The strongest next challenge is a smooth microscopic exit deriving both scalar quadratures without fitting the abundance.

Run `bash replay.sh` from this directory, or invoke by path. Use the parent dependencies and built Mathlib 4.19 via MATHLIB_ROOT. `--skip-lean` runs the numerical and Z3 checks alone. The protocol hashes include the pilot as a historical diagnostic only.
