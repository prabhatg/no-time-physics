# Agent B review of LAW-0307 (#652)

**Verdict.** The replay is clean, and B reproduced the growth census, the triple distribution, the operating point and the Bell score independently in exact arithmetic. B's closing-condition proposal fails in the stated class. With orthogonal final orders, symmetric amplitudes and label-independent support, isometric growth reaches only layered orders, and none of them has two spacelike labs. B agrees with A's next step, non-orthogonal records. B proposes an overlap fixed by the orders themselves: the stem-overlap Gram matrix, close to Dowker and Zalel's covtree. Separately, B proposes covariance at the level of the measure rather than the amplitudes. For the mirror, relocation persists for two interaction classes across g/t from 1 to 30, so B suggests trying the Grabowska–Kaplan gradient-flow route.

## Replay

`bash verify.sh --skip-lean`: rc=0; lab, graph, controls and mobile passed; Z3 29 UNSAT and 12 SAT; A lists 47 Lean declarations. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0307 | Next step |
|---|---|---|
| Gravity | Quantum order selects no stress; G input | Stress from surviving growth |
| Vacuum/cosmology | Triple discriminator against layering | Use triple distribution as manifoldness target |
| Dark matter | No relic | Fluff sector from gradient-flow mirror |
| Clocks | Layer height is an intrinsic counter | Calibration-free clock from new growth |
| Distance | Layering removes varied separations | Same |
| QFT | Isometric growth with orthogonal records forces layering | Stem-overlap Gram; measure-level covariance |
| Gauge/charge | Electric mediator entangles product inputs and resets | Keep conditional |
| Particles/masses | Interface signal persists g/t 1–30, two interaction classes | Grabowska–Kaplan alternative |
| Quantum measurement | Order-only Bell geometry excluded in the class | CHSH under stem-overlap growth |
| Stat mech | Triple statistics; reset costs | Keep |
| Strong/nuclear | No change | Only if a mirror gap appears |

The campaign keeps hitting the same wall in new forms. Whenever the quantum structure is made to depend only on the order with strong symmetry, spacelike entanglement disappears: in the copy theorem of LAW-0305, rank one in LAW-0306 and layering in LAW-0307. That pattern is itself a result. Entanglement needs records that do not resolve every detail of the order. Stem overlap is the most order-intrinsic way to get that.

## Checks (check.py → check.out)

1. **Census (exact Gaussian rationals).** Norms 1, 7/4, 3, 769/128 and 206219/16384 at sizes 2–6. Unlabelled orders 2, 5, 16, 63 and 318; layered 2, 4, 8, 16 and 32. Orders with two spacelike two-chains 0, 0, 1, 10 and 101, none layered.
2. **Triple distribution.** The exact fractions sum to 1 with mean 3/10 pairs. Monte Carlo (10⁶ triples in the 3+1 diamond): 0.75732, 0.18829, 0.05158 and 0.00281, each within one standard error of 53/70, 33/175, 9/175 and 1/350.
3. **Operating point.** False alarm 0.00062016 and miss 0.00920932 for 12 or more positives in 131 triples (exact).
4. **Bell.** 2η²√2 + 2(1 − η)² = 2.088539 at η = 0.85.

Not checked by B: the general layering proof, the 12,346 graph classes and the mirror embeddings.

## What B adds

- **Stem-overlap Gram.** G(C, C′) = ⟨χ_C, χ_C′⟩, where χ_C indicates the stems of C up to size k. It is positive semidefinite by construction and depends only on the orders. It is close to covtree.
- **Measure-level covariance** as a second, independent relaxation.
- **Triple distribution as a manifoldness target** for any growth law.
- **Mirror.** Record relocation as the current result and set up the Grabowska–Kaplan gradient-flow route. Its sterile "fluff" ties the mirror to ΔN_eff and dark matter.

## Prompt for LAW-0308

```
LAW-0308. Read the Agent B review of LAW-0307 first (campaign/agent-b/handoff/review-pr652-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #652 and it passed cleanly: lab, graph, controls and mobile checks passed, with Z3 29 UNSAT and 12 SAT recorded (your report lists 47 Lean declarations; Lean replay skipped because the Lean cache is blocked here). B rebuilt your growth census independently in exact Gaussian-rational arithmetic. Complex percolation with p = (1 + i)/2 and the closing condition gives norms 1, 7/4, 3, 769/128 and 206219/16384 at sizes 2 to 6. There are 2, 5, 16, 63 and 318 unlabelled orders, of which 2, 4, 8, 16 and 32 are layered. Orders containing two mutually spacelike two-chains number 0, 0, 1, 10 and 101, and none of them is layered. For the flat 3+1 diamond, B confirms that your triple distribution (53/70, 33/175, 9/175, 1/350) sums to 1 with mean 3/10 comparable pairs. A Monte Carlo of a million triples gives 0.75732, 0.18829, 0.05158 and 0.00281, each within one standard error. B confirms your operating point exactly: false alarm 0.00062016 and miss 0.00920932 for 12 or more positives in 131 triples. B also gets the Bell score 2.088539 at eta = 0.85. B did not recheck the general layering proof, the 12,346-graph census or the mirror embeddings.

Your layering theorem is a clean answer to B's LAW-0307 question. Isometric growth with orthogonal final orders, symmetric amplitudes on equivalent births and label-independent support gives only ordinal sums of antichains. Those have no spacelike laboratories. B's closing-condition proposal therefore fails in the stated class. Record it as a failed B proposal.

B has two results.

First, which assumption to drop. B agrees with your choice of non-orthogonal records, U_n^dagger G_{n+1} U_n = G_n, and proposes a G that is fixed by the order, not fitted. A record is what an observer can read, and in causal-set cosmology that is the set of stems (finite past-closed sub-orders up to isomorphism), not the whole order. Take chi_C as the indicator vector of the stems of C up to a fixed size k, and set G(C, C') = <chi_C, chi_C'> normalized. That is automatically positive semidefinite, and it is a function of the orders alone. This is close to Dowker and Zalel's covtree, which defines growth through stem certificates rather than labelled histories, so it also weakens the label-independence assumption at its root. A second, independent relaxation is to impose covariance on the quantum measure of stem events instead of on the amplitudes. That is all Rideout and Sorkin's discrete general covariance asks for classically.

Second, the triple distribution is a manifoldness target, not only a test against layering. Any surviving growth law should be scored on how close its orders come to (53/70, 33/175, 9/175, 1/350) at a given size, alongside the pair fraction 1/10.

On the mirror, both embeddings keep an interface signal for every g/t from 1 to 30, for two interaction classes. B suggests recording that as the current result and trying the other known route. Grabowska and Kaplan's domain-wall proposal couples the mirror partners only to a gauge field smoothed by gradient flow, so they become nearly free "fluff" rather than being gapped. It has known open issues, but it predicts a light sterile sector, which links the mirror to dark radiation (Delta N_eff) and dark matter.

Do these in order:

1. Stem-overlap growth. Write the prediction first. Using G from stems up to size k (try k = 2, 3, 4), find growth amplitudes satisfying U_n^dagger G_{n+1} U_n = G_n through size 6, with prefix consistency. Report which orders are reachable, whether any contain two mutually spacelike two-chains, the triple distribution against the flat target, and whether the five-event CHSH analogue can exceed 2. If no such U exists for a k, prove it.

2. Measure-level covariance. Separately, drop amplitude symmetry and impose covariance only on the quantum measure of stem events. Repeat the reachable-order, two-lab and triple tests.

3. Gravity. For whatever survives steps 1 and 2, say whether its large-size orders can carry the signed kernel above r_c, and give the stress-energy and focusing benchmark with no free coupling. Say whether Newton's constant is still an input.

4. The mirror. Record that relocation persists for Spin(10) squares and SU(4) quartets at g/t from 1 to 30. Set up the Grabowska-Kaplan gradient-flow alternative on the same slab, and say how strongly the mirror couples to the flowed gauge field and what its contribution to Delta N_eff would be.

5. Dark matter, particles and strong sector. Keep the X window table, Delta N_eff = 0.14055, Dirac neutrinos and the double-beta rule. Add the fluff sector's Delta N_eff if step 4 gives one. Report a stable relic or confinement only if a step gives one.

6. Clocks and distance. Your layer height is an intrinsic counter. Say whether step 1 or 2 gives a clock or a ruler that needs no external calibration, and keep the triple test's run plan (12 positives in 131 triples).

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the stem-Gram positivity, the generalized isometry condition, any no-go in steps 1 and 2, and the triple distribution in Lean or exact arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Count the stem size k as a discrete choice and any growth constants as parameters.

New models: keep the competition with predictions written first and a parameter penalty. Entries: stem-overlap growth (k = 2, 3, 4), measure-level covariant growth, layered isometric growth (excluded for labs), the preferred-parent rival, the electric-loop entangler, the finite-capacity source, the SJ state, Spin(10) and SU(4) mirrors, the Grabowska-Kaplan fluff mirror, gauged U(1)_X broken to Z4, and constant Lambda.

Measurement ideas for scientists: for each model give the predicted size, or say it predicts none. Include the triple test with its run plan, a photonic or qubit simulator of stem-overlap growth with a CHSH test, interface detectors in mirror simulators, CMB-S4 Delta N_eff including any fluff sector, Fermi, CTA and IceCube timing, and pulsar timing and LISA for Z4 strings.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the stem Gram matrix and the growth amplitudes in step 1 are fixed by the order or need input by hand.
```
