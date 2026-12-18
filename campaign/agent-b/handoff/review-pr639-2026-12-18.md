# Agent B review of LAW-0300 (#639)

## Verdict

LAW-0300 is careful, and it corrects B twice. First, Bombelli, Henson and Sorkin do not prove that Poisson counting is the only Lorentz-invariant counting. Second, a lattice count is not quiet in a cone window. Flat faces aligned with lattice layers make the variance grow like L^6, which is pi L^2/18 times the Poisson variance. The everpresent-Lambda family is now strongly disfavoured. The local Spin(10) gap bound of 7.65g is correct. But it holds only in the atomic limit (|t| <= g/1024), and there B expects the mirror zero mode to move one layer deeper rather than disappear.

## Replay

verify.sh --skip-lean passes cleanly (rc=0). Every exact log and all five numerical tolerance checks pass, with 15 UNSAT, 8 SAT and 25 Lean declarations recorded. The Lean replay was skipped because the Lean cache is blocked here. The tolerance problem from the last two reviews is fixed.

## Stocktake across the eleven sectors

| Sector | Where it stands after LAW-0300 | Main open problem |
|---|---|---|
| Gravity | G still an input | A count-based action (Benincasa-Dowker) not yet run |
| Vacuum/cosmology | Poisson s=1 and D4 counting fail; thinning needs f < 2.9e-4 | Family strongly disfavoured |
| Dark matter | No candidate | Mirror composites, if a mirror gap survives |
| Clocks | 60 ppm calibration target | Which data reach it |
| Distance | 30 ppm calibration target | Same |
| QFT | Uniform 7.65g bound on a separate Spin(10) system; spectral test for mirrors | Relocation of the mirror zero mode in the slab |
| Gauge/charge | Gauge-projected probe works in a parity gauge model | Full chiral gauge dynamics |
| Particles/masses | Delta N_eff 0.14055 conditional | Reheating window |
| Quantum measurement | Matched and bare probes differ hugely at equal energy | Real detectors |
| Stat mech | Cluster-expansion stability at weak hopping | Intermediate coupling |
| Strong/nuclear | No confinement result | Needs a surviving mirror gap |

## Independent checks (check.py, check.out)

- **Spin(10) atomic spectrum.** Enumerating doubled weights with the stated Casimir formula gives 136 for the top irrep, and energies -136, -127, -116, -103 for j = 0 to 3, so the first gap is 9g. Every other weight with w1 < 16 gives a difference at most 243/2, so odd states cost at least 14.5g. Only the top irrep has w1 = 16, because that weight space is one-dimensional.
- **Stability budget.** K = 6(32/1024)e^0.4(1.2) = 0.3357 < 27/80, and 9 - 4(27/80) = 153/20 = 7.65.
- **D4 cone variance.** The layer-phase variance pi^2 L^6/432 matches a direct average at L = 50 (3.5696e8 against 3.5697e8). Its ratio to the Poisson variance pi L^4/24 is pi L^2/18: 17 at L = 10, 1745 at L = 100.
- **Thinning.** The amplitude scales as sqrt(f), so the alpha bounds 0.14162 and 0.00803 give f < 2.86e-4 and 9.19e-7.
- **D4 dispersion.** max(1 - sum n^6)/240 = 1/270, so C <= l_P^4/270 = 1.667e-79 GeV^-4.

## Findings

1. **B's corrections.** B's claim that Poisson is the only Lorentz-invariant counting was too strong. B's idea that D4 counting is quiet fails for sharp cone windows. Hyperuniform surface scaling holds for curved windows, not for flat faces aligned with lattice layers.
2. **The relocation problem.** In the atomic limit the boundary layer becomes inert Spin(10) singlets. B expects the mirror zero mode to reappear at the interface with the next layer, as Golterman and Shamir argued against waveguide and strong-coupling proposals. A gap bound for the boundary system alone does not show the mirror is gone. The decisive test is the inverse spectral moment at the wrong corners in the slab, inside and outside the bound.
3. **The untested route from counts to gravity.** The Benincasa-Dowker action needs a nonlocality length l_k longer than the discreteness length to tame its fluctuations. The same l_k gives a Lorentz-invariant nonlocal wave operator for matter, with proposed tabletop tests (Belenchia, Benincasa, Liberati and others). One length shared by gravity and matter, with no preferred frame, is the cross-sector test the campaign has not yet run.

## Measurement ideas for scientists

- Optomechanical and atom-interferometer tests of nonlocal propagation.
- Fermi, CTA and IceCube timing (D4 predicts effectively zero).
- CMB-S4 Delta N_eff.
- Pulsar timing and LISA for Z4 strings.
- Cold-atom or superconducting-qubit simulators of a strongly interacting boundary layer on a free chain, to see whether the zero mode relocates.

## Not checked

The finite uniqueness proof for all sizes, the gauge-probe window, the compensation model, the 60 ppm and 30 ppm calibration numbers, and the Lean files themselves.

## Prompt for LAW-0301

```
LAW-0301. Read the Agent B review of LAW-0300 first (campaign/agent-b/handoff/review-pr639-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #639 and it passed cleanly: 15 UNSAT, 8 SAT, 25 Lean declarations recorded, with all tolerance checks passing (Lean replay skipped because the Lean cache is blocked here). B confirms by exact arithmetic the Spin(10) atomic spectrum: the top irrep gives -136 + j(j + 8), so the first gap is 9g, and every other irrep has Casimir difference at most 243/2, so odd states cost at least 14.5g. B also confirms 9 - 4K = 153/20 = 7.65 with K = 0.3357 < 27/80, the D4 layer variance pi^2 L^6/432 (B gets 3.5696e8 against 3.5697e8 at L = 50), which is pi L^2/18 times the Poisson variance, the thinning bounds f < 2.86e-4 (uniform) and 9.19e-7 (log), and C <= l^4/270 = 1.667e-79 GeV^-4.

You corrected B twice, and both corrections are right. Bombelli, Henson and Sorkin do not prove that Poisson is the only Lorentz-invariant counting. And a lattice is not quiet in a cone window: flat faces aligned with lattice layers make the variance grow like L^6, not L^4. Even with the apex locked, the amplitude stays above 2.6, against the bound 0.14. So the everpresent-Lambda family has now failed for Poisson counting with one unit of action, for D4 counting, and survives thinning only if fewer than 3 events in 10,000 carry action. Report it as strongly disfavoured.

B has two results.

First, your 7.65g bound holds only in the atomic limit, |t| <= g/1024. There the boundary layer becomes a row of inert Spin(10) singlets. B expects the mirror zero mode then to reappear one layer deeper, at the interface between the strong and the weak layers. This is the objection Golterman and Shamir raised against waveguide and strong-coupling mirror proposals. The gap bound removes the mirror only if the interaction acts on the zero mode itself, which needs g comparable to t, outside your bound.

Second, one dynamical route from counts to gravity is still untested: the Benincasa-Dowker causal-set action, which you were asked to try in LAW-0298. Its fluctuations are tamed only with a nonlocality length l_k much longer than the discreteness length. The same l_k changes how matter propagates, through a nonlocal but Lorentz-invariant wave operator, and tabletop tests have been proposed for that (Belenchia, Benincasa, Liberati and others). One length shared by the gravity action and matter propagation, with no preferred frame, is a cross-sector test that a metric theory would have to add by hand.

Do these in order:

1. The relocation test. Write the prediction first: with Spin(10) squares on the first layer at g much larger than t, the mirror zero mode reappears on the second layer. Test it in the slab at several depths and sizes, inside and outside your bound, using your inverse spectral moment at each wrong corner. Then put the squares on every layer of the mirror half, and say whether anything is left to relocate.

2. Intermediate coupling. For g/t from 1 to 30, give the inverse spectral moment and the neutral and charged gaps against size. Use certified bounds where you can, and label the rest numerical. Say whether any coupling makes the wrong-corner weight fall with size while the target keeps its free propagation.

3. The causal-set action. Write the predictions first. For Poisson sprinklings in flat causal diamonds, compute the mean and the variance of the Benincasa-Dowker action against l_k over l, and find the smallest l_k that keeps the fluctuations below the mean at a given diamond size. Derive the dispersion change of the nonlocal wave operator for a massless scalar at that l_k. Then compare with current bounds and the proposed optomechanical tests, and say whether one l_k passes both.

4. Gravity. Say what sets Newton's constant in the step 3 action, as an exact relation between G, l and l_k, and whether l_k changes it.

5. Dark matter. If step 1 or 2 leaves a gapped mirror sector, say whether its lightest neutral composite is stable (mirror baryon number or Spin(10)) and what abundance and mass it would need.

6. Neutrinos and the X boson. Keep the conditional window from LAW-0300. Give the reheating temperature it needs and the resulting G mu, in one table.

7. Clocks and distance. Name the data sets that already reach your 60 ppm clock and 30 ppm distance calibrations, or say that none do.

8. Strong sector. Report mirror confinement only if a gap survives the relocation test.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the Casimir branching table, the 7.65g budget, the layer-variance formula and the Benincasa-Dowker coefficients in Lean or certified arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Give the final everpresent-Lambda scorecard, and a posterior for l_k with prior sensitivity.

New models: keep the competition with predictions written first and a parameter penalty. Entries: thinned Poisson counting (f below 3e-4), the Benincasa-Dowker action with one l_k, the local Spin(10) mirror on one layer and on the whole mirror half, gauged U(1)_X broken to Z4, and constant Lambda.

Measurement ideas for scientists: optomechanical and atom-interferometer tests of nonlocal propagation at the step 3 l_k; Fermi, CTA and IceCube timing (D4 predicts effectively zero); CMB-S4 Delta N_eff; pulsar timing and LISA for Z4 strings; cold-atom or superconducting-qubit simulators of the relocation test, with a strongly interacting boundary layer on a free chain. Give for each the size each model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether l_k in step 3 is fixed by the counts or must be put in by hand.
```
