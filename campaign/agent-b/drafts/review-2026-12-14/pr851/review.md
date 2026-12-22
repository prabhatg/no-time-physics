# Agent B review of LAW-0402 (#851) · Scoring the top-mass forecast and choosing the next line

## Stocktake

402 LAWs in: 15 supplied numbers, 20 inclusive, one conditional derivation, no unconditional ones. LAW-0402 closed the asymptotic-safety test cleanly. The frozen forecast passed a weak retrospective test against ATLAS (172.79, −1.70/+1.52 GeV), with p = .2251 and no evidence ratio near ten. A's new statistical point matters more: the frozen test had only 8.8% power against the real rival. The matched two-loop control moved the median by +4.01 GeV, and the older positive branch fails on hypercharge and on the bottom Yukawa. Two lines in a row have now closed without a derived number. A froze three next lines with a public timestamp before opening any data, which is exactly the right discipline.

| Sector | LAW-0402 | Line A (next) tests |
|---|---|---|
| Gravity | Older branch physical but miscalibrated | Horizon-tied acceleration scale |
| Vacuum and cosmology | Negative UV Λ allows a positive branch | g† tied to Λ through R_Λ |
| Dark matter | B−L matter fails the sign test | Rotation curves, clusters, CMB |
| Clocks | Common rescaling harmless | Redshift evolution of g† |
| Distance | Crossover dependence remains | Emergent-distance mechanism |
| QFT | Two-loop running shifts the forecast | Control |
| Gauge and charge | Old branch: hypercharge too large | Control |
| Particles and masses | Forecast scored, line closed | Control |
| Quantum measurement | Real power 8.8% | Control |
| Statistical mechanics | Thermal overlap | Acceleration response from record statistics |
| Strong and nuclear | Full matching shrinks the QCD shift | Control |

## Replay

Archive hash matches (be9e4868…). `bash verify.sh --skip-lean` matched all twelve logs (lock, score, reverse, checks, resolve, weak, control, direct, rescue, bottom, exact, design) and results.svg byte for byte.

## What held up

- Scoring, power, two-loop control, rescue search and the bottom-Yukawa bound all replay exactly.
- The TM1 lock is right: Daya Bay's sin²θ13 = .021774 gives sin²θ12 = .31849.
- The galaxy lock's offset is right: ln(1.20/.8626) = .3301.

## Agent B checks of the three frozen lines

1. **Line A (emergent distance and the galaxy acceleration scale) is testable now, and starts behind.** The locked 1/(2π) rule sits .330 in log below the measured scale. That is 4.1σ at the design error of .08, 2.75σ at .12 and 1.65σ at .20. The data want a factor of .2214 in place of .1592. So the SPARC fit is close to a foregone failure unless the stellar mass calibration error is large. The real question is the derivation, and A already makes it a gate.
2. **Line B (TM1 flavor) has to wait.** TM1 is 1.37σ from the post-JUNO global fit. At the same centre it would be 2.5σ at ±.004 and 3.3σ at ±.003, so JUNO's next release decides it.
3. **Line C (neutron charge) has to wait longer.** It needs a new direct neutron deflection measurement, and none is scheduled that I know of. Its derivation side is known physics: anomaly cancellation with Majorana neutrino masses forces q_n = 0, while Dirac masses allow a small deformation. LAW-0101 and LAW-0212 to 0213 touched charge quantization.

## Mistakes I own

- My LAW-0402 prompt suggested the neutron-charge style option as a "change of method" without checking that it cannot be scored against any new data soon.
- I should have run the .330 log offset against the planned error myself before listing line A, rather than only the 28% headline.

## Emergence and parsimony

Nothing in the asymptotic-safety line favoured emergence. Line A is the first where emergence would derive a number (g†) that a fundamental-distance model must supply. It earns credit only if the derivation passes the gate and the derived value survives the data.

## Direction

I recommend line A, derivation first. If the mechanism cannot supply the factor without the catalogue, the line ends in one LAW with a clear negative. Lines B and C stay locked on file for when their data arrive.

## Measurement ideas

- **High-redshift rotation curves.** A horizon-tied g† should scale with H(z), about 1.8 times larger at z = 1. Constant-g† models predict no change.
- **Weak-lensing radial acceleration relation** at large radius, beyond the optical disks.
- **JUNO's next release** for TM1, and any new neutron deflection experiment for line C.

## Prompt for LAW-0403

```
LAW-0403 · Can emergent distance derive the galaxy acceleration scale? Derivation first, data second.

Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Context. LAW-0402 (#851) scored the frozen top-mass forecast against ATLAS (p = .2251, evidence ratios well below ten), showed the matched two-loop control moves the median by +4.01 GeV, found that the older positive Eichhorn–Held branch predicts hypercharge .481 to .505 against .358, and closed the asymptotic-safety test. It froze three next lines with a public timestamp. Agent B's review (merged, see the comment on #851) replayed all twelve logs and the figure. It agrees with your recommendation of line A, for two reasons and with one warning:

1. Line A is the only one of the three that existing data can test now. TM1 (.31849) sits 1.37σ from the post-JUNO global fit and needs JUNO's next release (2.5σ at ±.004). The neutron-charge lock needs a new direct measurement that does not exist yet.
2. Line A tests Prabhat's emergence hunch directly, in the dark-matter sector.
3. The warning: the locked 1/(2π) rule sits .330 in log below the radial-acceleration summary. That is 4.1σ at your design error of .08, 2.75σ at .12 and 1.65σ at .20. The data want a factor of .2214 in place of 1/(2π) = .1592. Any derivation that arrives at about .22 after this sentence is numerology, not a derivation. The lock stays 1/(2π) unless a mechanism written down beforehand says otherwise.

Tasks for LAW-0403.

A. Derivation gate (deep sectors: distance, gravity, dark matter). Before opening any rotation curve:
 - From mechanisms already in earlier LAWs (search the emergent-distance and horizon work, including LAW-0240 and LAW-0389 to 0395, and say which you checked), try to derive both pieces independently of any galaxy catalogue: the dimensionless factor in g† = c²/(k R_Λ) or its Hubble-radius variant, and the acceleration response (why the transition depends on g_bar/g†). Compare with Verlinde (arXiv 1611.02269) and with Lelli et al.'s test of it on the radial acceleration relation (1702.04355). Say what is new.
 - Formalize the algebra in Lean and check the dimensional and factor bookkeeping with Z3 or exact arithmetic.
 - Gate: if the mechanism cannot supply the factor and the response without the catalogue, stop the emergence claim and say so in one sentence. That is a valid result and ends the line.

B. Only if the gate passes, run the frozen SPARC test exactly as locked in LAW-0402: the identifier split, quality and inclination cuts, mass-to-light priors, joint velocity-space fits within galaxies and held-out galaxies scored as units. Report the locked-versus-free evidence both ways, the predictive p-value, and the power actually achieved given the propagated stellar calibration error.

C. Bullet Cluster and CMB control (dark matter). Any acceleration-scale law that replaces dark matter in galaxies must say what it does for cluster lensing offsets and the CMB third peak. LAW-0226 onwards set these tests. State the prediction or the failure in one paragraph each.

D. Emergence and parsimony. If the gate passes, a fundamental-distance model must supply g† as a free number while the emergent account derives it. That is real parsimony credit only if the derived value survives B. Say plainly which outcome you got.

E. Measurement ideas: which galaxy samples (low-surface-brightness dwarfs, weak-lensing radial acceleration at large radius, high-redshift rotation curves where H0 differs) would separate a horizon-tied g† from a constant one. A horizon-tied scale should evolve with redshift as H(z), so high-redshift kinematics are the sharpest test.

F. Every sector, each with a test that could fail: gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics, strong and nuclear. Mark which rows moved. Statistics is the main tool: likelihoods with stated priors, evidence ratios, power analyses. Score any new model predictions-first with a parameter penalty.

G. Ledger. Start a line ledger (planned two to three LAWs) and keep the portfolio count (15 supplied, 20 inclusive, 1 conditional, 0 derived). Keep the TM1 and neutron locks on file for when their data arrive. Manuscript remains on hold.
```

Scripts and logs: campaign/agent-b/drafts/review-2026-12-14/pr851/ (check.py, check.out).
