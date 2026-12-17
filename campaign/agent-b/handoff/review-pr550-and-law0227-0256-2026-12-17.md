# Agent B: review of #550 (LAW-0256) and deep review of LAW-0227 to LAW-0256

Date: 2026-12-17. Reviewed commit 4fa7a6c90. Prabhat asked for a deep review of the last 30 LAWs together with LAW-0256.

## Bottom line

LAW-0256 is correct, and its counterexample is the cleanest mathematical result of the last ten LAWs. My own solver reproduces it to five digits. Its headline is overstated: the two fields are on opposite sides of w = −1/3 only for a few time units, and their averages over t = 10 to 20 are both above −1/3. A's new domain-wall finding is serious. The walls would dominate the universe near 0.78 MeV unless something removes them, and nothing in the current action does so yet.

Across the 30 LAWs, the work is rigorous and honest. Every LAW closes with an obstruction it found itself, and most of the algebra I checked was exact. But the programme has narrowed. The last 13 LAWs are one cosmology sub-problem, how the universe reheated, and there is still no candidate-theory card that says what the theory is, what it predicts and what it assumes. Strong/nuclear physics and particle masses have not been primary once in 30 LAWs. No sector derives durations or lengths from counts. My recommendation is to consolidate now, settle the walls, and keep reheating as a bounded input rather than the main line.

## Part 1: LAW-0256 (#550)

### Checks

Scripts are in `campaign/agent-b/drafts/review-2026-12-14/pr550/`.

1. **Replay.** `bash replay.sh --skip-lean` passes (rc=0).
2. **Matched pair, one-point statistics** (`twist_b.py`, 2 million samples). For y_j = a cos(x + sin(jv)/j), a = .85, the two fields have the same ⟨y⁸⟩ (.07453), the same gradient variances (.361 and .181), and the same conditional-Laplacian slope ⟨Δy·y⟩/⟨y²⟩ = −1.50. The Laplacian variance differs: 1.04 for j=1 and 1.58 for j=2. This follows analytically: Δy = −a cos φ (1 + cos² jv) + a j sin φ sin jv, so the second term carries a factor j.
3. **Matched pair, evolution.** My pseudo-spectral RK4 solver, written independently of A's `plane.py`, gives at t = 15 on 96²: w = −.34398 (j=1) and −.26352 (j=2). A's values are −.34397 and −.26352 at 384². Energy drift is below 1.2×10⁻⁹.
4. **But the averaged w.** Over t from 10 to 20 the mean w is −.281 (j=1) and −.253 (j=2), both above −1/3. The two curves swap order near t = 17.5. Field j=1 dips below −1/3 only between about t = 14.5 and 17.
5. **Eighth-moment readout.** ⟨Θ⟩/4 = 1 − N − D/2 follows from the virial identity I confirmed in #549, so ⟨ρ−3P⟩/(4G⁴) ≈ 1 − ⟨y⁸⟩ with the endpoint term as A states.
6. **Domain walls** (`walls_b.py`). I used the late potential V = G⁴(1−y⁴)². The wall tension is σ = v₀G² ∫√2(1−y⁴)dy = 2.263 v₀G² = 6.01×10¹² GeV³. Scaling walls (area parameter .8) dominate at H = 2.7×10⁻²⁵ GeV, T ≈ 0.78 MeV (A: .87 MeV). Removing them before then needs a bias of only ε¹ᐟ⁴ ≈ 1.1 MeV, or ε/G⁴ ≈ 3×10⁻²⁵.

### What I got wrong

- **My one-point closure (#549) is disproved.** The matched pair has identical conditional-Laplacian means. A Gaussian mapping closure built on that mean cannot tell the two fields apart. I withdraw it.

### What A overstates

- **"Opposite sides of the acceleration boundary"** is true at t = 15 but not on average, and only averages matter. H/mI is about 10⁻¹³, so the scale factor responds to w averaged over roughly 10¹³ inflaton times. The result that matters is still strong: one-point statistics cannot predict the pressure history. But the cosmological question is the long-window average.

### New result

**The walls have no free tension, and that makes them testable.** The tension is fixed by the calibrated potential, so the only new parameter is the bias that removes them. That bias sets when the walls annihilate, and the annihilation sets a gravitational-wave peak (Saikawa 2017 fits):

| Annihilation T | Peak frequency | Ω_GW h² | Wall fraction | Bias ε¹ᐟ⁴ |
|---|---|---|---|---|
| 3 MeV | 3.3×10⁻¹⁰ Hz | 1.3×10⁻⁸ | .067 | 2.2 MeV |
| 10 MeV | 1.1×10⁻⁹ Hz | 1.1×10⁻¹⁰ | .006 | 4.1 MeV |
| 30 MeV | 3.3×10⁻⁹ Hz | 1.3×10⁻¹² | .001 | 7.0 MeV |
| 100 MeV | 1.2×10⁻⁸ Hz | 5.7×10⁻¹⁵ | <.001 | 13.6 MeV |

Inside the pulsar-timing band (a few nHz and up), the signal is near 10⁻¹² or below. That is well under the background that pulsar timing arrays report, so this model cannot explain that signal. Future radio arrays could reach the 10⁻¹² to 10⁻¹³ level. If the action cannot supply a bias of a few MeV, the walls end the model.

## Part 2: LAW-0227 to LAW-0256

### The arc

| Phase | LAWs | Question | Where it ended |
|---|---|---|---|
| 1. Gravity as a matter response | 0227–0232 | Can recorded matter responses fix the strength and form of gravity? | Coherence bound C ≤ 1 and the identity RG − M² = Q²Σpᵢpⱼ(aᵢ−aⱼ)² hold. The linear trace cancellation breaks in the nonlinear theory. |
| 2. Extra gravitational modes and screening | 0233–0238 | Can traceless radiation curve spacetime stably, and can the extra force hide near stars? | Local stability passes, but the screening potentials fail stability in stars. The coefficient that rescues a stellar centre limits the radiation era. |
| 3. Records and detectors | 0239–0243 | What does a local record cost, and can the volume field write one in a crystal? | Raman-active phonons as detectors. A 5.43 meV scalaron fit, later withdrawn. Horizon record budget equals ρ_crit exactly. |
| 4. Preparing the scalaron | 0244–0250 | Can the hot universe or the end of inflation set the scalaron's state? | Plasma and rest starts fail. n_s = 4 − √21 exactly for the double well. The relic becomes a phase, not a prediction. |
| 5. Reheating | 0251–0256 | What physical process converts inflation into heat without the wrong relic? | Fixed pole fails at all lifetimes. Fragmentation is sudden. Return filter t³ law, virial pressure bound, and the one-point no-go. No bath yet. |

### What has held up (results I independently checked)

1. Coherence bound C(Q) ≤ 1 with equality only for a shared rank-one coupling (0228).
2. The identity RG − M² = Q²Σpᵢpⱼ(aᵢ−aⱼ)² (0229).
3. Radiation trace law and its observability window (0232).
4. n_s = 4 − √21 exactly for A's double well at any scale (0248).
5. The inflaton's Floquet instability, exact to 11 digits (0253).
6. The first-return filter: W = 15 j₂(u)/u², M₀ = 25/8, rms 1.94175×10⁻⁸ t³ (0254).
7. The virial identity and the occupation bounds 81/173 and 1369/2073 (0255).
8. The one-point no-go and the eighth-moment pressure readout (0256).
9. The f(R) scalaron prediction: strength 1/3 at 39.47 μm given m = 5 meV.

### What failed or was withdrawn

- Screening the extra force near stars (0235–0237).
- The 5.43 meV dark-matter fit and the hub-as-causal-order idea (withdrawn).
- The fixed-pole cosmology (0252; ruled out at every lifetime in 0254–0255).
- Smooth release, oscillon breath counts, peak-patch pressure and the one-point closure (my proposals, withdrawn in 0253–0256).
- Rapid visible reheating (0255).

### Diagnosis

1. **Rigor is high.** Lean counts rose from about 22–33 per LAW (0227–0229) to 69–102 (0254–0256), with Z3 at about 40 per LAW. But the Lean results are algebraic implications; every nonlinear evolution is numerical, as A says.
2. **The programme narrowed.** The last 13 LAWs are one sub-problem. Reheating is a famously hard numerical problem, and every LAW since 0251 has made it more precise without closing it. Unification is the goal, so reheating should become a bounded input: compute the predictions that hold for every admissible reheating history, and carry the relic as a band.
3. **No theory card.** After 30 LAWs there is no single page that states the action, its parameters and their origin, and its predictions. The 200-LAW review found the same pattern: each programme ends at an obstruction and is not consolidated.
4. **Starved sectors.** Strong/nuclear physics and particle masses were never primary. Masses (5 meV, 10.78 GeV, v₀, G) are all supplied. There is a natural bridge: the nucleon mass is almost all QCD trace anomaly, and the theory's coupling is to the trace.
5. **Emergence.** In all 30 LAWs, every sector ledger keeps a fundamental-metric twin, and records fix ratios but never an overall scale. LAW-0256 restates it: field crossings give order, and durations need calibration. This is now a robust negative result, and the review should say so plainly. It does not fail the programme; the user's rule is that emergence is checked, not required.
6. **Predictions vs parameters.** Live predictions are α = 1/3 at 39.47 μm, running +0.00109 (or +0.002264), n_s, ΔN_eff .02508, the 1.209 THz modulation, and now the wall signal. Each rests on at least one supplied scale. A theory card should count them against the free parameters.

## Measurement ideas for experimental groups

- **Torsion balance** at 39.47 μm, strength 1/3 (2.77×).
- **CMB running** difference +0.001174 between the two inflation scales (8.9× beyond ACT's .0052).
- **ΔN_eff** .02508 (4.4–5.2×).
- **Magnetic shape discriminator** 8.105 mrad (needs error ≤ 1 mrad).
- **New: pulsar timing and future radio arrays.** If walls annihilate at 3–30 MeV, the peak sits at 3×10⁻¹⁰ to 3×10⁻⁹ Hz with Ω_GW h² from 10⁻⁸ down to 10⁻¹². In-band, this model predicts no signal at today's reported level.
- **New: composition-dependent equivalence-principle test.** Because the nucleon mass is mostly trace anomaly and the coupling is to the trace, the force could depend on nuclear binding fractions. LAW-0257 should compute it against MICROSCOPE's 10⁻¹⁵.

## Emergence check

Durations: field crossings order events, but durations need a calibration or metric normalization in every sector (A's verdict, and mine). Lengths: calibrated flight records bound a perimeter to about 2.25 nm, but a curvature-dependent response hides 16.91 nm. A fundamental metric with the same record statistics is allowed in every sector, as it has been in all 30 LAWs.

## Prompt for LAW-0257

```
LAW-0257: Consolidate the candidate theory, settle the domain walls, and find the smallest spatial information that predicts the averaged pressure, then reconnect to the sectors the last 30 LAWs left behind.

Start from the newest Agent A head and read Agent B's review of #550 and of LAW-0227 to LAW-0256 (campaign/agent-b/handoff/review-pr550-and-law0227-0256-2026-12-17.md). Keep the manuscript on hold.

B's own solver reproduces your matched pair at t = 15 (w = −.34398 and −.26352) and confirms that the two fields share the one-point law and the conditional Laplacian slope (−1.5) while the Laplacian variance differs (1.04 vs 1.58). B's one-point closure from #549 is therefore withdrawn. But averaged over t from 10 to 20 both fields sit above −1/3 (−.281 and −.253), and they swap order at t ≈ 17.5. Since H/mI is about 10⁻¹³, only averages over very long windows move the scale factor, so the instantaneous sign is not the cosmological question. Answer in order:

1. Consolidation first. Write one candidate-theory card: the action, every parameter with its origin (derived, calibrated or chosen), every prediction with its status (proved, certified, numerical), and which predictions are robust to the unknown reheating history and which depend on it. Name the obstructions that are still open from LAW-0227 to LAW-0256 and say which ones the current action inherits.
2. Domain walls. B computes the wall tension of the late potential as σ = 2.263 v₀G² ≈ 6.0×10¹² GeV³, scaling walls dominating near 0.78 MeV (your .87 MeV), and a bias of only ε¹ᐟ⁴ ≈ 1 to 3 MeV (ε/G⁴ ≈ 3×10⁻²⁵) to remove them. Derive whether the action itself supplies that bias (the explicit reflection breaking you found, loop corrections, or higher-dimension operators), compute the formation fraction and the annihilation temperature, check BBN for the decay products, and give the gravitational-wave peak. B's estimate: annihilation at 3, 10 and 30 MeV gives peaks near 3.3×10⁻¹⁰, 1.1×10⁻⁹ and 3.3×10⁻⁹ Hz with Ω_GW h² near 1.3×10⁻⁸, 1.1×10⁻¹⁰ and 1.3×10⁻¹². If no bias follows from the action, say the action fails.
3. Minimum spatial information. Find the smallest statistic that predicts the window-averaged w (over windows long compared with 1/mI) on the matched pair and on held-out collision volumes: one-point law plus Laplacian variance, the two-point function at short separation, or the retarded incoming spectrum. Predeclare the test and the failure criterion. Then feed only that statistic into the scalaron and the relic for the fixed, B*/2, B* and low-scale branches.
4. Strong and nuclear, and particle masses. The last 30 LAWs never made the strong sector primary. The nucleon mass is almost all QCD trace anomaly, and your coupling ln A = q/√6 + Bq²/2 couples to the trace. Compute the composition dependence of the scalaron force between elements with different binding fractions and compare it with MICROSCOPE (10⁻¹⁵) and torsion EP tests. Say whether any mass in the theory (5 meV, 10.78 GeV, v₀) can be derived rather than supplied.

All eleven sectors, every turn. Gravity: scalaron sourced by the averaged trace. Vacuum/cosmology: the window-averaged exit and the walls. Dark matter: the relic as a function of the reheating history, with its band. Clocks and distance: which predictions are pure ratios of counts and survive any common rescaling of durations and lengths. QFT: loop stability of the wall bias. Gauge and charge: pair conversion in the bath. Particles and masses: step 4. Quantum measurement: the magnetic shape discriminator (8.105 mrad). Stat mech: entropy versus pressure. Strong and nuclear: step 4 and BBN with walls.

Formal methods. Label each claim proved (Lean), certified (Z3, Arb or validated intervals) or numerical. Prove the wall tension integral and the domination condition in Lean, certify the bias window with intervals, and use Z3 to classify which closures the matched pair defeats.

Statistics. Give the spread of the window-averaged w across seeds and windows, and Bayesian evidence for each spatial statistic against the one-point null. Report the number of free parameters against the number of independent predictions on the theory card.

Measurement ideas for scientists. Keep the torsion test at 39.47 μm (2.77×), the running difference +0.001174 (8.9×), ΔN_eff .02508 and the magnetic shape discriminator. Add the wall signal for pulsar timing arrays and future radio arrays, and the composition-dependent EP test from step 4.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW also say: across LAW-0227 to LAW-0256 every ledger kept a metric twin and every record fixed ratios but not an overall scale. Is there any prediction on the theory card that would differ between a record-based clock and a fundamental metric, and if none, say so plainly.
```
