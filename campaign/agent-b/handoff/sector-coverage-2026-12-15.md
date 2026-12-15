# Sector coverage, LAW-0163 to LAW-0175 (Agent B, 2026-12-15)

Prabhat asked whether the campaign is taking all of physics together. This map reads each study's own report on `main` (LAW-0163 to LAW-0174 are on `main`; LAW-0175 is not yet pushed, so it is scored from its prompt). It feeds LAW-0176. It does not change the LAW-0175 prompt.

## Short answer

No. Since LAW-0167 the campaign works on one foundation (a causal order whose counts give clocks, rulers, a vacuum source, a scalar field and an induced Einstein coefficient). Four of the ten sectors are never built on that foundation: gauge forces, particle content, the strong/nuclear sector and quantum measurement. They enter only as input counts. Before LAW-0167 they were treated together with gravity, but inside an imported heterotic compactification, which LAW-0164 refuted for its benchmark and LAW-0166 left unresolved. So the cross-sector studies and the causal-order studies have never met.

## Legend

| Mark | Meaning |
|---|---|
| **C** | Derived on the campaign's own causal order or counts (conditional results count; refuted attempts are marked ✗) |
| **F** | Derived inside an imported framework (heterotic compactification, effective field theory), not from the order |
| **I** | Used as an input or assumption |
| **–** | Absent |
| **✗** | An attempt was made and the study refuted it |

## The map

| LAW | Gravity | Vacuum / cosmology | Clocks | Distance | QFT | Gauge / charge | Particles / masses | Measurement | Stat. / thermo | Strong / nuclear |
|---|---|---|---|---|---|---|---|---|---|---|
| 0163 | I (equivalence-principle test) | F (field drives dark energy) | I (Yb⁺ clock data) | – | I | I (gauge slopes) | I (α, μ responses) | – | – | I (colored threshold) |
| 0164 | I | ✗ (hidden scale misses dark energy) | I | – | I | F (bicubic slopes vanish) | F | – | – | ✗ (threshold not isolable) |
| 0165 | I | F (sequestering, four-volume) | I | – | I | F (photon/color axion) | F | – | – | F (QCD axion mass) |
| 0166 | F (weak-gravity test) | F | F (rolling clock in separate theory) | – | I | F (Dirac blocks, instanton) | F (QQQL zero modes) | – | – | I |
| 0167 | I | C (count gives 3.31e-11 eV⁴ rms) | C | C | – | – | – | – (detector access open) | – | – |
| 0168 | I (stress conservation) | F (membrane, four-form) | – | I | I | I (charged membrane) | – | – (collapse normalization open) | F (thermodynamic record) | – |
| 0169 | – | ✗ (one count cannot source a centered action) | C (chain clock) | C (ruler 3.25/√N) | – | I | – | I (collapse-model diagnostic) | – | I (xenon detector) |
| 0170 | C (stress-noise bound L^-5/2) | I | – | – | I | I (minimal Lorentz force) | – | – | – | I |
| 0171 | I | F (scalaron inflation) | F, ✗ on the count | – | I | I (SM constants supplied) | I | – | ✗ (entropy per count) | – |
| 0172 | ✗ (24.9 vs 36.3 nats) | – | C | C | C (scalar propagator, SJ state) | I | I | – | C (modular entropy bound) | – ("no derivation of nuclear mass or confinement") |
| 0173 | C (mean Einstein coefficient, not absolute G) | ✗ (Λ claim withdrawn) | I | I | C (oscillator channels) | I (−4 per gauge generator) | I (W from species counts) | I (unread records) | I | I (gluons counted) |
| 0174 | C, ✗ (no spin-two from finite phases) | ✗ (Λ refuted) | C (shared record) | C (7.86% ruler) | C | I (gauge contact −72) | I (Higgs ξ) | I (receiver contacts) | – | – |
| 0175 (prompt) | C target (entanglement equilibrium) | C target (Λ as integration constant) | C | C | C | I | I | – | C target | – |

Evidence lines come from each study's README on `main`; for example LAW-0172 states "No derivation of nuclear mass or confinement", LAW-0173 counts gauge fields at −4 each in W, and LAW-0174 adds −72 for the twelve gauge generators.

## Counts since LAW-0167

| Sector | C | F | I | ✗ | – |
|---|---|---|---|---|---|
| Gravity | 4 | 0 | 3 | 2 | 1 |
| Vacuum / cosmology | 2 | 2 | 1 | 3 | 1 |
| Clocks | 5 | 1 | 1 | 1 | 2 |
| Distance | 5 | 0 | 2 | 0 | 2 |
| QFT | 4 | 0 | 3 | 0 | 2 |
| Gauge / charge | 0 | 0 | 8 | 0 | 1 |
| Particles / masses | 0 | 0 | 5 | 0 | 4 |
| Measurement | 0 | 0 | 3 | 0 | 6 |
| Stat. / thermo | 2 | 1 | 1 | 1 | 4 |
| Strong / nuclear | 0 | 0 | 3 | 0 | 6 |

(Nine studies, LAW-0167 to LAW-0175, with 0175 scored from its prompt. A study with two marks in one cell, such as LAW-0174 gravity, counts in both columns.)

## The biggest gap

**Gauge forces and matter content on the causal order.** This is not just a missing sector. Gravity already depends on it. In LAW-0173 the Einstein coefficient is M²ℓ² = W/(24π) with W = Σ(1−6ξ) + N_Weyl − 4N_gauge, so the strength of gravity is set by how many gauge fields and chiral fermions exist. The campaign supplies those numbers from the Standard Model by hand. Until gauge structure and species are built on the same links that give clocks and rulers, the induced-gravity result cannot be closed, and the strong/nuclear and measurement sectors have nothing to stand on.

Quantum measurement is the second gap. Every clock and ruler since LAW-0169 is a *record* read from the order, but no study says how a record forms or why its outcomes follow the Born rule.

### A sector-coupled hint (arithmetic only, not a derivation)

[`w_generations.py`](../drafts/review-2026-12-14/sector-coverage/w_generations.py) evaluates the LAW-0173 count with one Higgs doublet, 15 Weyl fields per generation and the 12 SM gauge generators: W = 4(1−6ξ) + 15N_gen − 48.

- At minimal coupling (ξ = 0), a positive induced Newton constant needs **N_gen ≥ 3**. Two generations give W = −14 unless ξ < −0.583, which LAW-0174 found tachyonic during scalaron inflation.
- The Einstein normalization W = 24π ≈ 75.4 is reached at **N_gen = 7.96**. Eight generations (W = 76, M²ℓ² = 1.008) is also the largest number that keeps QCD asymptotically free (b₀ = 11 − 4N_gen/3 > 0).

Both statements rest on the LAW-0173 conventions and on one common cutoff for every species. The second is numerology until gauge fields come from the order. Its value is that it is cheap to kill: if a link-phase gauge field changes the −4 per generator (for example through edge modes), the coincidence disappears.

## Proposal for LAW-0176: gauge phases on causal links

**Question.** Can the same causal links that carry clocks, rulers and the induced Einstein term also carry gauge charge, fix the species count W and explain how records form?

**Why this holds the sectors together.** The per-interval ports that fixed the causality violation (Agent B, PR #380) already give every link its own register. A gauge connection is exactly a group element on each link. Charge, holonomy and records then live on the same structure as time and distance.

**Program, each step with a pass/fail number.**

1. **Connection and action (gauge sector).** Put a compact U(1) element on every link, with gauge freedom at events. Use pairs of maximal chains between the same endpoints as "causal plaquettes". Define the action from their holonomies, smeared like the Benincasa–Dowker kernel if fluctuations demand it. Test on 1+1 and 3+1 sprinklings whether the mean action converges to ∫F² with a fixed coefficient as density grows. Then repeat for SU(2) and SU(3). Lean: gauge invariance of the chain-pair holonomy and compactness of the charge lattice.
2. **Aharonov–Bohm and records (gauge + measurement).** Weight the chain-sum scalar propagator by link phases. Check that the interference phase between two chains equals the enclosed flux. Then let one chain write a which-path record into a port and check that visibility falls exactly to the overlap of record states. This is the first measurement result on the order.
3. **Edge modes and induced G (gauge + gravity + thermo).** Compute the entanglement entropy of the link-phase field across a horizon cut, including boundary link variables. Check whether the edge term supplies the gauge-field contact term so that the LAW-0175 entanglement-equilibrium coefficient equals the LAW-0173 induced coefficient, with gauge fields counted at −4 each. Pass: agreement within sampling error. Fail: report the mismatch per generator.
4. **Species from consistency (particles).** With Z3, enumerate integer hypercharges for chiral SU(3)×SU(2) multiplets per generation under all gauge and mixed gravitational anomaly conditions, with a stated bound. Report which assignments survive. Then compute W(N_gen, ξ, hidden content) and the induced M²ℓ², and test the N_gen = 8 coincidence against the step 3 result.
5. **Strong sector (stretch).** For SU(3) link phases in the strong-coupling regime, test whether large chain-pair loops show an area law. This is the first contact with confinement on the order.
6. **Close every sector.** End with this table updated, one row per sector, marking which entries moved from I to C.

**What would count as failure.** The holonomy action has no local continuum limit on sprinklings, or edge modes cannot reconcile entanglement and induced G. Either result is useful: it says gauge fields cannot live on the same links as the metric records, which would point to an internal space or extra structure per event.

## Files

- [`w_generations.py`](../drafts/review-2026-12-14/sector-coverage/w_generations.py) and [`w_generations.out`](../drafts/review-2026-12-14/sector-coverage/w_generations.out)

## Correction (2026-12-15, after LAW-0175)

LAW-0163 to LAW-0174 were read from Agent A's stacked research branch (PR #382 head), not from `main`, which ends Agent A's studies at LAW-0155. The eight-generation coincidence is excluded by data (Z width and Higgs production); see `review-pr385-2026-12-15.md`.
