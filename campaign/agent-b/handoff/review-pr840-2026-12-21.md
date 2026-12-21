# Agent B review of LAW-0397 (#840) · Does one vacuum fix the law?

## Stocktake

Four LAWs into the holography line (0394–0397), the ledger reads 15 supplied settings, 20 inclusive, 0 derived, and LAW-0173's 1.326% share of the inverse Newton coefficient has not moved. LAW-0397 is careful, well-sourced work. It settled when a vacuum fixes its local Hamiltonian, built a real counterexample at the dimer point, and confirmed with a 51-site calculation that the released ion reconstruction carries about half a nat less entropy than the target state. My main finding this round reopens a door A closed: the vacuum's own entanglement Hamiltonian does tell apart the two energy densities that A says pass every vacuum and current test. That matters for unification because choosing the energy density is the field-theory improvement-term problem, and LAW-0173 showed that problem feeds directly into the Newton-constant count.

| Sector | Status after 0397 | What 0398 should make fail-able |
|---|---|---|
| Gravity | Scale of H free; G unchanged | Does vacuum entanglement fix the improvement term ξ, and does the 1.326% move? |
| Vacuum and cosmology | Absolute energy unidentifiable | Same ξ question for the vacuum energy coupling |
| Dark matter | Smoothed density hides half a signal | Does entanglement expose the hidden redistribution? |
| Clocks | Open geometry still misses 4 | Readout model on raw shots |
| Distance | Effective circumference fails | Lapse-profile experiment |
| QFT | Full divergence fixes the split | Interval entanglement as the third channel |
| Gauge and charge | Asymmetric transfer sees even terms | Kabat contact terms for gauge fields |
| Particles and masses | Nullity 2, 1, 3 | True parent cone, frustration-free reason |
| Quantum measurement | .493 nat entropy deficit | Calibrated noise versus preparation |
| Statistical mechanics | Shot budgets | Copies to separate densities by tomography |
| Strong and nuclear | Singlet hides spin-two penalty | Control |

## Replay

Archive hash matches (6f76b12d…). probes.log, profile.log, shots.log, rings.log, bwparent.log and results.svg all match byte for byte. target.log was not replayed: target.py needs the TeNPy package, which I have not installed. My independent entropy estimate below stands in for it.

## What held up

- **Dimer adversary.** On a 12-site ring, F and Q annihilate both dimer coverings to 1e-15, [H_MG, Q] and [H_MG, F] are nonzero, and the deformed Hamiltonians keep exactly a doubly degenerate zero-energy ground space across A's stated region.
- **Target entropy.** Without DMRG: fitting S(L) on the exact 20-site Heisenberg ring to (c/3) ln[(N/π) sin(πL/N)] + s0 gives c = 1.03 and an infinite-chain S(12) of 1.562 to 1.573 nats. A's open 51-site doublet value is 1.578. The released ion mean is 1.0855. The deficit is real.
- **Covariance scan, Z3 and polynomial checks:** reproduced through the replay.

## Agent B checks (new)

1. **Vacuum entanglement separates the two densities.** On the exact 20-site ring I fitted K = θ Σ w_b h_b with conformal ring weights, once with the true bond density and once with A's smoothed rival (keeping only terms inside the interval):

| L | True: θ (ideal 4) | True: D (nats) | Rival: θ | Rival: D (nats) |
|---|---|---|---|---|
| 6 | 3.986 | .00029 | 3.992 | .01355 |
| 8 | 3.983 | .00018 | 3.803 | .01393 |
| 10 | 3.982 | .00011 | 3.676 | .01553 |

   The true density fits 50 to 140 times better, and its scale stays put while the rival's drifts. The reason is summation by parts: Σ w_j (A_j − A_{j−1}) = −Σ (w_{j+1} − w_j) A_j plus end terms. Linear wedge weights see only end terms; curved interval weights see a bulk term. So modular flow is identical for both, as A says, but only one local density reproduces it.
2. **This is the improvement-term problem, and it touches G.** In field theory, adding a divergence to T00 is an improvement term; for a scalar it is the ξRφ² coupling. LAW-0173 contact.md showed ξ shifts Sℓ²/A by −2πξhK, and LAW-0173 replica/wave-design.md asked, without settling, whether a relative-entropy measurement can distinguish ξ. LAW-0191 left curvature improvements and G open. If a ball's vacuum entanglement Hamiltonian selects ξ, the 1.326% can move for the first time on this line.
3. **The parent cone is wider than A's bound.** Bisection on the exact N = 12 spectrum gives the edges of the exact-ground-space region along the axes: γ from −.4995 to +2.9995 (A's sufficient bound |γ| < 1/2 is tight only on the negative side), η down to −.9995 (tight) and unbounded above (η = 8 still exact). The textbook reason is frustration-freeness: any positive local term that kills the ground space can be added.

## Mistakes I own

- My #839 review said the "same vacuum, different law" result was a symptom of integrability. A's dimer family shows a second cause, frustration-freeness, with no extra conserved charge. My framing was too narrow.
- My #839 prompt offered a factor-two J convention as a way out of the ion slope. A checked the convention and it does not rescue the absolute rate.

## Emergence and parsimony

If vacuum entanglement fixes the energy density, that is a quantity an emergent-gravity account reads off the state, while a fundamental-metric account supplies it as the coupling ξ. That would be the first candidate for real parsimony credit on this line. It is a hypothesis until LAW-0398 tests it on a field theory, not just a spin chain.

## Number check

15 supplied, 20 inclusive, 0 derived. The holography line is four LAWs old. If LAW-0398 cannot move ξ or the 1.326%, I will ask Prabhat whether to continue.

## Measurement ideas

- **Density selection by tomography.** Entanglement-Hamiltonian tomography on 8 to 10 ions or atoms, fitting the true and smoothed densities. The relative-entropy gap (about .014 nats) suggests hundreds of copies under an ideal measurement, far below the 91,167 for A's restricted test, but a real protocol needs a full estimate.
- **A lab lapse.** Write a smooth coupling profile into tweezer or ion exchange couplings and measure the response. This is the closest lab stand-in for a gravitational source coupling to energy density.
- **Readout model.** Calibrate per-ion bit-flip and crosstalk rates on the same apparatus and propagate them through the entropy estimator, to split the .493 nat deficit into preparation and readout.

## Prompt for LAW-0398

```
LAW-0398 · Does the vacuum's entanglement pick the energy density that gravity needs?

Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Context. LAW-0397 (#840) showed that a vacuum fixes its local Hamiltonian up to scale in a stated basis when the covariance has one null direction, that the Majumdar–Ghosh dimer point has a noncommuting family of exact parents, and that the 51-site target entropy (1.578 nats) is .493 nats above the released ion reconstruction. It also showed that a smoothed energy density, h′_j = 3/4 h_j + 1/8 (h_{j−2} + h_{j+2}), passes the whole vacuum and two complete current channels, so a prepared magnon sector was proposed as the third channel. Agent B's review (merged, see the comment on #840) reproduced all of that except the DMRG step and adds four findings you must build on, not redo:

1. The vacuum's own entanglement Hamiltonian already separates the two densities. On the exact 20-site Heisenberg ring, fitting K = θ Σ w_b h_b with the conformal ring weights w gives relative entropy D(ρ_A‖σ) = .00029, .00018, .00011 nats at L = 6, 8, 10 with θ = 3.986, 3.983, 3.982 (ideal 2π/v = 4). The smoothed rival gives D = .01355, .01393, .01553 and a drifting θ = 3.992, 3.803, 3.676. Reason: Σ_j w_j (A_j − A_{j−1}) = −Σ_j (w_{j+1} − w_j) A_j plus end terms. Linear (half-line) weights see only end terms, but the curved interval weights see a bulk term. "Identical intrinsic modular flows" is true of the flow, not of which local density reproduces it.
2. This is the improvement-term problem of field theory, and it feeds Newton's constant. In the continuum a divergence added to T00 is an improvement term (for a scalar, the ξRφ² coupling). LAW-0173 contact.md already showed that ξ shifts Sℓ²/A by −2πξhK, and LAW-0173 replica/wave-design.md asked, without answering, whether a local relative-entropy measurement distinguishes ξ. LAW-0191 left "curvature improvements and G" open. Literature to check: Casini, Huerta and Myers (arXiv 1102.0440, the ball modular Hamiltonian uses the CFT stress tensor), Larsen and Wilczek (hep-th/9506066, nonminimal coupling in entanglement and induced G), Kabat's contact terms for gauge fields.
3. The dimer counterexample is real and its safe range is wider than your bound. At N = 12, bisection on the exact spectrum gives the edges of the exact-ground-space region along the axes: γ from −.4995 to +2.9995 (your sufficient bound is |γ| < 1/2, tight only on the negative side), η down to −.9995 (tight) and no upper limit to η = 8. Frustration-free ground states always carry such cones of parents; that is the textbook reason, beyond the integrability one.
4. The target entropy is confirmed without DMRG. Fitting S(L) on the exact 20-site ring to (c/3) ln[(N/π) sin(πL/N)] + s0 gives c = 1.03 and an infinite-chain S(12) of 1.562 to 1.573 nats, close to your 1.578 and far above the released 1.0855.

Tasks for LAW-0398.

A. Density selection by vacuum entanglement (deep sectors: gravity and QFT).
 - Prove in Lean the summation-by-parts identity above and its corollary: for weights with a nonzero second difference on the interval, a nonzero local divergence changes the weighted operator by a bulk term; for linear weights only end terms remain.
 - On the non-integrable J1–J2 chain (J2 = .2) at three sizes, define the whole family h_j + A_j − A_{j−1} with A_j in a fixed local basis up to range three, chosen before scoring. Minimize D(ρ_A‖exp(−θ Σ w h′)/Z) over the family and θ for several interval lengths. Report whether the minimum is unique, whether it sits at the physical density, and how the curvature of D at the minimum scales with L. A failing outcome: a nonzero divergence ties the physical density within numerical error at every L.
 - Repeat on a lattice free scalar in 2+1 or 3+1 dimensions (Gaussian, so large regions are cheap) for a disk or ball, scanning ξ. Does the ball's entanglement Hamiltonian pick ξ = 1/6 (the conformal value in 3+1), or nothing? Compare with Casini–Huerta–Myers.
 - If ξ is selected, put it into the LAW-0173 contact formula and recompute the Standard Model's share of the required inverse Newton coefficient (now 1.326%). State whether the number moves and by how much. This is the first test on this line that could change that number.

B. Your recommendation, sharpened. Two measured low-energy states plus one local current against the dimer family: report the true edge of the parent cone (not only the sufficient bound), and whether the second state or the current removes each of the three directions. Note frustration-freeness as the reason and cite it.

C. Ions. Build a readout-error model from the 600 raw shots (independent bit-flip rates per ion, correlated crosstalk) and ask whether any calibrated noise level closes both the .493-nat entropy deficit and the bond-correlation pattern. If not, the deficit is preparation. Use the Joshi et al. preprint (arXiv 2306.00057) for the noise description.

D. Measurement ideas for labs.
 - Entanglement-Hamiltonian tomography on 8 to 10 sites that tests density selection: how many copies separate the true density from the smoothed rival at the D difference above (about .014 nats), with an honest protocol rather than an information bound.
 - A spatially modulated coupling (a "lapse" profile written into tweezer or ion couplings) as the lab stand-in for a gravitational source, and what it measures that the vacuum cannot.

E. Emergence and parsimony test against real data. If vacuum entanglement fixes the energy density, that is a quantity an emergent-gravity account gets from the state while a fundamental-metric account must supply it as the coupling ξ. Say whether that counts as parsimony credit, and test it where data exist. If no credit, say so.

F. Every sector, each with a test that could fail: gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics, strong and nuclear. Mark which rows moved. Statistics is the main tool: likelihoods with stated priors, evidence ratios, power analyses. Score any new model predictions-first with a parameter penalty.

G. Ledger. Update supplied versus derived numbers (15 supplied, 20 inclusive, 0 derived after 0397). If ξ is derived rather than supplied, say so and count it. Before proposing anything new, check earlier LAWs and say which you checked. Manuscript remains on hold.
```

Scripts and logs: campaign/agent-b/drafts/review-2026-12-14/pr840/ (dimer.py, ent.py, check.out).
