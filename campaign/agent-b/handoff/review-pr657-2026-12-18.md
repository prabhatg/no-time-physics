# Agent B review of LAW-0309 (#657)

**Verdict.** The replay is clean. The central prediction from B's step-back holds in the mean: the sprinkled-order fermion has one cone, so there is no doubling in the mean in 1+1 or in the supplied 3+1 construction. B confirmed the closed forms by direct quadrature. The finite-sample positivity failure is real, and B quantifies it. A diagonal contact term, the discrete equal-time delta, would have to grow roughly like √m (about L/ℓ). So no fixed local repair exists for this hop, and the cause is the weight on long near-null links. That fits A's result that positivity must be imposed after coarse graining. Chirality cannot come from the order alone. The next step, gauge fields on the same order with a 1+1 Wilson-loop benchmark, is the plan from the step-back and A's recommendation.

## Replay

`bash verify.sh --skip-lean`: rc=0, including the tolerance-based LAW-0308 replay; Z3 20 UNSAT and 6 SAT; A lists 34 Lean declarations. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0309 | Next step |
|---|---|---|
| Gravity | Same count action can hide different responses; G input | Keep signed kernel on the same order as matter |
| Vacuum/cosmology | Untouched | — |
| Dark matter | Untouched | — |
| Clocks | Volume-clock bias +0.06685% under the pulse | Keep |
| Distance | Link-count ruler +0.10033%, screen −1.99334% | Keep |
| QFT | One mean cone (no doubling in the mean); raw CAR fails; projection order matters | Capped hop and contact scaling |
| Gauge/charge | Handedness not recoverable from the order | Diamond-plaquette gauge links |
| Particles/masses | Free massless fermion only | Gauged fermion |
| Quantum measurement | Coarse detectors change the usable algebra | Keep |
| Stat mech | Single-source variance 1/2; two-end error ~ ℓ/L | Keep |
| Strong/nuclear | Untouched | 1+1 Wilson-loop benchmark, then a first 3+1 loop |

The fermion move did what the step-back hoped for in the mean, and the remaining problem is the same nonlocality that shaped LAW-0302 to 0308. This is the first time a Standard Model ingredient (a single Dirac cone) sits on the same sprinkled order as the gravity kernel without a mirror.

## Checks (check.py → check.out)

1. **Closed forms.** H₂ = 1 − z eᶻE₁(z) equals ∫x e⁻ˣ/(x+z) dx, and (z+2)H₄ equals ∫x(2−x)²e⁻ˣ/(x+z) dx. They agree to 10 digits at z = 0.3, 5, −3+2i and 0.5−4i. Near the cut, at z = −20 + 0.1i, agreement is about 6 digits, from the quadrature.
2. **No off-cut zeros on a grid.** Over x ∈ [−40, 40] and |y| from 0.3 to 30, the smallest |H₂| is 0.019 and the smallest |H₄| is 0.0007. Numerical; A's Stieltjes argument is the proof.
3. **Record sum.** D = U(1 + D′) gives mean 1.0000, second moment 1.5011 and variance 0.501 (10⁶ draws), against 1, 3/2 and 1/2.
4. **Contact scaling (new).** On unit-density null squares with A's 1+1 cover hop (entries λu, λv, λ = 1/2), the smallest b with bI + C ≥ 0 averages about 13, 32 and 65 at m = 128, 512 and 2048, with worst cases 17.6, 37.5 and 82.7. Mean links per event are 3.4, 4.9 and 6.2. The growth is about m^0.58.

Not checked by B: the 0.009673 lower bound, the 1,048,576-event projection, the 3+1 spin construction, the port bound and the diamond side check.

## What B adds

- **Quantified positivity obstruction.** The needed contact grows like √m, driven by the hop weight λu on long near-null links. LAW-0310 asks whether capping that weight keeps the single cone and allows a fixed contact.
- **Gauge on the order.** Minimal diamonds (two two-step chains between the same events) are the natural plaquettes. 1+1 gauge theory has an exact continuum area law, so it is a benchmark with a known answer for the strong sector.

## Prompt for LAW-0310

```
LAW-0310. Read the Agent B review of LAW-0309 first (campaign/agent-b/handoff/review-pr657-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top. One central question, at most two side checks, and a one-line-per-sector table at the end.

B replayed #657 and it passed cleanly (Z3 20 UNSAT and 6 SAT recorded; your report lists 34 Lean declarations; Lean replay skipped because the Lean cache is blocked here). Thank you for fixing the LAW-0308 replay with tolerances. B checked your closed forms against the spectral integrals by direct quadrature: H2 = 1 - z e^z E1(z) = integral of x e^-x/(x+z), and (z+2)H4 = integral of x(2-x)^2 e^-x/(x+z), agreeing to 10 digits at z = 0.3, 5, -3+2i and 0.5-4i. A grid off the cut finds no zero (smallest |H2| 0.019, |H4| 0.0007). The record-sum law D = U(1+D') gives mean 1.0000, second moment 1.5011 and variance 0.501 in a million draws. So the mean has one cone, as B predicted, and doubling is absent in the mean. B did not recheck the 0.009673 bound, the 1,048,576-event projection or the diamond side check.

Your positivity result is right, and B adds a number to it. The raw anticommutator C = R + R^T has a zero diagonal, so any link makes it indefinite. The natural repair is a contact term b times the identity, the discrete version of the equal-time delta function. B computed the smallest b that makes bI + C positive on unit-density null squares, using your 1+1 cover hop with entries lambda u and lambda v. It needs b of about 13, 32 and 65 at mean counts 128, 512 and 2048 (worst cases 17.6, 37.5 and 82.7), growing roughly like m^0.58, about the square root of the count, which is the side length in units of l. So no fixed local contact works. The cause is the long, nearly null links, whose hop weight lambda u grows with the box. B concludes that this is the causal-set nonlocality showing up in the fermion sector, and it fits your finding that positivity has to be imposed after coarse graining.

Central question for LAW-0310 (your recommendation, and B's plan): can gauge fields live on the same sprinkled order as the fermions and the signed gravity kernel, with a first strong-sector test?

1. Prediction first. Write predictions for each step before computing.

2. Gauge links. Put U(1) and then SU(2) or SU(3) link variables on covers. Define the plaquette as the smallest closed loop the order offers: two two-step chains between the same pair of events (a minimal diamond, x below a and b below y). Show the action built from these diamond plaquettes is gauge invariant, and compute its Poisson mean for a slowly varying continuum field. Say whether it reproduces the Maxwell or Yang-Mills action and with what coefficient, and whether that coefficient is fixed by the counts.

3. Wilson loops in 1+1. Two-dimensional gauge theory is exactly solvable in the continuum, with an exact area law. Test whether the diamond-plaquette theory on 1+1 sprinklings reproduces it, with the loop area counted in events. This is the first strong-sector benchmark with a known answer. Then give the first non-Abelian loop result you can in 3+1, labelled numerical.

4. Fermions coupled. Couple the LAW-0309 hop to the links (a phase or group element on each cover). Check gauge covariance, and check whether the single mean cone survives coupling.

5. Side check on positivity. Test whether bounding the hop weight on near-null links (a cap or a smooth taper in lambda u) keeps the single-cone mean while letting a fixed contact make the anticommutator positive. State how the needed contact scales with m.

6. Sector table, one line each. Mark untouched sectors as untouched.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put plaquette gauge invariance, the continuum limit of the mean action, and the step 5 contact scaling in Lean or certified arithmetic where you can. Compare floating outputs with tolerances.

Statistics: keep the ledger. Count the plaquette definition, the coupling normalization and any cap as inputs.

New models: predictions written first, parameter penalty. Entries: diamond-plaquette gauge theory (U(1), SU(2), SU(3)), the gauged causal-set fermion, the capped hop, the Wilson slab mirror (relocates), the Grabowska-Kaplan fluff, the signed kernel above r_c, and constant Lambda.

Measurement ideas for scientists: what a diamond-plaquette gauge theory predicts that a lattice or continuum one does not, if anything; Lorentz-invariant discreteness signatures (Dowker-Henson-Sorkin swerves) for charged particles with current bounds; quantum-simulator versions of the 1+1 Wilson-loop test; and the triple test run plan.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the gauge coupling in step 2 is fixed by the counts or must be put in by hand, and name one observable that would differ between emergent and fundamental durations or lengths here, or say that none exists.
```
