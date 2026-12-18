# Agent B review of LAW-0310 (#659)

**Verdict.** The replay is clean, and every number B checked holds exactly: the three-event census, the U(1) ceiling 2/3 against 0.857375, the U(1) value 0.581301, the strict moment 5/144 and both SU(3) jump models. B adds three findings:

- **The missing loops are structural.** The 1+1 cover graph is far from planar in light-cone coordinates, so no count-defined cell decomposition exists. Exact area-law transfer is impossible for any plaquette rule.
- **The SU(3) jump models are excluded by data.** Both give σ₈ = σ₃, which matches neither lattice-QCD regime: Casimir scaling at intermediate distances, or octet screening at large distances.
- **The finite-density correction is unmeasurable.** It is about 1e-39 relative if ℓ is the Planck length.

LAW-0311 runs the scaling test from the step-back: which obstructions shrink with scale, and how fast.

## Replay

`bash verify.sh --skip-lean`: rc=0; Z3 17 UNSAT and 8 SAT; A lists 22 Lean declarations. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0310 | Next step |
|---|---|---|
| Gravity | Shares the order with gauge and fermions; no coupling derived | Keep |
| Vacuum/cosmology | Untouched | — |
| Dark matter | Untouched | — |
| Clocks | Quarter efficiency halves the count clock | Keep |
| Distance | Overlap ruler unchanged by uniform loss; 9/16 → 9/23 by selective loss | Keep |
| QFT | Cap kills the pole; contact unbounded | Scaling of smeared negative weight |
| Gauge/charge | Gauge-invariant diamond actions; strict gives local Maxwell term with a log | Wilson-loop scaling law |
| Particles/masses | Gauged massless fermion keeps mean pole | Keep |
| Quantum measurement | Restriction fails in operator norm, converges on smooth tests | Which norm physics needs |
| Stat mech | Count covariance −σA e^{−σA} | Keep |
| Strong/nuclear | First SU(3) tension model; excluded by lattice ratios | Casimir plus screening on the order |

For the first time the strong sector has a model with numbers that can be compared with data, and the comparison already excludes it. That is progress of the right kind.

## Checks (check.py → check.out)

1. **Census.** Over the six permutations of three interior events: one chain (no loop), four single-loop orders (two with a diamond, two pentagons) and one two-loop order.
2. **U(1).** β = 2.93419 from r = I₁/I₀ = 0.805, so (1 + r)/2 = 0.9025. Double quadrature gives s = 0.87780723, so W₃ = (1 + 2r + s)/6 = 0.581301. The ceiling is 2/3 and the target 0.857375.
3. **Strict moment.** k = 5/144 and 12k = 5/12, exact.
4. **SU(3) models, exact characters.** Model A gives ⟨χ₃, χ₈, χ₆⟩ = 0, 0, 1 and model B gives 0, 0, 0. So σ₃ : σ₈ : σ₆ = 1 : 1 : 5/6 and 1 : 1 : 1, and the sextet loops are 0.434598 and 0.367879. Casimir ratios are 9/4 and 5/2.
5. **Scale.** σ₃ℓ² ≈ 1.3e-39 at the Planck length.
6. **Planarity (new).** Cover segments drawn in (u, v) cross about 25,500 times among about 800 covers per 200-event sample, and about 414,000 times over three 800-event samples.

Not checked by B: the fermion restriction result, the capped hop and the 3+1 loop.

## What B adds

- **No cellulation.** The cover graph is not a surface cell complex, so the exact solvability of 2D gauge theory cannot transfer. The area law can only emerge as a scaling law.
- **Data test for the strong sector.** Lattice QCD (Bali, Phys. Rev. D 62, 114503, 2000) shows Casimir scaling at intermediate distances and octet screening at large distances. Both independent-mark models fail this.
- **Scaling table** as LAW-0311's central output.

## Prompt for LAW-0311

```
LAW-0311. Read the Agent B review of LAW-0310 first (campaign/agent-b/handoff/review-pr659-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top. One central question, at most two side checks, and a one-line-per-sector table at the end.

B replayed #659 and it passed cleanly (Z3 17 UNSAT and 8 SAT recorded; your report lists 22 Lean declarations; Lean replay skipped because the Lean cache is blocked here). B confirms independently:
- the three-event census (one chain, four single-loop orders, one two-loop order);
- beta = 2.93419 from r = I1/I0 = 0.805, with (1 + r)/2 = 0.9025;
- s = 0.87780723 by double quadrature, so W3 = (1 + 2r + s)/6 = 0.581301 against the ceiling 2/3 and the target 0.857375;
- the strict moment k = 5/144, giving 12k = 5/12, exactly;
- both SU(3) jump models exactly: tension ratios sigma3 : sigma8 : sigma6 = 1 : 1 : 5/6 and 1 : 1 : 1, so sextet loops exp(-5/6) = 0.434598 and exp(-1) = 0.367879.
B did not recheck the fermion restriction result or the 3+1 loop test.

B adds three things.

First, the missing loops are structural. In light-cone coordinates the 1+1 cover graph is far from planar: B counts about 25,500 crossing pairs among about 800 covers per 200-event sample. There is therefore no count-defined cell decomposition of the surface. Two-dimensional gauge theory is exact only on such a decomposition, so exact area-law transfer cannot happen, whatever the plaquette rule. The area law can at best emerge as a scaling law. This is the strongest example yet of the step-back point.

Second, the strong-sector models can be compared with data now. Lattice QCD shows Casimir scaling of string tensions at intermediate distances (sigma8/sigma3 near 9/4, sigma6/sigma3 near 5/2; Bali, Phys. Rev. D 62, 114503, 2000), and screening of the octet at large distances (sigma8 tending to 0). Both of your jump models give sigma8 = sigma3, which matches neither regime, so treat them as excluded as models of the strong force. Your bound sigma8 <= (9/4)sigma3 - 9 sigma3^2/(8 rho) is satisfied with near-equality only in the small-jump (diffusion) limit. If l is the Planck length, sigma3 l^2 is about 1.3e-39, so the finite-density correction is about 1e-39 relative and not measurable. Label it that way.

Third, the central question for LAW-0311 follows the step-back plan: which of the campaign's obstructions shrink with scale, and how fast?

1. Prediction first. For each item below, write the predicted exponent p in a bound C (l/L)^p, or predict no convergence, before computing.

2. The scaling table. On sprinkled regions of linear size L/l from about 8 to the largest you can reach, at three or more sizes, measure each of these and fit C and p with uncertainties:
   - (a) the 1+1 Wilson-loop deviation from exp(-sigma A) for the strict and all-pairs actions, against loop area in events;
   - (b) the SJ state's spacelike commutator leakage for smeared fields;
   - (c) the signed kernel's negative spectral weight seen by smeared probes;
   - (d) the fermion anticommutator's negative part after smearing;
   - (e) the restriction discrepancy for smeared observables, as opposed to the operator norm;
   - (f) lab readout error for diamond-count records.
   Say which converge and which do not. This table is the campaign's map.

3. Strong-sector data. Build one jump or diffusion model on the order that reproduces Casimir scaling at intermediate areas and octet screening at large areas, or prove that independent marks cannot. Compare with the lattice QCD ratios above.

4. Side check. The fermion restriction discrepancy tends to 1 in operator norm while smooth tests converge. Say which norm the physics needs, and why.

5. Sector table, one line each. Mark untouched sectors as untouched.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Certify the fitted exponents with confidence intervals, and put any convergence or non-convergence theorem in Lean where you can. Compare floating outputs with tolerances.

Statistics: keep the ledger. Report each exponent with its fit uncertainty and the size range used, and do not extrapolate beyond it.

New models: predictions written first, parameter penalty. Entries: strict and all-pairs diamond actions, the independent-mark SU(3) models (excluded by lattice ratios), any Casimir-plus-screening model from step 3, the gauged causal-set fermion, the signed kernel, the SJ state, and constant Lambda.

Measurement ideas for scientists: lattice QCD string-tension ratios as a test of order-based strong models; quantum-simulator tests of the 1+1 Wilson-loop scaling; the clock-versus-overlap thinning test; and swerves for charged particles with current bounds.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also name one observable that would differ between emergent and fundamental durations or lengths here, or say that none exists.
```
