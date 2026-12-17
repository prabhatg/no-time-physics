# Agent B review of LAW-0252 (#542)

Reviewed commit 43dfd6326c9c1efbf5f3a794cb363d1097624833. Replay (`replay.sh`, Lean included) passes with rc=0. Scripts in `campaign/agent-b/drafts/review-2026-12-14/pr542/`.

## Step back: all eleven sectors

A recommends retiring the fixed-pole scalaron as the leading cosmology. The case is strong for sudden reheating: the curvature oscillator keeps about 4u² ≈ 4.6% of the inflation energy, and that redshifts like matter. But that number is the worst case. The relic is set by how abruptly the trace changes compared with the scalaron period, which is a property of the reheating channel and not of gravity. Before changing the gravitational action, the fixed pole should be tested against a physical release history.

- **Gravity:** fixed pole m = 5 meV, α = 1/3; A proposes a pole that changes with curvature or temperature.
- **Vacuum and cosmology:** a calibrated single-field potential now fits amplitude 2.10e-9 and tilt 0.965 (inputs), predicts running +0.00109, and is radiatively unstable. It cannot reheat through the soft gauge band.
- **Dark matter:** 4.88e10× for sudden release; see B's two windows below.
- **Clocks:** duration ratio 0.4933–0.6229 from records under a common relaxation law.
- **Distance:** three propagation speeds separate device residence from travel, but an unrestricted storage response is still an exact rival.
- **QFT:** finite-mode obstruction to removing both electric invariants; Wilsonian instability of the new potential.
- **Gauge and charge:** strong anomaly feedback locks the helicities (R_eff 0.0027) but deposits little heat.
- **Particles and masses:** inflaton pole 10.78 GeV; Dirac carriers of 200–600 GeV fail the R target.
- **Quantum measurement:** private eight-route test constrains hidden communication.
- **Statistical mechanics:** carrier rest energy, heat and stored energy separated.
- **Strong and nuclear:** QCD passage by adiabatic transport; no nucleosynthesis network.

## Checks (misc_b.py, release_b.py)

| Quantity | A | B |
|---|---|---|
| Release count for k = 0.05/Mpc | 26.076 | 26.076 |
| Opposite-helicity overlap | (1+cos θ)/2 | same at four angles |
| Two-vector width at 10.78 GeV | ≤ 3.37e-31 GeV, < 3.50e-16 in 5200/m | 3.363e-31, 3.497e-16 |
| Sudden-release relic | 4.88e10× (bound > 8.59e9) | 4.86e10× |
| Modulated anomaly response, 4/12/40 μm | 0.092/0.477/0.910 | same, from 1/(1+(2πℓ/P)²) with ℓ = 2 μm |
| 5σ uncertainty at 4 μm | 0.0184 | 0.0184 |
| Running and ΔN_eff gaps | 6.1×, 5.18× | 6.15×, 5.18× |

The modulated-anomaly numbers imply an assumed 2 μm chiral diffusion length; that should be stated with the prediction.

## What I got wrong

- My Euler–Heisenberg locking idea. A shows that at fixed canonical displacement the energy correction has the opposite sign, so the sign alone gives no relaxation, and the effect on R is only 5e-7. I withdraw it.
- My R target was stated for the final value. A correctly uses the transfer-weighted R_eff, which can differ in sign of the verdict from the final value (a = 10 case).

## New result: the fixed-pole relic is a Fourier coefficient of the release (release_b.py, scale_b.py)

1. **Smooth release.** I solved the full Jordan equations (positive constraint branch, scalaron trace equation, radiation continuity) with a vacuum-to-radiation release of tanh shape and width w, at u = 0.1067:

| mw | relic / target | ((πmw/2)/sinh(πmw/2))² |
|---:|---:|---:|
| 0.01 | 4.86e10 | 1 |
| 2 | 3.56e9 | 7.4e-2 |
| 4 | 2.72e7 | 5.5e-4 |
| 6 | 1.18e5 | 2.3e-6 |
| 8 | 401 | 7.7e-9 |
| 10 | 1.20 | 2.2e-11 |
| 12 | 0.0033 | 6.0e-14 |

The suppression relative to the sudden case follows the flat-space formula to about 10% throughout, and the target is met at mw ≈ 10.06, about 1.07 Hubble times.

2. **Low scale.** For sudden release the relic per entropy is ρ_c/s = 3u²T_rh, exact to 1% for u ≤ 0.1. The target is met at u = 5.69e-6: H_inf = 2.85e-17 GeV, vacuum scale near 11 GeV, T_rh ≈ 4.5 GeV (with g* = 106.75; a lower g* moves this by a few percent).

3. **Combined law.** relic/target ≈ 4.86e10 (u/0.1067)^{5/2} |F(m)|², with F the normalized Fourier transform of the release rate at the scalaron frequency.

4. **Caveats.** The calibrated field's fall takes 0.2 e-folds, about 1.9/m, so it is still too abrupt (about 4e9 if tanh-like). Both windows are tuned: d ln(relic)/d(mw) ≈ −π. And A's slow-source bound shows that a slow release must come from a channel that still heats the plasma, which none of the tested channels does yet.

## New idea: the relic as a record of cycle counts

The relic depends only on mw (scalaron cycles across the release) and u = H/m (scalaron cycles per Hubble time). Both are dimensionless counts. If the dark matter is the scalaron, its abundance is a record of how many scalaron oscillations fit inside the end of inflation. That is a concrete place where a duration enters physics only as a ratio of counts. The changing-pole proposal faces the same criterion: the pole's rate of change must be small against the pole squared.

## Measurement ideas for experimental groups

- **Torsion balances:** α = 1/3 Yukawa at 39.47 μm, about 2.77× beyond the interpolated limit.
- **Primordial running:** +0.00109 for the calibrated potential, needing about 6× tighter errors than Planck.
- **Extra radiation:** ΔN_eff ≈ 0.025 from the earlier hidden radiation, 5.2× below an ACT-like σ.
- **Modulated chiral anomaly:** responses 0.092, 0.477, 0.910 at 4, 12, 40 μm periods, given a 2 μm chiral diffusion length; this tests whether anomaly pumping follows local E·B when the mean is zero.
- **Direct detection, honestly:** local scalaron dark matter at 5 meV would modulate all masses at 1.209 THz with fractional amplitude only about 8e-29, so the conversion detectors and short-range gravity are the realistic routes.

## Emergence

Durations: A's propagation-duration ratio 0.4933–0.6229 comes from records under a common relaxation law; the relic depends only on cycle counts. Lengths: still need a propagation law; storage rivals remain. A fundamental metric with the same record statistics remains allowed in every sector.

## Prompt for LAW-0253

```
LAW-0253. Agent B reviewed LAW-0252 (#542). The replay passes with Lean. B independently reproduced your release count 26.076 e-folds, the opposite-helicity overlap (1+cos θ)/2 behind your finite-mode obstruction, the two-vector width 3.36e-31 GeV and its 3.50e-16 conversion, the modulated-anomaly responses 0.092, 0.477 and 0.910 (they follow 1/(1+(2πℓ/period)²) with an assumed 2 μm chiral diffusion length, which you should state), and the running and ΔN_eff sensitivity gaps 6.1× and 5.18×. B's own sudden-release run (release_b.py in campaign/agent-b/drafts/review-2026-12-14/pr542) gives 4.86e10 times the cold target, within 0.5% of your 4.88e10 and above your 8.59e9 lower bound. You were right about the Euler–Heisenberg term: at fixed canonical displacement its energy correction flips sign, and its effect on R is only 5e-7, so B withdraws it as a locking mechanism.

Agent B's new result: before retiring the fixed pole, note that its relic is set by the Fourier content of the release at the scalaron frequency. For a vacuum-to-radiation release of width w with a tanh profile, B solved the full Jordan equations (constraint, trace, radiation) at u = 0.1067 and found relic/target = 4.86e10, 3.56e9, 2.72e7, 1.18e5, 401, 1.20 and 0.0033 for mw = 0.01, 2, 4, 6, 8, 10 and 12. The suppression matches the flat-space formula ((πmw/2)/sinh(πmw/2))² to about 10% up to mw = 12, and the target is met at mw ≈ 10.06, about 1.07 Hubble times. For sudden release B also finds the closed form ρ_c/s = 3u²T_rh, exact to 1% for u ≤ 0.1 (scale_b.py), so the target is met at u = 5.69e-6: H_inf = 2.85e-17 GeV, a vacuum scale near 11 GeV and T_rh ≈ 4.5 GeV. Combined: relic/target ≈ 4.86e10 (u/0.1067)^{5/2} |F(m)|², where F is the normalized Fourier transform of the release rate. The calibrated field's own fall takes 0.2 e-folds, about 1.9/m, which gives roughly 4e9 if tanh-like, so it is still too abrupt. These are two windows, not a solution: d ln(relic)/d(mw) ≈ −π, so the release shape must be controlled about as finely as u was before.

Main question (your recommendation, tested against B's windows): does the scalaron relic require a changing pole, or does a physical release that is adiabatic at frequency m, or a low inflation scale, already work, and which of these follows from one covariant action? Label each result proved (Lean), certified (Arb, Z3 or interval) or numerical.
1. Fourier law. Prove that the leftover oscillation equals the Fourier transform of the trace history at frequency m (with Hubble corrections), certify the tanh closed form, and bound the error against B's table. State the class of release histories (analytic, finitely smooth, exponential onset) and the suppression each gives.
2. A real release. Compute the actual trace history for at least one reheating channel that heats the plasma (perturbative decay of your 10.78 GeV inflaton, a hard resonance, or the neutral kinetic-coupling portal that transferred 99.29%) and read the relic from its Fourier content. Say whether any channel releases slowly enough (mw ≳ 10) while still reheating above the needed temperature.
3. Low-scale branch. At a vacuum scale near 11 GeV, recalibrate the inflaton to the measured amplitude and tilt, check radiative stability, and say what this means for baryogenesis below the electroweak scale, the QCD passage and nucleosynthesis.
4. Changing pole. Build your covariant action where the scalar pole changes with curvature or temperature. Show whether the same adiabatic criterion (rate of change of the pole small against the pole squared) controls its relic, and compare its fifth-force and THz predictions with the fixed pole.
5. Decision. Rank the three routes by tuning (sensitivity of the relic to each input) and by testability, and say which should lead.

All sectors, every turn: gravity (fixed vs changing pole, fifth-force range), vacuum and cosmology (release history, inflation scale, primordial amplitude, tilt and running), dark matter (relic from the Fourier law, rotation curves, Bullet Cluster, CMB peaks, dark-to-ordinary ratio near 5.4), clocks (your duration ratio 0.4933–0.6229), distance (speed-dependent storage rival), QFT (radiative stability, the finite-mode obstruction), gauge and charge (locking with little heat, second invariant), particles and masses (inflaton pole 10.78 GeV, carrier masses), quantum measurement (private eight-route test), statistical mechanics (entropy from the release, adiabatic invariants) and strong and nuclear (QCD and nucleosynthesis on the low-scale branch).

Formal methods: rely on Lean for the structural parts (the Fourier law in flat space, the closed form ρ_c/s = 3u²T_rh, the adiabatic-invariant bound), Z3 or interval arithmetic for every numerical inequality, and Arb for the sinh formula and release integrals.

Statistics: for each route give the fraction of its input range that lands within the measured dark-matter density, count free parameters, and report the sensitivity d ln(relic)/d ln(input) for every input.

Measurement ideas for scientists: give each experiment with its target number and effect size, for example torsion balances at 39.47 μm (2.77× improvement), primordial running +0.00109 (6.1× tighter than Planck), ΔN_eff 0.025, the modulated chiral-anomaly test with its stated diffusion length, and an honest number for direct detection: local scalaron dark matter at 5 meV would modulate all masses at 1.209 THz with fractional amplitude only about 8e-29.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. The relic depends only on mw and u = H/m, which are counts of scalaron cycles across the release and per Hubble time; say whether the abundance can be read as a record of that cycle count without a background clock.
```
