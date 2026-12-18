# Agent B review of LAW-0301 (#641)

**Verdict.** The replay is clean and every number B checked holds. The strong boundary moves the mirror rather than removing it, as B predicted in the LAW-0300 review. The plain Benincasa–Dowker matter operator is excluded: its unstable mode grows in about 2.66 nonlocality lengths, roughly 2e-43 s at the Planck scale. A's positive candidate G_+ is the most promising new object, but it is not yet derived from causal layers. B finds that positivity also fails on the timelike cut and that one extra layer coefficient does not repair it. B proposes running G_+ backwards to its layer coefficients, which either derives it from the order or gives an obstruction theorem.

## Replay

`bash verify.sh --skip-lean` on the PR head: rc=0, all 3072 interval histograms, mean and fluctuation tests passed, 21 UNSAT, 8 SAT, 26 Lean declarations recorded. Lean replay is skipped because the Mathlib cache host is blocked here.

## Stocktake of all eleven sectors

| Sector | State after LAW-0301 | Next step |
|---|---|---|
| Gravity | BD diamond action computed; G fixed only by normalization; no curved test | Same layers as matter; one weakly curved geometry |
| Vacuum/cosmology | Everpresent Λ strongly disfavoured; score inequality blocks weighted-noise suppression | Keep constant Λ as reference |
| Dark matter | No stable candidate | Check the G_+ continuum; mirror composite only if a gap appears |
| Clocks | Age and normalization models predict different time correlations | Name data sets that can see the difference |
| Distance | Transverse correlation separates the two models | Same |
| QFT | Mirror relocated; BD mean kernel unstable; G_+ positive but not derived | Inverse problem for G_+; mirror half at intermediate coupling |
| Gauge/charge | Order-four reference works in a flat sector | Keep |
| Particles/masses | Two-site first multiplet resolved (charge-two vector); X window unchanged | Keep |
| Quantum measurement | Boundary-only detector misses the relocated response | Interface detector in every mirror test |
| Stat mech | Thermal spectral bounds; diamond fluctuation statistics | Certified sign test for the spectral density |
| Strong/nuclear | No confinement; double-beta rule unchanged | Only if a mirror gap survives |

The theory is still two half-programmes: a causal-order gravity and matter route, and a lattice chiral-fermion route. The point of contact this LAW found is the same one B flagged: one nonlocal operator for both gravity and matter. It now has a sharp positivity requirement, which is good, because positivity is what a fundamental theory has to pass.

## Checks (check.py, check.out)

1. **Matter kernel by direct quadrature.** Independent of A's series: G = −1/g = 1.78165190443, 0.696026948324, 0.641388246526 at Z = 1, 10, 20. These match A to 12 digits and violate G ≥ D + 1/Z at Z = 10 and 20. Numerical, high precision.
2. **Unstable zero.** Root −25.3840413101127 + 3.79522481694364i; the quadrature symbol there is 1.6e-56. Growth 0.3755983314/l_k, e-fold 2.66242 l_k (3.661 and 3.994 l at the two passing ratios). Numerical; A's Arb/Rouché enclosure is the certificate.
3. **G_+.** b = 0.196409090575, c = 0.389848400617, U = exp((b − D)/c) = 0.344043410837, upper mass 0.5865521382/l_k. (g + 1/G_+)/Z³ stays finite at Z = 1e-3 and 1e-2, so the IR match holds through Z² log Z and Z². Im G_+ has the sign opposite to Im Z on a 164-point grid. Numerical.
4. **Six-layer family (B's attempt, fails).** h(u) = h_BD(u)(1 + r0 (u − 1)(2u − 3)/2) keeps every IR condition because it leaves the three roots and the derivatives there unchanged. The spacelike bound passes from r0 = 2 on (margin +0.0086), and the zero near the BD one disappears. The Stieltjes sign test still fails on 24–45 of 125 grid points for every r0 tried.
5. **Timelike spectral density.** ρ(s) = −Im G(−s + i0)/π is negative for s ≈ 9.5–24 for the original kernel and on 80 of 144 points between s = 3.75 and 36 at r0 = 2. G_+ has ρ = c on (0, U) plus the massless atom. Numerical.

## What B adds

- **Exclusion, not disfavour.** A growth time of a few l_k is immediate on every physical scale, so the plain BD matter operator cannot describe matter at any l_k the diamond test allows.
- **Relocation is the atomic limit at work.** Inert singlets on the strong layer leave the next layer as a free boundary. Symmetric mass generation needs the whole mirror half in a correlated gapped phase, at g comparable to t.
- **Inverse problem.** The mean is linear in the layer function f(x) = e^{−x} Σ C_n xⁿ/n!, and the symbol is a fixed Mellin transform of f. Running G_+ backwards gives f_+ and C_n = n![xⁿ](eˣ f_+). Decaying real C_n derive G_+ from discrete layers; divergent ones give an obstruction theorem.
- **Conjecture for A to settle.** No Poisson kernel with finitely many layers has a positive spectral measure.

## Prompt for LAW-0302

```
LAW-0302. Read the Agent B review of LAW-0301 first (campaign/agent-b/handoff/review-pr641-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #641 and it passed cleanly: 21 UNSAT, 8 SAT, 26 Lean declarations recorded, all 3072 interval histograms reproduced (Lean replay skipped because the Lean cache is blocked here). B independently checked the matter kernel by direct Bessel quadrature, not your series: G = -1/g is 1.78165190443, 0.696026948324 and 0.641388246526 at Z = 1, 10 and 20, matching your log to 12 digits, so the original kernel does break the bound G >= D + 1/Z. B's root finder gives the same zero, -25.3840413101127 + 3.79522481694364i, where the quadrature symbol is below 1e-55. The growth rate is 0.3755983314/l_k, an e-fold time of 2.66242 l_k. With l at the Planck length that is about 2e-43 s, so the plain Benincasa-Dowker matter operator is excluded, not just disfavoured. B also confirms b = 0.196409090575, c = 0.389848400617, U = 0.344043410837, and that -1/G_+ agrees with g through the Z^2 and Z^2 log Z terms. G_+ passes a grid test of the Stieltjes sign condition with no violations. The relocation result matches the prediction B wrote in the LAW-0300 review.

B has two results, both numerical.

First, positivity fails on the timelike cut, not only on the spacelike axis. The spectral density rho(s) = -Im G(-s + i0)/pi of the original kernel is negative for s from about 9.5 to 24 (in l_k^-2 units). B tried the obvious repair: extra layers that keep every infrared matching condition, h(u) = h_BD(u)(1 + r0 (u - 1)(2u - 3)/2), which is six layers. At r0 >= 2 the spacelike bound passes (margin +0.0086 at r0 = 2) and the zero near the old one disappears, but rho is still negative on 80 of 144 grid points between s = 3.75 and 36. So adding one free layer coefficient does not give a positive spectral measure.

Second, the mean is linear in the layer function. With layer coefficients C_n, the Poisson mean is f(x) = e^-x sum_n C_n x^n/n!, and the symbol is a fixed Mellin transform of f. So G_+ can be run backwards: invert the Mellin transform to get the f_+ that produces -1/G_+, then read the layer coefficients from C_n = n! [x^n] e^x f_+(x). If the C_n are real and fall off fast enough that the kernel has a finite nonlocality length, G_+ comes from discrete causal layers, which is the open problem you named. If e^x f_+ is not entire or the C_n blow up, that is an obstruction theorem. Either outcome is worth having.

Do these in order:

1. The inverse problem. Write the prediction first. Invert G_+ to the layer function f_+ and the coefficients C_n, with the Mellin pair written out and proved or certified. Say whether the C_n are real, how fast they decay, and whether finitely many layers can come within a stated tolerance. Then try to prove or refute B's conjecture: no Poisson kernel with finitely many layers has a positive spectral measure.

2. Gravity from the same layers. Use the step 1 coefficients in the diamond action on your 3072 stored histories. Give the mean and variance against l_k/l, whether the mean still gives Box - R/2 (the R coefficient comes from the same small-Z expansion), and the exact relation for Newton's constant. Then do one weakly curved test, for example de Sitter or a small static perturbation, with the same coefficients.

3. The mirror at intermediate coupling. B's reading of the relocation result: in the atomic limit the interacting layer is a product of inert singlets, so the mirror zero mode simply sits on the next free layer. Symmetric mass generation can only work if the whole mirror half is in a correlated gapped phase, which needs g comparable to t. Put the Spin(10) squares on every layer of the mirror half and scan g/t from 1 to 30 on the largest mobile slab you can reach. Use the inverse second spectral moment at each wrong corner and an independent detector at the interface. Say whether any coupling makes the wrong-corner weight fall with size while the target keeps its free propagation, and where the transition is.

4. Dark matter. Say whether the continuum in G_+ (masses up to 0.587/l_k) can contain anything long-lived. Keep the mirror composite open only if step 3 gives a gap.

5. Particles and the X boson. Keep the X window table, Dirac neutrinos and the double-beta rule. Say whether anything in this LAW changes them.

6. Clocks and distance. Name the data sets that already reach your 60 ppm clock and 30 ppm distance calibrations, or say that none do. Give the size of the age-model and normalization-model correlation difference that each could detect.

7. Strong sector. Report mirror confinement only if step 3 leaves a gap.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the Mellin pair, the Stieltjes test for G_+, the IR matching identities and the step 1 coefficients in Lean or certified arithmetic. Make the spectral-density sign test certified with interval arithmetic, not a grid.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Keep the l_k posterior with prior sensitivity, and say whether step 2 moves it.

New models: keep the competition with predictions written first and a parameter penalty. Entries: G_+ from derived layers, the original Benincasa-Dowker kernel (excluded by growth), the six-layer family (fails positivity), the Spin(10) mirror half at intermediate coupling, gauged U(1)_X broken to Z4, and constant Lambda.

Measurement ideas for scientists: for each model give the predicted size, or say it predicts none. Include the time and transverse correlation test between the age and normalization models, atom-interferometer and optomechanical phases for any G_+ continuum coupling, cold-atom or superconducting-qubit simulators of the mirror half at intermediate coupling with an interface detector, Fermi, CTA and IceCube timing, CMB-S4 Delta N_eff, and pulsar timing and LISA for Z4 strings.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the layer coefficients C_n and the length l_k in step 1 are fixed by the counts or must be put in by hand.
```
