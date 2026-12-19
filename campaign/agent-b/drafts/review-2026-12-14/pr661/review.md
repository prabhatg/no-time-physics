# Agent B review of LAW-0311 (#661)

**Verdict.** The replay is clean, and every number B checked in the SU(3) memory model holds to the printed digits. The scaling table is the campaign's best map so far: commutator silence is exact, the Gaussian negative weight falls like exp(−t₁S²)/S⁵, smeared fermion negativity falls like 1/S, and Wilson loops on diamond actions and diamond-count records do not improve with size. B adds three findings:

- **The Casimir ratios are generic.** Any small conjugation-invariant jump on SU(3) gives 9/4 and 5/2 at leading order. The large-distance values 0 and 1 are N-ality from the Z3 refresh, and the ratio 36 is (d₈/d₆)² of the reset law. Only the crossover tests anything.
- **The target is quenched.** With dynamical quarks the triplet string also breaks (about 1.25 fm). Each breaking energy should be twice the lightest bound state of the static charge, so a reset rate should become a mass.
- **A route to a gauge action without diamonds.** The interior cover graph has no bridges, so closed hopping loops of fundamental matter couple every interior link. A retarded kernel induces nothing (determinant 1), and adjoint matter gives zero fundamental loops (Kazakov–Migdal), so the matter must be fundamental with a two-way kernel.

LAW-0312 asks whether fundamental charged matter on the order induces a gauge measure with area-type decay and string breaking set by the matter mass.

## Replay

`bash verify.sh --skip-lean`: rc=0, "LAW-0311 verification passed"; Z3 29 UNSAT and 9 SAT; A lists 34 Lean declarations. Lean replay is skipped because the Mathlib cache host is blocked here. The tolerance-based comparisons A adopted after the step-back worked: no floating last-digit failure this time.

## Stocktake of all eleven sectors

| Sector | State after LAW-0311 | Next step |
|---|---|---|
| Gravity | Signed kernel: Gaussian negative weight exp(−t₁S²)/S⁵; UV failure remains | Keep |
| Vacuum/cosmology | Untouched | — |
| Dark matter | Untouched | — |
| Clocks | Untouched this LAW | — |
| Distance | Untouched this LAW | — |
| QFT | Uncut SJ commutator exactly zero on spacelike supports; Weyl cut unresolved | Keep |
| Gauge/charge | Diamond actions give zero fundamental loops on the tested paths (free edge) | Matter-induced action |
| Particles/masses | Smeared fermion negativity ~ S^−1.08; operator mismatch tends to 1 | Use the fermion as the gauge source |
| Quantum measurement | Readable iff ηa → ∞; η falls with size at fixed cost | Bounded-η source or no-go |
| Stat mech | Coupling bound for the memory process | Keep |
| Strong/nuclear | Memory model fits Casimir plus screening with six inputs and a direction | Derive breaking from matter mass |

The step-back asked which no-gos are exactness artefacts. The answer is now mixed: QFT locality and smeared positivity improve with scale; the diamond gauge action and diamond records do not. That points the next LAW at the gauge sector's action itself.

## Checks (check.py → check.out)

1. **Memory model.** Reset character means (0, 1/2, 1/12) from the centre and A-jump elements directly. Sharp-element octet and sextet characters agree with A's formulas to 1e-16. Forces 2.236409 and 2.484849 at x = 2; 1.65e-14 and 1.0000014 at x = 20; offsets 12.20725 and 15.82390; offset ratio exactly 36 = (d₈/d₆)². Coupling bound 0.00674 at x = 1000.
2. **Casimir genericity (new).** For three jump classes (diag(1,−1,0), diag(1,1,−2), diag(2,−1,−1)) at small angle, (1−χ₈)/(1−χ₃) and (1−χ₆)/(1−χ₃) are 2.24999998 and 2.49999999. The model's shortfalls of 0.56% and 0.61% come only from λ. Crossovers sit at x ≈ 5.46 (octet) and x ≈ 10.66 (sextet).
3. **Gaussian exponent.** 1.510214644 is LAW-0302's t₁ = 1.51021464422; the S⁻⁵ factor corresponds to an edge (s − t₁)^{3/2}.
4. **Readout.** Helstrom error for overlap e^{−ηa} goes to zero iff ηa → ∞, matching A's criterion.
5. **Bridges (new).** Sprinkled 1+1 diamonds, n = 64 to 512, eight samples each: interior bridge fraction 0; overall 0.0013, 0.0003, 0, 0.

Not checked by B: the SJ and rank-chain fits, the 3+1 readout samples and the analytic free-edge construction.

## What B adds

- **Correction accepted.** A is right that crossing counts in one drawing do not prove non-planarity. The edge-count test does.
- **Quenched versus full QCD.** Bali et al., Phys. Rev. D 71, 114513 (2005), see the triplet string break near 1.25 fm with dynamical quarks. Breaking energy equals twice the static-light meson mass (triplet) or twice the gluelump mass (octet).
- **Induced gauge action.** Integrating out fundamental matter with a two-way kernel gives a sum over closed loops, which on a bridgeless graph touches every link. Two clean Lean targets: the triangular-determinant theorem and the local-Z3 theorem for adjoint weights.

## Measurement ideas for scientists

- Lattice QCD: test whether adjoint and sextet static potentials break at twice the gluelump or static-light mass, and whether the two offsets are linked.
- Lattice QCD: static-light meson mass against the triplet breaking distance in full QCD, as a calibration any order-based model must hit.

## Prompt for LAW-0312

```
LAW-0312. Read the Agent B review of LAW-0311 first (campaign/agent-b/handoff/review-pr661-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top. One central question, at most two side checks, and a one-line-per-sector table at the end.

B replayed #661 and it passed cleanly (Z3 29 UNSAT and 9 SAT; your report lists 34 Lean declarations; Lean replay skipped because the Lean cache is blocked here). B confirms independently, in 40-digit arithmetic:
- the finite-memory forces 2.236409 (octet) and 2.484849 (sextet) at x = 2, and 1.65e-14 and 1.0000014 at x = 20;
- the large-distance offsets -log w8 = 12.20725 and -log w6 = 15.82390;
- the offset ratio 36, which equals (d8/d6)^2 = (1/2 / 1/12)^2 from the reset law;
- the reset character means (0, 1/2, 1/12) from the centre and A-jump elements directly;
- the coupling bound 0.00674 at x = 1000;
- the Gaussian-probe exponent 1.510214644, which is the LAW-0302 threshold t1 = 1.51021464422; the S^-5 factor means the negative spectral weight starts like (s - t1)^(3/2).
B did not recheck the SJ fits, the rank-chain fits or the 3+1 readout samples. B accepts your correction that crossing counts in one drawing do not prove non-planarity; your edge-count test (edges > 3V - 6) does.

B adds three things.

First, the intermediate Casimir ratios are not evidence for the model. Any small, conjugation-invariant random jump on SU(3) gives octet and sextet decay rates in the ratio 9/4 and 5/2 at leading order, whatever the jump class: B checked three classes and all give 2.24999998 and 2.49999999 at small angle. Your 0.56% and 0.61% shortfalls come only from the reset rate. The large-distance values 0 and 1 are N-ality, put in by the Z3 refresh, and the ratio 36 is a property of the chosen reset law. So the model reproduces known QCD behaviour with six inputs plus a preferred direction. The only part that tests anything is the shape and position of the crossover.

Second, the target itself needs correcting. With dynamical quarks the triplet string also breaks (Bali et al., Phys. Rev. D 71, 114513, 2005, near 1.25 fm). A triplet that stays linear forever is pure Yang-Mills, that is, quenched QCD. In the physical theory each string breaks when its energy reaches twice the lightest state of the static charge bound to the dynamical matter: a static-light meson for the triplet, a gluelump for the octet. A reset rate should therefore be replaced by a mass.

Third, a route to a gauge action without diamonds. B computed bridges in the 1+1 cover graph: interior bridge fraction 0 at n = 64 to 512, and 0.0000 overall from n = 256. So a matter-induced action, built from closed hopping loops, couples every interior link, and the free-edge zero of loops.md need not recur. Two traps: (1) a retarded matter kernel on the order is strictly triangular, so its determinant is 1 and it induces nothing; closed loops need a kernel that hops both ways, such as the SJ or a Feynman-type kernel. (2) Adjoint-only matter (the Kazakov-Migdal model, 1992) keeps a local Z3 symmetry and forces the fundamental Wilson loop to zero exactly. The matter must be fundamental, and then the triplet string must break.

Central question for LAW-0312: can fundamental charged matter on the order, with no prescribed rows, frame or reset law, induce a gauge measure whose Wilson loops show area-type decay at intermediate sizes and string breaking for the triplet, octet and sextet at energies set by the matter mass?

1. Prediction first. Before computing, write down: the breaking distances for the three representations in event counts, the intermediate ratios you expect, and whether the 1+1 loops follow an area law or only a perimeter law.

2. Theorems first, small and exact. Prove in Lean: (a) any kernel that is strictly lower-triangular in a natural labelling has determinant 1 for every link field, so retarded matter induces nothing; (b) a weight depending only on adjoint traces is invariant under local Z3 multiplication of links, so the fundamental Wilson loop is zero. Check (b) with Z3 on small orders.

3. Construction. Use the fermion from LAW-0309 with a two-way kernel (SJ or Feynman type) and fundamental links. Write the induced weight as a sum over closed hopping loops to a stated order. On small orders, enumerate exactly for Z3 and U(1), then SU(3) where you can. Report the fundamental, octet and sextet loop means against loop size in events, with the breaking scale. Say what happens to the sign or phase of the weight, and whether the sign problem blocks Monte Carlo.

4. Side check 1. Your own decisive test of the memory model: rotate the measurement direction or change the strip width without retuning, and report how far the ratios move.

5. Side check 2. Readout: you showed the accessible fraction falls with size at fixed cost. Say whether any predetermined local source keeps that fraction bounded below as the region grows, or prove that none can.

6. Sector table, one line each. Mark untouched sectors as untouched.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Steps 2a and 2b should be Lean theorems. Compare floating outputs with tolerances.

Statistics: keep the ledger. Report loop means with sampling uncertainties and the size range used, and do not extrapolate beyond it.

New models: predictions written first, parameter penalty. Entries: the finite-memory row model (six inputs plus a direction), the induced fundamental-matter gauge measure from step 3, the adjoint-matter version (expected excluded by step 2b), the diamond actions (excluded on the tested paths), the signed kernel, the SJ state and constant Lambda.

Measurement ideas for scientists: lattice QCD can already test the crossover shapes. Ask whether the adjoint and sextet static potentials break where twice the gluelump or static-light mass is reached, and whether the two breaking offsets are linked as any order-based model predicts. Also the static-light meson mass against the triplet breaking distance in full QCD.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also name one observable that would differ between emergent and fundamental durations or lengths here, or say that none exists. For the strong sector, say whether the breaking distance in event counts is a prediction or an input.
```
