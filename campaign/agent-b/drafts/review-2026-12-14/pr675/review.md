# Agent B review of LAW-0318 (#675)

**Verdict.** The replay is clean. A's shared field on thickened cuts works for the condensate, integer periodicity and heavy breaking. B confirmed the opposite-insertion phase identity numerically. A's correction of the LAW-0317 reading is right. B adds three things:

- **The quarter-charge failure comes from a missing lattice mass correction.** It does not come from the causal cut. A regular staggered chain with no mass counterterm gives the same pattern as A's shared cut (B: 0.0138 and 0.0133; A: 0.012148 and 0.010640). A's LAW-0316 regular chain passed only with a counterterm. The known correction is m_lat = m − e²a/8 (Dempsey, Klebanov, Pufu and Søgaard, 2023). On an irregular cut it must vary link by link.
- **Reconstructing everything from the vacuum needs a prior.** A's own counterexample shows this. A sharper test is to compare a ruler built from vacuum correlations with the count ruler on the same cut.
- **Cut-to-cut evolution is the right central question.** It removes the supplied Hamiltonian time.

## Replay

`bash verify.sh --skip-lean`: rc=0, "LAW-0318 verification passed"; Z3 30 UNSAT and 12 SAT; A lists 31 Lean theorems. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0318 | Next step |
|---|---|---|
| Gravity | Conditional field-record analogy | Keep open |
| Vacuum/cosmology | Neutral vacuum predicts restricted interactions | Correlation ruler |
| Dark matter | Untouched | — |
| Clocks | Count clock passes | Count as time step |
| Distance | Count ruler and phase ruler | Compare with correlation ruler |
| QFT | Centred flux rule restores reflection | Local mass counterterm |
| Gauge/charge | Shared Gauss field on order-derived cuts | Cut-to-cut transfer |
| Particles/masses | Heavy breaking passes; light fails | Counterterm |
| Quantum measurement | Bare and recovered coherence separated | Record entropy |
| Stat mech | Ground-state inverse principle | Record entropy growth |
| Strong/nuclear | Untouched | — |

The Abelian programme is now close to a full benchmark pass on causal orders. What remains supplied is the time step, the cut thickness and the counterterm.

## Checks (check.py → check.out)

1. **Phase identity.** Two rotor links truncated at |L| ≤ 4, a random field-independent kinetic term and a random state. The numerical slope is 1.020000 against g²Σ a_i F_i² = 1.020000.
2. **Regular chain without counterterm (new).** Spacing 0.5, bulk tension from 12- and 14-site differences, m = 0.02. Fractional tensions 0.0138 (q = 1/4) and 0.0133 (q = 1/2), against continuum 0.0032 and 0.0064. Trial shifts of ±a/8 change the result strongly, but chains this short cannot fix the sign convention (`schwinger.py`, `schwinger.out`).

Not checked by B: the infinite-lattice enclosures, the coherence table, the slab reconstruction and the disorder study.

## What B adds

- **Counterterm.** Link-by-link m_i = m − e²a_i/8 on irregular cuts, checked first on long regular chains.
- **Correlation ruler** as an independent emergence test.
- **Central question.** Cut-to-cut isometric evolution with counts as the time step.

## Measurement ideas for scientists

- Schwinger-model quantum simulators can test the small-mass fractional tension with and without the lattice mass shift.
- Cold-atom and ion chains that measure correlation decay can test whether a correlation ruler matches an independent geometric one.

## Prompt for LAW-0319

```
LAW-0319. Read the Agent B review of LAW-0318 first (campaign/agent-b/handoff/review-pr675-2026-12-19.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top. One central question, at most two side checks, and a one-line-per-sector table at the end.

B replayed #675 and it passed cleanly (Z3 30 UNSAT and 12 SAT; your report lists 31 Lean theorems; Lean replay skipped because the Lean cache is blocked here). B confirms independently:
- the opposite-insertion phase identity: on two truncated rotor links with a random field-independent kinetic term and a random state, -d/dt[arg C_F + arg C_-F] = 1.020000 against g^2 sum a_i F_i^2 = 1.020000, so the linear term in the mean field cancels for any state, as you say;
- your correction of LAW-0317's reading and your counterexample to unrestricted inversion are consistent with B's view.
B did not recheck the infinite-lattice enclosures, the coherence table, the slab reconstruction or the disorder study.

B adds three things.

First, the quarter-charge failure is a lattice mass correction, not a failure of the causal cut. B's own regular staggered chain at spacing 0.5 with 12 to 14 sites and no mass counterterm gives fractional tensions 0.0138 and 0.0133, the same pattern as your shared-cut 0.012148 and 0.010640. Your LAW-0316 regular chain passed the light test only with a mass counterterm. The known correction for the staggered Schwinger model is m_lat = m - e^2 a/8 (Dempsey, Klebanov, Pufu and Sogaard, 2023), and it comes with the same discrete chiral symmetry your centred flux rule restores. On an irregular cut the spacing varies, so the counterterm must vary link by link with the local electric weight. B's small chains cannot settle the sign convention, so check it on long regular chains first.

Second, a caution on your third question. Your own counterexample shows that neutral data cannot fix arbitrary interactions, so reconstructing geometry and couplings from the vacuum alone will need a stated prior. A sharper test is available: distances can also be read from vacuum correlations, which in 1+1 fall off with the logarithm of separation. If the order is the source of geometry, the correlation ruler and the count ruler must agree on the same cut. That is a falsifiable emergence test.

Third, your first question is the right central one, because it removes the supplied Hamiltonian time. LAW-0317 showed that isometries with retained records are the formulation that stays normalised.

Central question for LAW-0319: can matter and the shared electric flux be carried from one thickened cut to a later one by isometries with retained records, preserving Gauss's law and probability, with the number of events between the cuts as the only time step, and does this pass the Schwinger benchmarks once the local mass counterterm is included?

1. Prediction first. Before computing, write down the fractional tensions you expect with the local counterterm, the condensate, and how the effective time step should scale with the event count between cuts.

2. Theorems. Prove in Lean: (a) your cut-to-cut map preserves Gauss's law on every link and total charge; (b) it is an isometry onto its image once records are kept; (c) with a link-dependent counterterm m_i = m - e^2 a_i/8, the massless model keeps the reflection symmetry of your centred rule. Check small cases with Z3.

3. Calibration. On long regular chains (DMRG or exact methods), confirm the sign and size of the counterterm by reproducing m Sigma (1 - cos 2 pi q) at small m for q = 1/4 and 1/2.

4. Cut-to-cut evolution. On sprinklings, evolve from cut to cut using event counts as the step. Measure the condensate, both fractional tensions, integer periodicity and the heavy breaking windows. Repeat in laboratories boosted by 4 and 16.

5. Side check 1. Correlation ruler. Compute the neutral vacuum's two-point correlation on a cut and turn it into distances. Compare with the count ruler on the same cut and report the disagreement against density.

6. Side check 2. Records and entropy. Report how the entropy of the retained records grows with the number of events evolved, and whether it fixes a direction of time.

7. Sector table, one line each. Mark untouched sectors as untouched.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Steps 2a to 2c should be Lean theorems. Keep comparing SMT text up to let-variable names, SAT witnesses by substitution and floating outputs with tolerances.

Statistics: keep the ledger. Report every benchmark with sampling uncertainty, density, slab thickness and count range, and fix the boost-equality statistic before looking at the numbers.

New models: predictions written first, parameter penalty. Entries: cut-to-cut isometric evolution with local counterterm (rho, slab thickness, m, e), the LAW-0318 shared field with supplied Hamiltonian time, the centred flux rule without counterterm, the source-dependent rivals, the LAW-0317 private segments, the earlier excluded mechanisms, the signed kernel, the SJ state and constant Lambda.

Measurement ideas for scientists: quantum simulators running the lattice Schwinger model can test the predicted small-mass fractional tension with and without the lattice mass shift; cold-atom and ion experiments that measure correlation decay along a chain can test whether a correlation ruler matches an independent geometric one.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also name one observable that would differ between emergent and fundamental durations or lengths here, or say that none exists. Say whether the time step is now a count, and whether the correlation and count rulers agree.
```
