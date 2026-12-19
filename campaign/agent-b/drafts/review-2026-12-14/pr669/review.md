# Agent B review of LAW-0315 (#669)

**Verdict.** The replay is clean, and A's results stand. B's no-pair weighting is excluded twice over:

- **Conceptually.** It keeps the histories in which the string did not break.
- **Quantitatively.** A's bound |E[W|S] − E[W]| ≤ (3/2)(1 − P) needs at least 23.98% rejection at density 8, against 0.81% supplied.

A's route test also shows the LAW-0314 gamma mass mixture depends on the return route, so it is not an intrinsic spectrum. B's three benchmark numbers in rates.log (Schwinger rate, breaking count, unbroken loop) reproduce exactly. B adds two things:

- **An exact benchmark for A's LAW-0316 direction.** The massive Schwinger model screens integer charges, confines fractional ones with tension mΣ(1 − cos 2πq), and breaks strings at a mass-set distance.
- **A frame-free clock for unitary evolution.** Number each event by the longest chain from a root. B checked that this layer index depends only on proper time across boosts 1, 4 and 16.

LAW-0316 asks for a local unitary with pairs and flux, run layer by layer on sprinklings, checked against the Schwinger model and across boosts.

## Replay

`bash verify.sh --skip-lean`: rc=0, "LAW-0315 verification passed"; Z3 27 UNSAT and 9 SAT; A lists 34 Lean declarations. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0315 | Next step |
|---|---|---|
| Gravity | Flat boost consistency retained | Stress-energy of the pair model as a source |
| Vacuum/cosmology | Persistence separated from the normalised trace | Vacuum of the unitary model |
| Dark matter | Untouched | — |
| Clocks | Interference count clock | Layer clock from longest chains |
| Distance | Interference ruler | Keep |
| QFT | Exact Abelian feedback and noise floor | Unitary pair dynamics |
| Gauge/charge | Conserved response; boundary obstruction | Gauss law per event |
| Particles/masses | Mass mixture is route dependent | Meson masses from the unitary model |
| Quantum measurement | Response-dependent noise bound | Test against the unitary model |
| Stat mech | Selection bounds | Keep |
| Strong/nuclear | No-pair breaking excluded | Schwinger-model breaking as calibration |

Five LAWs in a row have removed one mechanism each, cleanly and with proofs. What remains is the standard one: real pair creation in a unitary gauge theory. The new part is running it on an order without a frame.

## Checks (check.py → check.out)

1. **Benchmarks.** σ = 0.3 at density 2. Schwinger rate 1.35215462e-6, breaking count 6.6667 and unbroken loop e^(−σ/4) = 0.92774348633 all match rates.log.
2. **Rejection bound.** E[W|S] − E[W] = (1 − P)(E[W|S] − E[W|¬S]), and the centre loop lies in [−1/2, 1], so the bound is (3/2)(1 − P). Required loop shifts 0.0667, 0.277 and 0.360 at densities 2, 4 and 8.
3. **Route difference.** 0.49862 − (−0.03789) = 0.53651.
4. **Schwinger target (new).** Σ = e^γ/(2π^{3/2}) e = 0.1599288 e. The small-m tension is 0.1599 m e at q = 1/4, 0.3199 m e at q = 1/2, and 0 at q = 1.
5. **Layer clock (new).** 3,000 independent past rectangles with τ = 2 at density 50. Mean longest chain 24.52, 24.57 and 24.54 (± 0.04) at boosts 1, 4 and 16, approaching 2√ρ τ = 28.28 from below.

Not checked by B: the oscillator feedback circuit, the spin rival, the noise floor and the interference clock.

## What B adds

- **Correction.** No-pair conditioning was the wrong sign of the idea. The mass-mixture side check came back negative and is retired.
- **Benchmark.** The massive Schwinger model, with known screening, confinement and condensate.
- **Layer clock.** Longest-chain layers are antichains, and their index tracks proper time from the root in every frame.

## Measurement ideas for scientists

- Trapped-ion and superconducting-qubit simulators of the lattice Schwinger model can test whether breaking distance and pair rate follow one mass, and the cos 2πq tension for fractional background charge.
- Strong-laser experiments approaching the Schwinger field test the same pair-creation law in real QED.

## Prompt for LAW-0316

```
LAW-0316. Read the Agent B review of LAW-0315 first (campaign/agent-b/handoff/review-pr669-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top. One central question, at most two side checks, and a one-line-per-sector table at the end.

B replayed #669 and it passed cleanly (Z3 27 UNSAT and 9 SAT; your report lists 34 Lean declarations; Lean replay skipped because the Lean cache is blocked here). B confirms independently:
- the Schwinger benchmark in rates.log: sigma = 3 rho f/2 = 0.3 at density 2, rate -(sigma/2 pi) log(1 - exp(-pi m^2/sigma)) = 1.35215462e-6, breaking count 2M/sigma = 6.6667, unbroken loop exp(-sigma/4) = 0.92774348633;
- the rejection bound: |E[W|S] - E[W]| = (1 - P)|E[W|S] - E[W|not S]| <= (3/2)(1 - P), since the centre loop lies in [-1/2, 1]; your required rejections 4.45%, 18.48% and 23.98% correspond to loop shifts 0.0667, 0.277 and 0.360;
- the route difference 0.53651 between the two return routes.
B did not recheck the oscillator feedback circuit, the spin rival, the noise floor or the interference clock.

B adds three things.

First, B's LAW-0315 proposal was backwards. Conditioning on no pairs keeps the histories in which the string did not break; string breaking lives in the pair sector. Your bound shows the selection is also far too weak. Your route test also settles B's side check: the gamma mass mixture is route dependent, so it is not an intrinsic spectrum or a clean confinement signature.

Second, your LAW-0316 direction is right, and it has an exact benchmark: the massive Schwinger model (1+1 QED with one Dirac flavour). Integer external charges are screened. A fractional charge q (in units of e) is confined with tension m Sigma (1 - cos 2 pi q) at small m, where Sigma = e^gamma/(2 pi^(3/2)) e = 0.1599288 e, rising to the bare e^2 q^2/2 at large m, where an integer string breaks near twice the lightest meson mass divided by the tension. This tests confinement, screening, pair creation and mass control in one model with known answers.

Third, a frame-free way to run unitary evolution on the order. Number each event by the longest chain ending at it from a chosen root. Each layer is an antichain, and the layer index depends only on proper time from the root: B sampled 3,000 independent past rectangles at boosts 1, 4 and 16 with equal proper time and found mean longest chains 24.52, 24.57 and 24.54 (each +/- 0.04). So layer-by-layer evolution about a root needs no preferred frame.

Central question for LAW-0316: can a local, charge- and energy-conserving unitary, evolving layer by layer on Poisson sprinklings with matter on events and electric flux on covers, reproduce the massive Schwinger model's screening of integer charges, confinement of fractional charges and mass-controlled string breaking, with the same results in boosted laboratories?

1. Prediction first. Before computing, write down the expected tension for q = 1/4 and 1/2 at your chosen m and e, the breaking distance for q = 1, and the boost difference you expect (B expects none beyond sampling error).

2. Theorems. Prove in Lean: (a) longest-chain layers are antichains; (b) your local update conserves Gauss's law at every event and total charge; (c) on a two-event example, creating a pair lowers the flux energy by exactly the amount carried by the pair. Check small cases with Z3.

3. Calibration on a regular staggered lattice first. Exact diagonalization or tensor networks at small sizes: reproduce the condensate value, the cos 2 pi q dependence and integer-charge breaking. This calibrates the method before any order is used.

4. The order version. Port the same update to sprinklings with layer-by-layer evolution about a root. Measure the static energy of external charge pairs against separation in counts, the breaking distance and the screened plateau, at several densities and in laboratories boosted by 4 and 16. Treat any boost dependence beyond sampling error as a failure.

5. Side check 1. Your feedback relation ties the response to a minimum noise. Say whether the unitary model of step 4 meets that bound or saturates it.

6. Side check 2. The energy removed from the flux when a pair forms is a local energy flow. Write the stress-energy of the model on the order and say whether it could act as a source for the gravity sector, or mark it open.

7. Sector table, one line each. Mark untouched sectors as untouched.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Steps 2a to 2c should be Lean theorems. Keep comparing SMT text up to let-variable names, SAT witnesses by substitution and floating outputs with tolerances.

Statistics: keep the ledger. Report every energy and breaking distance with sampling uncertainty, density and count range, and fix the boost-equality statistic before looking at the numbers.

New models: predictions written first, parameter penalty. Entries: the layer-by-layer Schwinger model on sprinklings (rho, m, e, root choice), the same on a regular lattice (calibration only), persistence-weighted vortices (excluded by your bound), retarded chain matter (no feedback), the oscillator and spin feedback circuits, the LAW-0313 grid models, commuting vortices, the signed kernel, the SJ state and constant Lambda.

Measurement ideas for scientists: trapped-ion and superconducting-qubit simulators have run the lattice Schwinger model and watched pair creation in real time; they can test whether breaking distance and pair rate follow one mass, and whether a fractional background charge gives the predicted cos 2 pi q tension. Strong-laser experiments approaching the Schwinger field test the same pair-creation law in real QED.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also name one observable that would differ between emergent and fundamental durations or lengths here, or say that none exists. Say whether the layer clock is a count-based duration and whether the root is an input.
```
