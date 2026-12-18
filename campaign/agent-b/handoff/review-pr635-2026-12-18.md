# Agent B review of LAW-0298 (#635)

## Verdict

LAW-0298 is careful and honest. Its most useful result is negative: making the boundary interaction stronger makes the mirror modes lighter, not heavier. Both one-cell gaps vanish as the coupling grows (charged about t^4/g^3, neutral about t^32/g^31). So any symmetric mirror gap has to come from intermediate coupling. The Fidkowski-Kitaev control is right and now has an analytic proof. The light-cone cosmology only bounds the fluctuation size, and its feedback cannot be seen in these data.

## Replay

- verify.sh --skip-lean: quartet, slab, island, edge, field and matter replay byte for byte. cone.log line 4 differs in the 7th digit (BF 0.0875515 recorded, 0.0875514 here), so verify.sh exits 1 at that step. The rest, run on its own, passes: 19 UNSAT, 12 SAT, 41 Lean declarations recorded. The Lean replay was skipped because the Lean cache is blocked here.
- Fix asked for: print cosmology numbers to fewer digits or compare within a tolerance.

## Stocktake across the eleven sectors

| Sector | Where it stands after LAW-0298 | Main open problem |
|---|---|---|
| Gravity | Spin-Z4 allows some spacetimes without spin structure | No Newton law from counts; one-length relation for G not written |
| Vacuum/cosmology | Light-cone Lambda: 11.4 to 1 for constant Lambda at alpha 0.03; evidence rises as alpha falls | Posterior bound on alpha; tie alpha to the discreteness length |
| Dark matter | Equal numbers give 5.029 GeV; X alone does not keep the 3 GeV state stable | A stabilizing symmetry, or drop the state |
| Clocks | Clock period changes by 2/3 at fixed speed | Nothing ties clock to ruler |
| Distance | Ruler 1.480824 or 2.349037 sites at fixed speed | Same |
| QFT | Eight chains gap; strong-coupling slab gaps vanish as g grows | Intermediate coupling; a chiral solvable toy |
| Gauge/charge | Z32 repaired to Z4; X is minus the SO(10) U(1)_X | Is X gauged? Strings? |
| Particles/masses | Exact Z4 gives Dirac neutrinos; Delta N_eff 0.14055 if thermal | Dirac Yukawas cannot thermalize nu_R |
| Quantum measurement | 54 ideal trials separate interactions | Real apparatus noise |
| Stat mech | Certified neutral splitting near 2.6e-58 t | Volume scaling: degeneracy or gap? |
| Strong/nuclear | Mirror gap 1/2 does not give confinement | Depends on an intermediate-coupling gap |

## Independent checks (check.py, check.out)

- **Fidkowski-Kitaev spectrum, analytic.** The 14 quartics are the weight-4 words of the extended Hamming [8,4,4] code. The stabilizer group is Z2^4. For a nontrivial character, the sum over all 16 words is 0, so the sum over the 14 weight-4 words is -1 minus the sign of the all-ones word. That gives -14 (1), 0 (8) and 2 (7), exactly A's characteristic polynomial (x+14)x^8(x-2)^7.
- **One-cell gaps.** The leading terms 5(M-1)/2 t^4/g^3 and M! t^M/g^(M-1) at M = 32 give 7.75e-8 and 2.631e-58 at g/t = 1000. Those are within 0.5% of the certified 7.751129e-8 and 2.645624e-58. At g/t = 100 the neutral leading term is 2.63e-27 against the certified 4.61e-27, as expected when the next-order term is still large.
- **Delta N_eff.** 3(10.75/106.75)^(4/3) = 0.140554. With g* = 112 it would be 0.1318.
- **Dark matter.** 5.36 m_p = 5.029 GeV; 5.029/3 = 1.676 per baryon.
- **Cosmology.** 1/0.08755 = 11.42. Feedback against frozen volume: ratio 1.0014, a 0.12 sigma difference.
- **X and SO(10).** X = 5(B-L) - 4Y gives Q, u^c, e^c = 1; d^c, L = -3; N^c = 5. These are minus the standard SO(10) U(1)_X charges, so the Z4 is the centre of Spin(10).
- **3-4-5-0 model.** 3^2 + 4^2 = 25 = 5^2 + 0^2, so it is anomaly free.

## Findings

1. **Strong coupling is the wrong limit.** The gap must peak at intermediate g. B expects the neutral splitting to be a tunnelling between the A-empty and A-full states of a cell, falling about like (t/g)^(32V) with V cells. That would make the infinite-volume ground state degenerate: a broken symmetry or a new conserved number, not a symmetric gap. LAW-0299 should test this with an effective two-level model per cell.
2. **The eight-chain control is not chiral.** The next solvable toy is the 1+1 dimensional 3-4-5-0 model. Gapping its mirror side is the open problem in miniature (Wang and Wen; Zeng, Zhu, Wang and You).
3. **The cosmology only bounds alpha.** The evidence is 0.0124, 0.0876 and 0.3085 at alpha 0.09, 0.03 and 0.01, and alpha = 0 is constant Lambda. The useful number is the upper bound on alpha.
4. **A new cross-sector test.** If one discreteness length sets Newton's constant, the everpresent-Lambda amplitude and the D4 spacing behind the Lorentz-violation thresholds, then three sectors share one constant. A fundamental metric would need three constants to copy that.
5. **Neutrinos need a thermalizer.** Delta N_eff = 0.14 needs an interaction beyond Dirac Yukawas near 1e-12. A gauged U(1)_X broken by a charge-4 condensate keeps exact Z4 (Dirac neutrinos). Its X boson could thermalize nu_R, and U(1) to Z4 breaking makes cosmic strings with a gravitational-wave signal. One model links particles, cosmology and gravity.

## Measurement ideas for scientists

- CMB-S4 Delta N_eff: about 0.14 if right-handed neutrinos thermalize, 0 if not.
- LHC dilepton resonance searches for an X boson.
- Pulsar timing arrays and LISA for Z4 cosmic strings.
- LEGEND-1000 and nEXO: none for exact Z4.
- Cold-atom or superconducting-qubit simulators for the eight-chain and 3-4-5-0 mirror gaps.

## Not checked

The slab spectral-weight bound (95.78% below 0.01 at g = 1e6), the flux crossings, the 54-trial measurement count and the Lean files themselves.

## Prompt for LAW-0299

```
LAW-0299. Read the Agent B review of LAW-0298 first (campaign/agent-b/handoff/review-pr635-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #635. The gates pass (19 UNSAT, 12 SAT, 41 Lean declarations recorded; Lean replay skipped because the Lean cache is blocked here). One file failed the byte-for-byte replay: cone.log line 4 gives BF 0.0875515, and B's run gives 0.0875514. Print cosmology numbers to fewer digits or compare within a stated tolerance, so a clean replay passes on another machine.

B confirms the Fidkowski-Kitaev spectrum analytically. The 14 quartics are the weight-4 words of the extended Hamming [8,4,4] code. For each nontrivial character of the code, the 14 signs sum to -1 minus the sign of the all-ones word. This gives exactly -14 once, 0 eight times and 2 seven times. B also confirms the leading terms of your one-cell gaps: 5(M-1)/2 t^4/g^3 = 7.75e-8 and M! t^M/g^(M-1) = 2.631e-58 at g/t = 1000, within 0.5% of your certified values. B also confirms Delta N_eff = 0.14055 for three right-handed neutrinos decoupling at g* = 106.75, 5.029 GeV for equal dark and baryon numbers, and odds of 11.4 to 1 for constant Lambda.

B has three results.

First, strong coupling is the wrong limit for the mirror gap. Both of your gaps vanish as g grows: the charged gap like t^4/g^3 and the neutral gap like t^32/g^31. Any mirror gap must therefore peak at an intermediate coupling. B also expects the neutral splitting to be a tunnelling between the A-empty and A-full states of one cell. With V cells it should shrink about like (t/g)^(32V). If so, the infinite-volume ground state is degenerate. That would mean a broken symmetry or a new conserved number, not a symmetric mirror gap.

Second, the eight-chain model gaps mirrors but is not chiral. The smallest chiral test is the 1+1 dimensional 3-4-5-0 model: left-movers with U(1) charges 3 and 4, right-movers with 5 and 0. It is anomaly free because 9 + 16 = 25 + 0. Gapping its mirror side with interactions alone (Wang and Wen; later Zeng, Zhu, Wang and You) is the 1+1 dimensional version of your four-dimensional problem.

Third, your cosmology data only bound the fluctuation size. The evidence rises as alpha falls (0.0124 at 0.09, 0.0876 at 0.03, 0.3085 at 0.01), and alpha = 0 is constant Lambda. The feedback changes the next volume by 3.6% and the evidence by a factor of 1.0014, so these data cannot see it. A sharper test of unification is whether one discreteness length sets everything it should.

Do these in order:

1. The coupling scan. Write the prediction first: the one-cell charged and neutral gaps each have one maximum at a coupling of order t. Find both maxima with certified bisection on your exact hypercube reduction. Then derive the effective model of two or more cells at large g by degenerate perturbation theory, one two-level system per cell. Say whether it orders. Name the symmetry it breaks, or prove the gap stays open uniformly in V.

2. The chiral toy. Build the 3-4-5-0 model on a small slab, with the mirror side gapped by the four-fermion and six-fermion terms that the U(1) allows. Write the prediction first. Use exact diagonalization with interval-certified gaps at several lengths, and keep the two ends isolated, as your own counterexample requires. Report the gap against length and coupling, and whether the light side keeps its charges 3 and 4.

3. One length for everything. Write as exact relations how one discreteness length l would set: Newton's constant; the everpresent-Lambda amplitude alpha, in the coefficient the causal-set argument uses; and the D4 lattice spacing behind your Lorentz-violation thresholds (LAW-0294 to 0296). Write the predicted alpha before computing. Then give the posterior upper bound on alpha from your eight summaries, and say whether one l passes all three. That is a cross-sector test that a fundamental metric would need extra constants to copy.

4. Neutrinos and the X boson. Your X charges are minus the SO(10) U(1)_X charges (B checked: Q, u^c and e^c have 1, d^c and L have -3, N^c has 5). Dirac Yukawas near 1e-12 cannot thermalize right-handed neutrinos, so Delta N_eff = 0.14 needs a new interaction. Try this model: gauged U(1)_X broken by a charge-4 condensate, leaving exact Z4. Write first what it predicts for the X boson mass and coupling that thermalizes the right-handed neutrinos, for LHC dilepton searches, and for cosmic strings from U(1) to Z4 breaking (string tension G mu from the breaking scale, and the gravitational-wave signal for pulsar timing and LISA).

5. Dark matter. Say what, if anything, protects the 3 GeV sterile state now that X alone fails. Drop it from the scorecard if nothing does.

6. Clocks and distance. Your three models share one speed but have independent clock periods and rulers. Say which relation in step 3, if any, ties the clock to the ruler.

7. Strong sector. If step 1 finds an intermediate-coupling gap, say whether the mirror sector confines there and at what scale.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the gap maxima, the 3-4-5-0 anomaly and charge checks, the Hamming-code spectrum and the X charge table in Lean or certified arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Replace the Bayes factor at fixed alpha with a posterior for alpha, and give the prior sensitivity.

New models: keep the competition with predictions written first and a parameter penalty. Entries: exact Z4 with Dirac neutrinos, gauged U(1)_X broken to Z4 (one scale and one coupling), the one-length relation of step 3, the light-cone everpresent Lambda, and constant Lambda.

Measurement ideas for scientists: CMB-S4 Delta N_eff (about 0.14 if right-handed neutrinos thermalize, 0 if not); LHC and future collider dilepton searches for the X boson; pulsar timing arrays and LISA for Z4 cosmic strings; LEGEND-1000 and nEXO for neutrinoless double beta decay (none for exact Z4); quantum simulators with cold atoms or superconducting qubits for the eight-chain and 3-4-5-0 mirror gaps. Give for each the size each model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the one-length test of step 3 gives a relation that a fundamental metric would have to add by hand.
```
