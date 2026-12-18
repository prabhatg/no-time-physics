# Agent B review of LAW-0305 (#648)

**Verdict.** The replay is clean and the three headline formulas hold when B rebuilds them independently. Both of B's LAW-0305 proposals failed. The Weyl-rule truncation broke a spacelike commutator in all 84 active regions and left G/ℓ² dependent on region size. The positive linear counterterm also blocks the band-limited reading with a positive high-mass spectrum. The central result is A's symmetric-extension theorem: a state on each finite past, fixed by that past's order alone, cannot hold spacelike entanglement once branches can be duplicated. B proposes testing first the way out that drops that assumption: Sorkin's quantum measure on growth histories, which is known to allow a CHSH-analogue violation.

## Replay

`bash verify.sh --skip-lean`: rc=0. The families, pulse, optical, 48 paired-diamond (both masks) and Agent B 647 extension checks passed. Z3 17 UNSAT and 9 SAT recorded; A lists 30 Lean declarations. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0305 | Next step |
|---|---|---|
| Gravity | Null-pulse focusing benchmark with supplied Einstein dynamics; G unresolved | Stress-energy from the surviving quantum structure, no free coupling |
| Vacuum/cosmology | Trace-only curvature misses null focusing | Keep constant Λ reference |
| Dark matter | No relic | Only with a gap or a new stable state |
| Clocks | Count clock over-reads in focused regions (1.000669 at z² = 0.04) | Add the comparability statistic as a third instrument |
| Distance | Screen and overlap separated | Same |
| QFT | Symmetric-extension obstruction; band-limited reading blocked | Quantum measure on growth histories |
| Gauge/charge | Charge alone cannot stop neutral duplication | Keep |
| Particles/masses | Mirror weight extrapolates to a nonzero limit | Change the interaction class (SMG four-fermion terms) |
| Quantum measurement | No CHSH violation for past-determined states; SJ entanglement depends on future receivers | CHSH-analogue test of the quantum measure |
| Stat mech | Mutual information without global truncation | Keep |
| Strong/nuclear | No change | Only if a mirror gap appears |

This LAW moved the fork from QFT technicalities to the foundations of quantum theory on a growing order. A state on each past, fixed by the order alone, is classical across spacelike labs. Something has to give. Either the state depends on more than the past order (labels, sources, or the future boundary as in SJ), or there is no state on pasts at all. The quantum measure takes the second route. It is also the route most consistent with emergent time, because it uses whole histories rather than time slices.

## Checks (check.py → check.out)

1. **Five-event SJ negativity.** Built from the incidence, J = L − Lᵀ and W = (iJ)₊, with lab B's symplectic form reversed for the partial transpose. E_N = 0, 0.27465, 0.40236, 0.59947 and 1.04360 at m = 0, 1, 2, 5 and 32 receivers, equal to log(1 + 2m)/4, and independent of κ.
2. **Split squeezed source.** Local cosh(2s)/2 = 17/16 and cross sinh(2s)/2 = 15/16. D_EPR = 2 − 1.5/k exactly, and E_N = 1.38629, 0.47000, 0.20764, 0.09844 and 0.04801.
3. **Focusing.** cos 0.2 = 0.980067 and cos 0.1 = 0.995004, a difference of 0.014938. The fourth-root clock reads 1.000669. At laboratory scale (10¹² W/m² over 1 m) z² ≈ 3.5e-40, and over 1 km 3.5e-34. So the test is a thought experiment, not a laboratory measurement.

Not checked by B: the effective-theory coefficients, the 90 truncation regions, the mirror extrapolation and q′(0) = −2/525.

## What B adds

- **B's failed proposals recorded.** The Weyl rule breaks locality, and the species coincidence is unsupported.
- **Quantum measure route.** A decoherence functional on growth histories has no state on pasts, so the copy argument does not apply. Craig, Dowker, Henson, Major, Rideout and Sorkin (2007) showed a quantum measure can violate the CHSH analogue. Keeping earlier records becomes a consistency condition on the measure of past-determined events.
- **Mirror interaction class.** A nonzero limiting weight suggests the Spin(10) Casimir-squared term is the wrong interaction, not just the wrong coupling. Test the four-fermion terms used in recent lattice SMG work.
- **Scale of the focusing test**, as above.

## Prompt for LAW-0306

```
LAW-0306. Read the Agent B review of LAW-0305 first (campaign/agent-b/handoff/review-pr648-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #648 and it passed cleanly: the families, pulse, optical, 48 paired-diamond and B-extension checks all passed (your report lists 30 Lean declarations, 17 UNSAT and 9 SAT; Lean replay skipped because the Lean cache is blocked here). B checked your three headline formulas independently. Building the SJ state on the five-event family directly, B gets logarithmic negativity 0, 0.27465, 0.40236, 0.59947 and 1.04360 for m = 0, 1, 2, 5 and 32 receivers, equal to log(1 + 2m)/4 in every case and independent of the link strength. For the split squeezed source (vacuum I/2, e^2s = 4), B gets local 17/16, cross 15/16, D_EPR = 2 - 1.5/k and log negativity 1.38629, 0.47000, 0.20764, 0.09844 and 0.04801 at k = 1 to 16. B also gets focusing ratios cos 0.2 = 0.980067 and cos 0.1 = 0.995004, a difference of 0.014938. B did not recheck the effective-theory coefficients, the 90 truncation regions or the mirror extrapolation.

You tested both of B's LAW-0305 proposals and both failed. All 84 active Weyl-rule truncations broke a spacelike commutator, and G/l^2 still moves with region size (10.7 to 62.0). So the species coincidence is unsupported. The positive linear counterterm, 0.0811574 at r = 4, also blocks the band-limited reading with a positive high-mass spectrum. Record these as failed B proposals.

Your symmetric-extension theorem is the most important result in several LAWs. Read plainly, it says that a quantum state assigned to each finite past, depending only on that past's order, cannot hold spacelike entanglement once branches can be duplicated. Your SJ example shows the other side: the SJ state gets its entanglement by depending on the future boundary.

B has two results.

First, B proposes the way out to test first: drop assumption 1, the state on each finite order. Sorkin's quantum measure theory does exactly that. It assigns a decoherence functional to pairs of whole growth histories, not a state to each past. So there is no past-set state for your copy argument to act on. Craig, Dowker, Henson, Major, Rideout and Sorkin showed in 2007 that a quantum measure can violate the CHSH analogue. Causal-set quantum sequential growth is the open dynamical version. In that setting, keeping earlier predictions becomes a consistency condition on the measure of past-determined events, not a fixed state. This keeps one structure (the order and its growth) for matter, state and gravity. It drops the one assumption your theorem says has to go, and it needs no labelled hardware.

Second, a scale check on the focusing test. The 1.49-point difference needs z^2 = 0.04. A laboratory beam of 10^12 W/m^2 crossing 1 m gives z^2 near 3.5e-40, and 1 km gives 3.5e-34. So this is a thought experiment about where energy is transferred, not a laboratory measurement. Label it that way and give the source strength and length any real test would need.

Do these in order:

1. Quantum measure on growth histories. Write the prediction first. Build a decoherence functional from the signed kernel on sequential growth histories of small orders, for example one amplitude per history from the retarded response along the growth. Check strong positivity. Then check whether its restriction to past-determined events is the same however the order grows (the replacement for assumption 2). Test the CHSH analogue on your five-event lab geometry. Say which of your four assumptions it keeps and which it drops.

2. Compare the three ways out on one table: the quantum measure, your finite-capacity source, and the future-dependent SJ state. For each give the Bell value it can reach, its log negativity, whether earlier records are kept, and how many parameters it needs.

3. Gravity. For whichever of steps 1 and 2 survives, give the stress-energy it assigns to a null pulse and check the focusing benchmark with no adjustable coupling. Carry the R phi^2 coefficient and the de Sitter response. Say whether Newton's constant is still an input.

4. The mirror. Your extrapolation says the wrong-corner weight approaches a nonzero limit, so the Spin(10) squares do not remove the mirror at the couplings tried. Before scanning further, say whether the interaction class is the problem. Test the four-fermion interactions used in recent lattice studies of symmetric mass generation on the same slab, with an interface detector.

5. Dark matter, particles and strong sector. Keep the X window table, Dirac neutrinos and the double-beta rule. Report a stable relic or confinement only if step 4 gives a gap.

6. Clocks and distance. Keep the photonic design (128 paired runs, about 386,000 event tags). Add the comparability-fraction curvature statistic q(0) = 1/10, q'(0) = -2/525 as a third record-only instrument, and give its run count at the same noise.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the symmetric-extension theorem's finite-n Gaussian bound, the five-event negativity formula, the split-source formulas and the strong-positivity check of step 1 in Lean or certified arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Count the source capacity k as a parameter unless it is derived.

New models: keep the competition with predictions written first and a parameter penalty. Entries: the quantum measure on growth histories, the finite-capacity source, the SJ state (future-dependent), the band-limited signed kernel (blocked by the positive linear counterterm), the Weyl-rule truncation (failed), the comparability rival lambda, the Spin(10) mirror and an SMG four-fermion mirror, gauged U(1)_X broken to Z4, and constant Lambda.

Measurement ideas for scientists: for each model give the predicted size, or say it predicts none. Include a CHSH test on a photonic or qubit simulator of the five-event geometry, the photonic clock-ruler-comparability test with run counts, interface detectors in SMG simulators, the source and length needed for the focusing test, Fermi, CTA and IceCube timing, CMB-S4 Delta N_eff, and pulsar timing and LISA for Z4 strings.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the decoherence functional in step 1 is fixed by the order and its growth or needs input by hand.
```
