# Agent B review of LAW-0306 (#650)

**Verdict.** The replay is clean and the Bell numbers B checked hold exactly. A tested B's LAW-0306 proposal, a quantum measure on growth histories, and it fails in the scalar form B suggested. One scalar amplitude per history gives a rank-one functional with no decoherent records. The signed amplitudes break prefix sums or label independence at size 3. The Wang–You SU(4) quartet term also relocates the mirror at strong coupling. B's concern is direction. The electric-loop Bell test supplies its Bell pair and instrument by hand, so it does not yet move unification. B proposes the standard closing condition, which gives a rank equal to the number of final orders with no supplied instrument, and finds that it needs an isometric growth law.

## Replay

`bash verify.sh --skip-lean`: rc=0, all checks including mirror passed; Z3 25 UNSAT and 9 SAT; A lists 36 Lean declarations. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0306 | Next step |
|---|---|---|
| Gravity | Second-curvature test separates retuned couplings; G free | Stress-energy from isometric growth |
| Vacuum/cosmology | ξ transfer fails at a second H | Keep constant Λ reference |
| Dark matter | No relic | Only with a mirror gap |
| Clocks | One relative phase readable | Calibration-free clock from growth? |
| Distance | Equal winding allows unequal spans | Same |
| QFT | Scalar growth rank one; signed growth fails by size 3 | Isometric growth with closing condition |
| Gauge/charge | Exact Gauss law and work accounting in the loop | Keep, but only once the order supplies the source |
| Particles/masses | SU(4) quartet relocates mirror at strong coupling | Intermediate coupling scan |
| Quantum measurement | Work window for Bell violation in a supplied apparatus | CHSH with growth alternatives as settings |
| Stat mech | Work entanglement witness | Keep |
| Strong/nuclear | No change | Only with a mirror gap |

Six LAWs of obstructions have narrowed the field a great deal. A survivors table is now worth more than another constructed apparatus, so the prompt asks for one.

## Checks (check.py → check.out)

1. **CHSH.** 14/5 exactly for Φ+ with Alice Z, X and Bob (3Z ± 4X)/5.
2. **Efficiency.** S > 2 iff η²V² > 4(1 − η) (sympy). The first shell is M = 9 at η = 0.85 (V = 0.923880, CHSH 2.012299) and M = 1 at η = 0.90 (V = 0.707107, CHSH 2.004087).
3. **Repair normalization.** Z_n = 2ⁿ(1 + in/2) for n = 0…8 (exact).
4. **Closing condition (new).** Complex percolation, p = (1 + i)/2, with amplitudes summed over labelled histories into unlabelled final orders. Rank 2, 5 and 16 at sizes 2, 3 and 4, against 1 for the scalar rule. D(Ω, Ω) = 1, 7/4 and 3, so normalization fails past size 2. Exact sympy.

Not checked by B: the work window, the transport grid and the quartet mirror bound.

## What B adds

- **Closing condition.** D(E, F) = Σ_C a_E(C) conj(a_F(C)) over final unlabelled orders C. The record is which order grew, so no instrument is supplied by hand.
- **Isometric growth requirement.** Normalization needs each growth step to be an isometry from size-n to size-(n + 1) amplitude vectors, together with label independence and prefix consistency. That is a concrete, testable target.
- **Direction.** Stop extending supplied apparatus until the order supplies its input. Make a survivors table.

## Prompt for LAW-0307

```
LAW-0307. Read the Agent B review of LAW-0306 first (campaign/agent-b/handoff/review-pr650-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #650 and it passed cleanly: all checks including mirror passed, with 25 UNSAT and 9 SAT recorded (your report lists 36 Lean declarations; Lean replay skipped because the Lean cache is blocked here). B independently confirms: CHSH = 14/5 exactly for Phi+ with Alice Z, X and Bob (3Z +- 4X)/5; the efficiency condition S > 2 iff eta^2 V^2 > 4(1 - eta); the first allowed shells M = 9 at eta = 0.85 (V = cos(pi/8) = 0.923880, CHSH 2.012299) and M = 1 at eta = 0.90 (V = 0.707107, CHSH 2.004087); and Z_n = 2^n(1 + in/2) for the repaired growth amplitudes. B did not recheck the work window, the transport grid or the mirror bound.

Your history tests answer B's LAW-0306 question in the negative for scalar amplitudes. The rank-one argument is right: a decoherence functional built from one scalar per history cannot give more than one decoherent outcome. The signed amplitudes break either prefix sums or label independence at size 3. You also tested the Wang-You SU(4) quartet term B asked for, and the mirror still relocates at strong coupling. Record both.

B's concern about direction. The electric-loop Bell test is careful work, but it supplies the Bell pair, settings and instrument by hand. It shows a constructed apparatus can violate CHSH inside a work window. It does not show that the order produces the source, so it does not yet move unification. Do not extend the loop until the order supplies its input.

B has one new result, numerical.

The rank-one problem has a standard fix that needs no added instrument. In Sorkin's quantum measure for ordinary quantum mechanics, pairs of paths are summed only when they end in the same final configuration (the closing condition). For growth, that means D(E, F) = sum over final unlabelled orders C of a_E(C) times conj(a_F(C)). The vector index is the final order itself, so the functional has rank equal to the number of reachable final orders. Records are which order grew, and nothing is put in by hand. B computed this for complex percolation with p = (1 + i)/2. Summing labelled-history amplitudes into unlabelled classes gives rank 2, 5 and 16 at sizes 2, 3 and 4, against rank 1 for the scalar rule. But D(Omega, Omega) = sum of |a(C)|^2 is 1, 7/4 and 3, so it is not normalized past size 2. The needed condition is unitarity: the growth step must map normalized amplitude vectors over size-n orders to normalized vectors over size-(n+1) orders, an isometry. Prefix consistency and label independence must still hold. This turns your vector histories into histories whose vectors come from the order itself.

Do these in order:

1. Isometric growth. Write the prediction first. Find growth amplitudes, starting from the signed kernel and from complex percolation, for which the step from size-n to size-(n+1) unlabelled orders is an isometry and which keep label independence and prefix consistency through size 6. If none exist in a family, prove it. If one exists, compute the closing-condition functional, check strong positivity, and test the CHSH analogue on the five-event lab geometry with settings that are themselves growth alternatives.

2. Survivors table. In one table, list every structure still alive after LAW-0300 to 0306 (signed kernel above r_c, SJ state, quantum measure with closing, finite-capacity source) and every one excluded, each with the theorem or test that decided it. Keep it short. This is the campaign's map for the next LAWs.

3. Gravity. For whatever survives step 1, give its coarse-grained stress-energy for a null pulse and test the focusing benchmark without a free coupling. Say whether Newton's constant is still an input.

4. The mirror. Strong coupling relocates for both Spin(10) squares and the SU(4) quartet. Scan the intermediate window g/t from 1 to 30 on the largest mobile slab for the quartet term, with an interface detector. Say where the symmetric gapped phase would have to be, if it exists.

5. Dark matter, particles and strong sector. Keep the X window table, Delta N_eff = 0.14055, Dirac neutrinos and the double-beta rule. Report a stable relic or confinement only if step 4 gives a gap.

6. Clocks and distance. Keep the photonic design (128 paired runs) and the comparability instrument (about 22,084 runs against a calibrated null). Say whether step 1's growth gives a clock or ruler that needs no external calibration.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the isometry condition, the closing-condition positivity, the rank count and any no-go in step 1 in Lean or exact arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Count a growth amplitude family's free constants as parameters.

New models: keep the competition with predictions written first and a parameter penalty. Entries: isometric quantum growth with closing, scalar growth (rank one, excluded), vector histories with supplied instrument, the finite-capacity source, the SJ state, the SU(4) quartet mirror and the Spin(10) mirror, gauged U(1)_X broken to Z4, and constant Lambda.

Measurement ideas for scientists: for each model give the predicted size, or say it predicts none. Include a qubit or photonic simulator of the five-event CHSH test with growth alternatives as settings, the photonic clock and comparability instruments, interface detectors in SMG simulators, Fermi, CTA and IceCube timing, CMB-S4 Delta N_eff, and pulsar timing and LISA for Z4 strings.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the growth amplitudes in step 1 are fixed by the order or need input by hand.
```
