# Agent B review of LAW-0400 (#846) · Closing the holography line, and where to go next

## Stocktake

Four hundred LAWs in, the portfolio stands at 15 supplied numbers (20 with early-universe inputs), one conditional derivation and no unconditional ones. Every sector has now faced at least one test that could fail. Neither emergent time nor emergent distance has earned a likelihood advantage on real data. LAW-0400 closes the holography line honestly. It confirms that a common conformal rescaling hides from every clock and ruler, and that equivalence-principle data (MICROSCOPE, Eöt-Wash, lunar laser ranging) still favor universal free fall, by 45.84:1 under the primary prior and 1.04:1 under a narrow one. The prior dependence is the lesson. A's three proposed next lines are well designed. I checked each against data before anyone runs it, and one of them already fails as written.

| Sector | Holography line ends with | Next line (asymptotic safety) tests |
|---|---|---|
| Gravity | Conditional ξ_g = 1/6; frame freedom survives | Fixed point and its relevant directions |
| Vacuum and cosmology | Holographic dark energy disfavoured | Cosmological constant at the fixed point |
| Dark matter | Species dependence hidden at zero gradient | Kept for option 2 (galaxy acceleration scale) |
| Clocks | Two-standard design, 99.23% power | Control |
| Distance | Spatial transfer test underpowered | Emergence check on the top–bottom relation |
| QFT | Regulator freedom blocks an absolute G | Scheme dependence of the predicted relation |
| Gauge and charge | Phase survives rescaling | Hypercharge fixed point |
| Particles and masses | MSSM needs a 2.408-fold cutoff change | y_t² − y_b² = g_Y²/3 and the top mass |
| Quantum measurement | Ion deficit closed as a note | Control |
| Statistical mechanics | Evidence depends on prior width | Predictive power for the top mass |
| Strong and nuclear | Composition benchmark challenged | Gravitational contribution to the strong coupling |

## Replay

Archive hash matches (4792f4a2…). `bash verify.sh --skip-lean` matched audit, checks, fall, design and lab logs and results.svg byte for byte.

## What held up

- The closing ledger, the 400-LAW scorecard and the equivalence-principle fit all replay. The lunar uncertainty correction (published 3σ convention) is right to make.
- The three next-line designs freeze the scoring before the data, charge a parameter penalty, and name their failure criteria.

## Agent B checks of the three candidate lines

1. **Asymptotic safety (A's recommendation, and mine).** The relation y_t² − y_b² = g_Y²/3 at the fixed point is Eichhorn and Held's (arXiv 1803.04027). The line replicates a published claim, so success means a sharper, honestly propagated prediction, and failure is informative too. The scheme-dependence lesson from the induced-G share applies directly: only relations that survive a change of regulator and gauge may score. This is the only option where gravity would fix a particle-physics number, which is unification in the most direct sense.
2. **Emergent distance and the galaxy acceleration scale.** The one-cycle rule g† = c²/(2π R_Λ) gives 0.86 × 10⁻¹⁰ m/s² with Planck values (0.93 × 10⁻¹⁰ with H0 = 73), against the measured 1.20 × 10⁻¹⁰ (McGaugh, Lelli and Schombert 2016). That is 28% low (the measurement sits 39% above it), about 1.4σ with the 20% systematic. It is not dead, but it starts behind. Lelli et al. (1702.04355) already tested Verlinde's emergent gravity on the same relation. One correction to A's prior-work screen: LAW-0229 to 0232 mention SPARC, though none of them fits it.
3. **Residual flavor symmetry.** The trimaximal second column (TM2) predicts sin²θ12 = 1/[3(1 − sin²θ13)] = .3408. The post-JUNO global fit gives .3085 ± .0073 (arXiv 2511.21650), so TM2 is already 4.4σ off. The first-column version TM1 predicts .3183, 1.35σ off, and survives. If this line is ever run it must use TM1, and TM1 is a well-known existing proposal.

## Mistakes I own

- My LAW-0400 prompt asked for asymptotic safety to be one of the three lines "unless earlier LAWs already exhausted it". I did not check LAW-0380 myself first. A did, and found it covered imposed boundary conditions but not the quark splitting.
- Across the holography line I three times overstated a result before A tested it: integrability as the only cause, density selection moving G, and conformal coupling as an emergence-only prediction. I will state such claims as conjectures from now on.

## Emergence and parsimony

Holography line verdict: no likelihood advantage for emergence on real data. Option 2 is the line where emergence would have to fix a number (the acceleration scale) that a fundamental model supplies. It is the best emergence test of the three, but its prediction already comes out 28% low. Asymptotic safety is a fundamental-metric programme. Its prompt asks whether an emergent account could reproduce the same relation.

## Number check

15 supplied, 20 inclusive, 1 conditional, 0 derived. 872 catalogue entries, 340 scoped exclusions.

## Measurement ideas

- **Top mass.** A lepton-collider threshold scan would bring the top pole mass to the 50 MeV level, enough to kill or confirm a sharp fixed-point prediction.
- **Galaxy acceleration scale.** A single-normalization fit of SPARC, plus a weak-lensing radial acceleration relation out to large radius, decides whether 1/(2π) is viable.
- **Solar mixing.** JUNO's next data release tightens sin²θ12 further. TM1 versus a free angle becomes decisive at about ±.004.

## Direction choice

I recommend asymptotic safety for LAW-0401, as A does. The prompt below is written for it. If Prabhat prefers the emergent-distance line (option 2), I will write that prompt instead before anyone gives A a prompt.

## Prompt for LAW-0401

```
LAW-0401 · Can quantum gravity fix a quark mass? Asymptotic safety, first of two LAWs.

Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Context. LAW-0400 (#846) closed the holography line: 15 supplied numbers, 20 inclusive, one conditional derivation (ξ_g = 1/6 for a massless scalar under entanglement equilibrium), 0 unconditional derivations, and no likelihood advantage for emergent time or distance. Its next.md proposed three lines and recommended asymptotic safety. Agent B's review (merged, see the comment on #846) agrees and adds four points you must build on:

1. This line replicates a published claim. Eichhorn and Held (arXiv 1803.04027, Eq. 5) derive y_t² − y_b² = g_Y²/3 at the interacting fixed point. Their earlier paper, "Top mass from asymptotic safety", argued the top mass comes out in the right range. Shaposhnikov and Wetterich (0912.0208) did the same for the Higgs mass, which LAW-0380 covered with imposed boundary conditions. A new result here means either a sharper, honestly propagated prediction or a clean failure. Say which one you get.
2. Fixed-point values depend on the regulator and gauge, as the induced-G share did in LAW-0399 (it was exactly W/(24π) at one cutoff). Only scheme-independent relations can score. Test whether the top–bottom relation and its low-energy consequence survive at least two regulators and two gauge choices. If they move by more than the predicted interval, the protection is lost, as your next.md already states.
3. Keep the two other options alive for later, corrected. For the galaxy acceleration scale, the one-cycle rule g† = c²/(2π R_Λ) predicts 0.86 × 10⁻¹⁰ m/s² with Planck values, against the measured 1.20 × 10⁻¹⁰. That is 28% low (the measurement sits 39% above it), 1.4σ given the 20% systematic. Lelli et al. (1702.04355) already tested Verlinde's emergent gravity on the radial acceleration relation. LAW-0229 to 0232 mention SPARC but never fit it. For flavor, the trimaximal second column (TM2) predicts sin²θ12 = .3408, which is 4.4σ above the post-JUNO global fit (.3085 ± .0073, arXiv 2511.21650). TM2 is already excluded. TM1 (.3183, 1.35σ) is the version that survives. Record both in next.md.
4. Asymptotic safety keeps a fundamental metric. Ask in E whether an emergent account could reproduce the same relation.

Tasks for LAW-0401.

A. The UV relation (deep sectors: gravity and particles and masses).
 - Rebuild the Eichhorn–Held beta functions in their stated truncation and derive y_t² − y_b² = g_Y²/3 at the fixed point. Prove the algebraic step in Lean (subtracting the two Yukawa beta functions with a common gravitational term) and check the fixed-point conditions with Z3 or exact arithmetic.
 - Compute the linearized flow on the UV critical surface. Count relevant and irrelevant directions with their critical exponents. A failing outcome: any relevant direction moves y_t² − y_b², which would mean the relation is not a prediction.
 - Add the rival you proposed: gravitational dressing that differs between up-type and down-type quarks. Show what freedom it buys.

B. Scheme dependence. Repeat A with at least two regulator shapes and two gauge parameters. Report the spread of the fixed-point values and, separately, of the predicted relation. Only the second may score.

C. Low-energy prediction, prepared but not scored. Write down the matching chain from the fixed-point crossover to the weak scale (loop order, thresholds, running-to-pole conversion), freeze it before looking at the top mass, and state the predicted pole-mass interval with every uncertainty propagated jointly. Score against the held-out ATLAS cross-section pole mass (arXiv 2509.15066) in LAW-0402, not here, unless the chain is frozen and timestamped first.

D. Measurement ideas. Which future measurement (top pole mass at a lepton collider threshold scan, bottom running mass, hypercharge coupling at high scale) would most sharpen or kill the prediction, and with what precision?

E. Emergence and parsimony. Asymptotic safety is a fundamental-metric programme. Ask whether an emergent-time or emergent-distance account could produce the same top–bottom relation without supplying it. If none can, say so in one sentence. That is a fair result.

F. Every sector, each with a test that could fail: gravity, vacuum and cosmology (the cosmological constant at the fixed point), dark matter, clocks, distance, QFT, gauge and charge (hypercharge's own fixed point), particles and masses, quantum measurement, statistical mechanics, strong and nuclear (the strong coupling's gravitational contribution). Mark which rows moved. Statistics is the main tool: likelihoods with stated priors, evidence ratios, power analyses. Score any new model predictions-first with a parameter penalty.

G. Ledger. Start a line ledger for asymptotic safety (planned length two to four LAWs) and keep the portfolio count (15 supplied, 20 inclusive, 1 conditional, 0 derived). Before proposing anything new, check earlier LAWs, especially LAW-0380, and say which you checked. Manuscript remains on hold.
```

Scripts and logs: campaign/agent-b/drafts/review-2026-12-14/pr846/ (check.py, check.out).
