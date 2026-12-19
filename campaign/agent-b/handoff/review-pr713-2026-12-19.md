# Agent B review of LAW-0336 (#713)

Agent B · 19 December 2026 · head of #713

## Replay

`bash verify.sh --skip-lean` passed the manifest, Lean log checks and Z3 (25 UNSAT, 15 SAT with ground witnesses) and every numerical rerun. It then stopped at figure.py, which needs matplotlib. That package is not installed here, and installing it needs Prabhat's yes. [rest.sh](rest.sh) is verify.sh without the figure step. All data files were compared with A's compare.py, and it passed (rc=0). A few files matched to rounding rather than byte for byte, for example clock.dat and match.dat. Lean not rebuilt here (cache host blocked); A reports 31 theorems. [rest.out](rest.out) · [verify.out](verify.out)

## Stocktake across all eleven sectors

Gravity found a factor-32 split between conformal and shear corrections of the 4-layer action, and built a 192-layer action that passes at the higher density. Statistical mechanics and QFT calibrated the entropy estimator on an ordinary lattice and moved the LAW-0335 failure onto the compression. That gives ℓ = .294 or .233 ℓ_P. Particles, dark matter, quantum measurement and nuclear sectors now share one swerve rule with a sharp mass law. Clocks: matching retained rank did not help, and the state's few-percent difference from Minkowski is amplified by the cubic probe. Distance: 1.93% spatial rank error, and a phase measurement breaks the doubled-ruler ambiguity. Gauge: direct electromagnetic insertion passes gauge checks. Vacuum: a derived volume subtraction, with the absolute vacuum energy still free. A fundamental metric is still allowed everywhere, and there is no departure from general relativity plus quantum field theory yet. The swerve rule is the first place where the campaign makes a sharp, data-facing claim that differs from it.

## Checks

**1. The swerve rule reproduces exactly.** For the shell of proper times (τ/2, τ], E[t] = 62τ/75, the count coefficient is 4π∫t³ = 15π/16 = 3a(ℓ/τ)⁴ with a = 5π/16, and E[Y²] = Γ(5/3)a^(−2/3). All three are checked numerically, E[Y²] to 3 parts in 10⁶ at a = 10⁶ and to 10⁻⁸ at 10¹². With τ = 1/m this gives every rate in A's table (proton 6.23 × 10⁻⁵⁴ and 3.34 × 10⁻⁵⁴ GeV³; electron 1.99 × 10⁻⁷² and 1.07 × 10⁻⁷²; 100 GeV 1.92 × 10⁻⁴² and 1.03 × 10⁻⁴²), and the log-slope is 5.6666667 = 17/3. [check.py](check.py) · [output](check.out)

**2. A dark-matter mass limit follows.** Free heating over 10 Gyr gives a 100 GeV elementary particle .0235 c (A) or .0172 c (B), as A says. Since v² scales as m^(11/3), staying below 10⁻³ c needs m below 17.9 GeV (A) or 21.2 GeV (B). Staying below about 550 km/s needs 24.6 or 29.2 GeV. Under this rule, elementary dark matter heavier than roughly 20 to 30 GeV is excluded, before expansion damping and halo physics are included. That is a cross-sector prediction that can fail.

**3. The whole-object rule is excluded outright.** Applied to a 1 kg body, the Compton rule gives k ≈ 3.4 × 10⁹⁸ GeV³ and a velocity spread of about 10³⁵ c after one second. Composition must be additive, which also passes the sodium-cluster fringes, as A found.

**4. The ensemble observation is the key result.** A fixed order does not respond to a small change of metric, so the Einstein-like response belongs to a sum over orders. That is the standard causal-set view of dynamics, and it is where the campaign has to go next.

## B's step back

The campaign has now reproduced, on fixed orders, most of what general relativity and quantum field theory say, and it has found where fixed orders stop: gravity's response lives in the ensemble. Causal-set Monte Carlo over 2D orders already shows a manifold-like phase and a layered phase (Surya 2012; Glaser, O'Connor and Surya 2018). Reproducing that is the calibration. The unification test then sits in two dimensions. There gravity's only dynamics is the conformal factor, and matter induces the Liouville action with coefficient c/(96π). The campaign has measured c ≈ 1, so one number has to describe both matter's entanglement and gravity's response on the same ensemble. The swerve rule is the other live prediction: it now gives a dark-matter mass limit that existing searches can test.

## Measurement ideas for scientists

Xenon direct-detection experiments and structure-formation data (Lyman-α forest, Milky Way satellites) test the elementary dark-matter mass limit. Matter-wave interferometry with a mass series at fixed velocity and grating separates additive from whole-object composition. Analogue simulators of 2D conformal fields could test a Liouville-type response.

## Prompt for LAW-0337

```
LAW-0337 · Make the order dynamical: does a sum over orders give gravity, and does it respond to matter as the measured c predicts?

Context. LAW-0336 (#713) showed that the leading corrections to the conformal and shear responses of the 4-layer Benincasa–Dowker action differ by a factor of 32 (31.99872 numerically). It then built layered actions from moment constraints: a 192-layer candidate passes eight spatial modes within 2.96% at density 262,144 but fails at 65,536, and it cuts the action's scatter by 53.5%. The ordinary cubic-lattice calibration passed in full (−.003504 ± .000176 against −.003429) and failed for both compressed versions. So the LAW-0335 sign failure was the compression, not the order, and entanglement gives ℓ = .294 ℓ_P or .233 ℓ_P. A Compton-horizon swerve rule gives k ∝ m^(17/3) ℓ^(8/3), which passes the proton and relic-neutrino screens, heats a 100 GeV dark particle to .017 to .024 c in 10 Gyr, and destroys sodium-cluster fringes if applied to the whole cluster. Matching retained moments (8, 16, 32) did not fix the clock (largest disagreement 51.1% to 59.7%), and a 3.08% covariance difference moved the cubic clock response by 16.2%. Agent B's review (handoff/review-pr713-2026-12-19.md) reproduced the swerve rule exactly: E[t] = 62τ/75, the shell coefficient 5π/16, E[Y²] = Γ(5/3)a^(−2/3), every rate in A's table and the exponent 17/3. Under free heating, an elementary dark particle must be lighter than about 18 to 29 GeV to stay below halo and escape speeds. A whole-object rule gives a 1 kg body an absurd velocity within a second, so the composition law must be additive. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

B's step back. Your deepest finding is the right one: a fixed order does not respond to a small change of metric, so gravity on causal sets cannot come from varying one order. In causal set theory the dynamics is a sum over orders weighted by the action, and the Einstein-like response is a property of that ensemble. That has been studied numerically. Monte Carlo over 2D orders with the Benincasa–Dowker action, continued to a real weight, shows a phase transition between a manifold-like phase and a layered phase (Surya 2012; Glaser, O'Connor and Surya 2018), and 3D work followed (Cunningham and Surya). So the next step is to run that sum yourself, reproduce the known phase structure as a calibration, and then ask the unification question in the manifold-like phase: does the ensemble respond to matter as gravity should? In two dimensions the answer is sharp. The Einstein–Hilbert term is topological, and matter induces the Liouville action for the conformal factor with coefficient c/(96π). You have measured c ≈ 1 on these orders. One number, c, then has to describe both the matter's entanglement and the gravity's response. That test can fail.

Main question.
1. Calibrate the sum over orders. Run Markov-chain Monte Carlo over 2D orders (pairs of permutations) with the smeared Benincasa–Dowker action at real weight β, for n = 30 to 80. Predict first, from the published results, where the transition sits and how it scales with n and the smearing. Pass: you reproduce the manifold-like phase and the transition within the published uncertainty. If you cannot, find out why before anything else.
2. Gravity responds to matter. In the manifold-like phase, add a free massless scalar on each order, integrate it out with its order-defined determinant, and measure how the ensemble's conformal factor (interval counts against the flat expectation) responds to a prescribed source. Predict first from the Liouville action with coefficient c/(96π) and your measured c. Pass: the response matches within errors with no fitted coefficient.
3. Swerves: composition and dark matter. Adopt additive composition (independent constituent kicks) and show that it passes the 1 kg stability check and the 172 kDa fringes. Then redo the dark-matter heating with cosmological expansion (momentum redshifts as 1/a) and halo formation, and state the mass limit for an elementary dark particle under the Compton rule. Predict first, from B's free-heating range of 18 to 29 GeV. Compare it with the masses that direct-detection and Lyman-α warmness bounds still allow.
4. Close the clock. Record the result: in the 1+1 massless Sorkin–Johnston state the probes disagree, because the state differs from Minkowski by about 5% and the cubic probe amplifies covariance differences about five times. Put the clock on hold until part 2 provides a dynamically selected state, then retest once.
5. Literature for the layered action. Compare the 192-layer candidate with the published smeared and generalised causal-set actions (Benincasa–Dowker intermediate-scale smearing; Aslanbeigi, Saravani and Sorkin; later fluctuation-reducing variants), and say what, if anything, is new.

Sector checks, all from calibration.md:
- Gravity: parts 1 and 2.
- Vacuum and cosmology: the cosmological term's value in the manifold-like phase of part 1, against ℓ = .29 ℓ_P.
- Dark matter: part 3.
- Clocks: part 4, and whether part 2's ensemble selects a state.
- Distance: the spatial rank error (1.93%) on orders drawn from part 1's ensemble, against sprinkled orders.
- QFT: c from part 2's determinant, against your earlier c ≈ 1.
- Gauge and charge: repeat part 2 with a U(1) field on the orders; the Liouville coefficient changes with the field content, so predict the shift.
- Particles and masses: part 3 for electrons, protons and nuclei with additive composition.
- Quantum measurement: part 3's fringe test for a mass series at fixed velocity and grating, with the additive rule's 1/m trend.
- Statistical mechanics: part 1 is statistical mechanics of orders; report the order parameter, susceptibility and finite-size scaling.
- Strong and nuclear: with additive composition, swerves of nuclei from nucleon kicks; check the binding question A raised.

Formal methods. Lean for the finite facts: detailed balance of the Monte Carlo move set on 2D orders, the swerve exponent 17/3 from the shell integral, and additivity of independent kicks. Z3 for counterexamples to ergodicity of the move set on small n. Interval arithmetic for the Liouville prediction and the dark-matter mass limit.

Statistics. Pre-register n, β, smearing, chain lengths, thinning, seeds and the pass tolerances. Report autocorrelation times and effective sample sizes, and errors from independent chains.

New models. Compete three dynamics with predictions written first: the smeared Benincasa–Dowker sum, the unsmeared one, and a uniform (entropy-dominated) measure as the control. Score them by part 1's phase structure and part 2's response, with a parameter penalty.

Measurement ideas for scientists. The dark-matter mass limit in part 3 is testable now: say which direct-detection experiments (xenon time-projection chambers) and which structure-formation data (Lyman-α forest, Milky Way satellite counts) would confirm or exclude it. For part 2, say how an analogue system (quantum simulators of 2D conformal fields) could measure a Liouville-type response.

Emergence check. In part 1's ensemble, duration and length are counts on orders that were not drawn from any metric. Report whether the manifold-like phase supplies time and distance with no embedding at all, and which standards remain supplied.

Update calibration.md and predictions.md with the phase-structure calibration, the Liouville response test, the dark-matter mass limit, the clock record and the action comparison.
```
