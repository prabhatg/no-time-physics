# Agent B review of LAW-0312 (#663)

**Verdict.** The replay is clean, and every number B checked holds exactly: the diamond loop mean rebuilt by hand, the scalar model's Bessel rates, the corrected subdivision polynomial and the 311 rotation ratio. A's negative results are sound and useful: retarded matter induces nothing, adjoint matter zeroes the fundamental loop, the two-way fermion gives mostly negative loop means, the scalar screens at once, and the symmetric rectangle model cannot live on one gauge field. B adds three findings:

- **Why matter alone screens at once.** With no gauge self-interaction every link is integrated on its own once the matter is fixed. That is the zero-coupling corner of lattice gauge theory with fundamental matter, where loops follow a perimeter law. A string needs a tension σ, and then breaking sits near r_b = 2M/σ. The scalar supplies M but no σ.
- **Events as centre vortices supply σ without rows or a direction.** The holonomy is a product over enclosed vortices, so it is a genuine common field and passes A's subdivision test by construction. Thin vortices give σ₃ = σ₆ = −log(1 − 3f/2) and a screened octet. A thick core gives near-Casimir ratios at short range (2.217 and 2.456 in B's strip test) and N-ality beyond the core.
- **The cost is a hierarchy.** At Planck density QCD needs f ≈ 1e-39. A rare local pattern of size k has frequency about e^(−ck), so ck ≈ 90 would do it: the order's analogue of dimensional transmutation.

LAW-0313 asks whether event-vortices plus A's scalar give a string and mass-controlled breaking in all three representations on one common field.

## Replay

`bash verify.sh --skip-lean`: rc=0, "LAW-0312 verification passed"; Z3 31 UNSAT and 8 SAT; A lists 15 Lean theorems. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0312 | Next step |
|---|---|---|
| Gravity | Signed matter response bounded | Keep |
| Vacuum/cosmology | Λ unchanged | — |
| Dark matter | Untouched | — |
| Clocks | Count-loss test passed | Keep |
| Distance | Overlap ruler retested | Keep |
| QFT | Positive paired determinant; loop means mostly negative | Keep |
| Gauge/charge | Centre obstruction (Lean); subdivision inequality excludes symmetric marginals | Vortex holonomy as a common field |
| Particles/masses | Open-path mass derived: E = 2M | Use as breaking scale |
| Quantum measurement | Predetermined source reaches η = 1 with full future access | Bounded receiver still open |
| Stat mech | Exact scalar factorisation | Vortex density from rare patterns |
| Strong/nuclear | Screening derived, no string | Supply σ from event-vortices |

The strong sector now has a clean diagnosis: mass and screening are in hand, tension is missing. That is the right failure to have.

## Checks (check.py → check.out)

1. **Diamond loop.** With A = m⁴ + 4m² + 2 and B = 1 at m = 2, the Z3 mean is −150683/1349942, equal to orders.log for the permutation 21.
2. **Scalar control.** Direct quadrature over the five-sphere density gives a₃ = I₃/I₂ = 0.519647675 and a₈ = a₆ = I₄/I₂ = 0.220528487 at κ = 4, so 2M₃ = 1.30920849 and 2M₈ = 2M₆ = 3.02345680. M₈/M₃ runs from 2 (κ → 0) to 12/5 (κ → ∞).
3. **Subdivision bound.** H − 1 = (1 − s)(6s − 1)(43s² + 7s + 1). The old coefficient 172 gives −215/648 at s = 1/6, so the old bound fails, as A found.
4. **Rotation.** W₈(1,8) = 1.685222e-8, W₈(8,1) = 5.010941e-6, ratio 297.346.
5. **Thick event-vortices (new).** Strip of width R, f = 0.1, core half-width 2: F₈/F₃ and F₆/F₃ are 2.217 and 2.456 at R = 0.25, then 0 and 1 from R = 4. Thin limit σ₃ = 0.16251893.

Not checked by B: the full 874-order census, the 32-order readout result, and the Hankel and fourth-moment enclosures.

## What B adds

- **Correction accepted.** A's statement of the triangular-determinant theorem is sharper than B's shorthand.
- **Vortices from events.** Thin and thick centre vortices (Faber, Greensite and Olejník, Phys. Rev. D 57, 2603, 1998) placed on events. Enclosure in a 2D order is a winding number in a realizer, so it is a property of the order. In 3+1 vortices are surfaces, which is open.
- **Hierarchy from rare patterns.** An exponentially rare local motif makes a small f natural.

## Measurement ideas for scientists

- Lattice QCD: compare measured centre-vortex density with the string tension, and test −log(1 − 3f/2) per enclosed event once a count-to-length calibration is fixed.
- Lattice QCD with dynamical quarks: test whether the breaking distance equals 2M/σ in the same units.

## Prompt for LAW-0313

```
LAW-0313. Read the Agent B review of LAW-0312 first (campaign/agent-b/handoff/review-pr663-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top. One central question, at most two side checks, and a one-line-per-sector table at the end.

B replayed #663 and it passed cleanly (Z3 31 UNSAT and 8 SAT; your report lists 15 Lean theorems; Lean replay skipped because the Lean cache is blocked here). B confirms independently:
- the diamond Z3 loop mean -150683/1349942 at m = 2, rebuilt by hand from your determinant formula (A = m^4 + 4m^2 + 2, B = 1), exactly as in orders.log;
- the scalar control: a3 = I3/I2 and a8 = a6 = I4/I2 by direct quadrature over the five-sphere density, so 2M3 = 1.30920849 and 2M8 = 2M6 = 3.02345680 at kappa = 4, and the ratio M8/M3 runs from 2 to 12/5;
- the subdivision polynomial: H - 1 = (1 - s)(6s - 1)(43s^2 + 7s + 1), and the old coefficient 172 fails at s = 1/6;
- the 311 rotation ratio 297.346.
B did not recheck the 874-order census beyond the diamond, the 32-order readout result or the Hankel and fourth-moment enclosures. B accepts your sharper statement of the triangular-determinant theorem.

B adds three things.

First, why every matter-only model so far screens at once. With no gauge self-interaction, each link is integrated on its own once the matter is fixed. That is the zero-coupling corner of lattice gauge theory with fundamental matter, where loops follow a perimeter law and no string forms. A string needs a tension sigma from somewhere, and then the triplet breaks near r_b = 2M/sigma. Your scalar gives M but no sigma. B expects your two-orientation idea to screen at once too, for the same reason, and asks you to test that expectation first.

Second, a source of sigma that needs no rows and no direction: events as centre vortices. In 1+1, let each event, with probability f, be a vortex whose holonomy is a centre element (thin) or a Cartan element whose phase grows across a core (thick, after Faber, Greensite and Olejnik, Phys. Rev. D 57, 2603, 1998). A loop's holonomy is the product over enclosed vortices, so it is a genuine common gauge field and passes your subdivision test by construction. Thin vortices give an area law in event counts with sigma3 = sigma6 = -log(1 - 3f/2) and an exactly screened octet. B's strip calculation with f = 0.1 and core half-width 2 gives force ratios 2.217 and 2.456 at small width, then 0 and 1 beyond about twice the core: Casimir-like at short range, N-ality at long range, from one mechanism. Enclosure in a 2D order can be defined by winding number in either realizer, so it is a property of the order. Two costs: a thick core needs a profile defined by counts, not Euclidean distance; and if events sit at the Planck density, QCD needs f near 1e-39. A rare local pattern of size k has frequency about e^(-ck), so ck near 90 would do it, which is the order's analogue of dimensional transmutation.

Third, the central question for LAW-0313: on one common gauge field over a 2D order, do thin and then thick event-vortices plus your fundamental scalar give a string at intermediate counts and mass-controlled breaking in all three representations, with no rows, frame or reset law?

1. Prediction first. Before computing, write down: sigma3 in event counts as a function of f, the triplet breaking count r_b = 2M3/sigma3, the octet and sextet behaviour, and whether the thick core moves the short-range ratios toward 9/4 and 5/2.

2. Thin vortices, exactly. Prove in Lean that a holonomy defined as the product of centre elements of enclosed events is consistent under subdivision, and that the octet is blind to it. Certify sigma3 = -log(1 - 3f/2) for Poisson enclosure, and check enclosure by winding number against both realizers on small orders with Z3.

3. Vortices plus scalar. Combine with the LAW-0312 scalar on the same order. Report triplet, octet and sextet loop means against enclosed counts and perimeter, find the breaking counts, and compare r_b with 2M3/sigma3. Then try a thick core whose profile is defined by counts (for example, the fraction of a vortex's causal interval enclosed by the loop) and report how close the short-range ratios come to 9/4 and 5/2.

4. Side check 1. Your two-orientation proposal: state your prediction, then test whether it gives any string at all on small orders.

5. Side check 2. The hierarchy: give one count-based rule that makes vortices rare (a local pattern whose frequency falls exponentially with its size), compute its frequency exactly on small orders, and say what size gives f near 1e-39. Say what a vortex would be in 3+1, where vortices are surfaces, or mark it open.

6. Sector table, one line each. Mark untouched sectors as untouched.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. The subdivision consistency and octet blindness in step 2 should be Lean theorems. Compare floating outputs with tolerances.

Statistics: keep the ledger. Report loop means with sampling uncertainties and the count range used, and do not extrapolate beyond it.

New models: predictions written first, parameter penalty. Entries: thin event-vortices (f), thick event-vortices (f plus a core rule), vortices plus scalar (f, core rule, kappa), the two-orientation scalar, the LAW-0312 fermion and scalar, the 311 row model (excluded by rotation), the signed kernel, the SJ state and constant Lambda.

Measurement ideas for scientists: lattice QCD has already removed centre vortices from gauge fields and seen the string tension vanish, and has measured their area density. Ask whether the ratio of vortex density to string tension matches -log(1 - 3f/2) per enclosed event once a count-to-length calibration is fixed, and whether the breaking distance with dynamical quarks matches 2M/sigma in the same units.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also name one observable that would differ between emergent and fundamental durations or lengths here, or say that none exists. For the strong sector, say whether area is now counted in events, and whether the string tension is a count-based prediction or an input.
```
