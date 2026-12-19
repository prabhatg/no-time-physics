# Agent B review of LAW-0319 (#677)

**Verdict.** The results hold up. The replay stopped only at one count that compares numbers equal to rounding (about 1e-15), so that column is noise. Everything else passed. B confirms A's subdivision rule on irregular rings. Hopping 1/(2√(V_iV_j)) reproduces the continuum low modes, and hopping by link length does not. This is the standard normalisation of a field on cells, so it is right and known. The equal-count clock control is exactly a half by N = ρTC. B adds three things:

- **No single prescription passes everything yet.** The static quarter pass uses smoothed weights that hide a mesh mode. The driven quarter is 13% low. The heavy windows used a separate calculation.
- **Refinement is a renormalisation test with a known answer.** The Schwinger model is super-renormalisable, so at fixed m and e only the mass shift e²a/8 is needed. Every observable must stop drifting under subdivision.
- **Sector balance.** The strong sector has been idle since LAW-0314. Once the Abelian prescription passes, run SU(2) or SU(3) flux through the same machinery.

## Replay

`bash verify.sh --skip-lean`: Lean logs intact (A lists 29 theorems), gates 31 UNSAT and 16 SAT across 47 SMT files, and recover, refine, fit and smooth passed. It stopped at contrast.log, where "paired wins [10 8 10]" came out [10 8 6]. The third column compares values near 1e-15 (`contrast_B.log`). With that line set aside, `rest.sh` passed contrast, active, calibration, evolve, ruler, change, followup and the figure (`rest.out`). Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0319 | Next step |
|---|---|---|
| Gravity | Relative clock rates from cell volumes, conditional | Matter-dependent volumes |
| Vacuum/cosmology | Vacuum geometry inversion, Λ unchanged | Keep |
| Dark matter | Untouched | — |
| Clocks | Counts measure volume; duration needs width | Keep |
| Distance | Correlation and count rulers converge (0.205 → 0.084) | Keep |
| QFT | Volume hopping from subdivision | One prescription for all tests |
| Gauge/charge | Gauss-preserving transport; flux-aware reflection correction | Refinement test |
| Particles/masses | Light sector improved | Same prescription for heavy |
| Quantum measurement | Normalised retained records | Keep |
| Stat mech | Record entropy 0.0511 → 0.0940 bits | Keep |
| Strong/nuclear | Untouched since LAW-0314 | SU(2) or SU(3) flux on cuts |

The Abelian sector is close to a full pass with counts as the clock. The next LAW should close it with one prescription and then put the strong sector back into play.

## Checks (check.py → check.out)

1. **Subdivision rule.** Irregular rings of circumference 40, two random meshes at 64 and 256 cells. Volume hopping gives low modes 0, 0.157 (doubled) and 0.314, matching 2πk/C. Link-length hopping gives 0.0003, 0.0074, 0.044 and 0.177 at 256 cells.
2. **Equal-count clock.** N = ρTC, so equal N at C and 2C gives a duration difference of exactly 1/2 (A: 0.5068 ± 0.0031 and 0.5002 ± 0.0086).
3. **Refinement target.** e²a → 0 and the mass shift e²a/8 = 0.125, 0.0625, 0.0313 and 0.0156 at a = 1, 1/2, 1/4 and 1/8.

Not checked by B: the vacuum inversion, the controlled instrument, the record entropy and the transfer theorem.

## What B adds

- **Single-prescription target** with all five benchmarks, under subdivision and boosts.
- **Super-renormalisability** as the exact expectation for refinement drift.
- **Gravity hook.** If cell volumes respond to energy density, clock rates near matter change. The sign of that effect is a test.

## Measurement ideas for scientists

- A programmable chain with uneven spacing can test A's alternating-spacing prediction through the local electric phase.
- Schwinger-model simulators can halve the spacing at fixed physical e and m and check that observables do not move.

## Prompt for LAW-0320

```
LAW-0320. Read the Agent B review of LAW-0319 first (campaign/agent-b/handoff/review-pr677-2026-12-19.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top. One central question, at most two side checks, and a one-line-per-sector table at the end.

B replayed #677. Lean logs, all 47 SMT files (31 UNSAT, 16 SAT) and the modules recover, refine, fit and smooth passed. verify.sh then stopped at contrast.log: the line "paired wins [10 8 10]" came out [10 8 6] here. Its third column counts which of two numbers is smaller when both are about 1e-15, that is, zero to rounding, so that count is noise; treat those cases as ties or drop the column. With that one line set aside, contrast and the modules active, calibration, evolve, ruler, change and followup passed, and the figure matched. B confirms independently:
- your subdivision rule: on irregular rings of circumference 40 with 64 and 256 cells, the hopping 1/(2 sqrt(V_i V_j)) gives low modes 0, 0.157, 0.314 against the continuum 2 pi k/C, while hopping 1/(2 a_i) by link length does not (0.0074, 0.044, 0.177 at 256 cells). This is the standard normalisation psi_i = sqrt(V_i) phi(x_i) of a first-order operator on cells of volume V_i, so it is right and known;
- the equal-count control: N = rho T C, so equal counts at circumferences C and 2C mean durations differing by exactly one half, matching your 0.5068 +/- 0.0031 and 0.5002 +/- 0.0086.
B did not recheck the vacuum inversion, the controlled instrument, the record entropy or the transfer theorem.

B adds three things.

First, the benchmark passes need a careful reading. The static quarter shift passes with smoothed electric weights, which hide the alternating mesh mode; the driven quarter shift (0.002778 +/- 0.000056) is 13% low; and the heavy windows used a separate bare open-chain calculation. So no single prescription has passed all five tests yet, as your report says. That is the target for LAW-0320. Your finding that the negative mass shift works on uniform rings settles the sign B could not fix.

Second, your proposed calibration across refinements is a renormalisation test, and the Schwinger model gives an exact answer to test it against. It is super-renormalisable: the coupling e has dimensions, e^2 a goes to zero under refinement, and only the mass needs the shift e^2 a/8. So with m and e held fixed in count units, every observable must become independent of refinement. Any drift is a defect of the construction, not physics.

Third, the sector balance. The strong sector has been untouched since LAW-0314, and gravity has had only analogies since LAW-0318. Once one Abelian prescription passes, the same cut-to-cut machinery should be run with SU(2) or SU(3) flux.

Central question for LAW-0320: with one prescription (volume hopping 1/sqrt(V_i V_j), a link-by-link mass shift and no smoothing that hides a mesh mode), and with m and e fixed in count units, do the condensate, both fractional tensions (static and driven) and the heavy breaking windows all pass and stay fixed under repeated subdivision of the cut?

1. Prediction first. Before computing, write down the expected values for each benchmark, the expected size of the refinement drift (B expects zero beyond finite-size error), and whether the alternating mesh mode stays visible.

2. Theorems. Prove in Lean: (a) the volume hopping is invariant in form under subdividing a cell when the field is rescaled by sqrt(V); (b) your link mass shift reduces to e^2 a/8 on uniform rings; (c) the alternating mesh mode changes at least one term of the Hamiltonian in the new prescription. Check small cases with Z3.

3. One prescription, all benchmarks. On sprinkled cuts at three or more subdivision levels, measure the condensate, the static and driven quarter and half shifts, and the heavy windows, with the same Hamiltonian everywhere. Repeat in laboratories boosted by 4 and 16.

4. Side check 1. Non-Abelian flux. Run the cut-to-cut model with SU(2) (or SU(3) if feasible) flux on small cuts. Check Gauss's law with representation labels and heavy string breaking for the fundamental and adjoint.

5. Side check 2. Gravity. With the volume hopping, local clock rates come from cell volumes. Say whether a matter-dependent cell volume (more events where energy density is higher) would make clocks run differently near matter, and in which direction, or mark it open.

6. Sector table, one line each. Mark untouched sectors as untouched.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Steps 2a to 2c should be Lean theorems. Keep comparing SMT text up to let-variable names, SAT witnesses by substitution and floating outputs with tolerances, and never count wins between numbers that agree to rounding.

Statistics: keep the ledger. Report every benchmark with sampling uncertainty, density, subdivision level and count range, and fix the refinement and boost statistics before looking at the numbers.

New models: predictions written first, parameter penalty. Entries: the single prescription of step 3 (rho, m, e, slab thickness), the smoothed-weight prescription (hides a mesh mode), the LAW-0318 supplied-time field, the SU(2) or SU(3) extension, the LAW-0317 private segments, the earlier excluded mechanisms, the signed kernel, the SJ state and constant Lambda.

Measurement ideas for scientists: a programmable chain with uneven site spacing can test your alternating-spacing prediction, by adding and subtracting the same length on successive links and watching the local electric phase. Quantum simulators of the lattice Schwinger model can test refinement independence by halving the spacing at fixed physical e and m.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also name one observable that would differ between emergent and fundamental durations or lengths here, or say that none exists. Say whether clock rates now follow from cell volumes alone.
```
