# Audit and replay

Parent [LAW-0238 #513](https://github.com/prabhatg/no-time-physics/pull/513) at 13dc712b7c2f9ba2bd01d026bc15ca87ab7c56cf. At kickoff [#512](https://github.com/prabhatg/no-time-physics/pull/512) was the latest review. During work [#514](https://github.com/prabhatg/no-time-physics/pull/514) and the #513 comment arrived. The individual handoff file was empty at de0d14ca8. The [detailed prompt](https://github.com/prabhatg/no-time-physics/blob/de0d14ca8/campaign/agent-b/drafts/review-2026-12-14/pr513/prompt239.txt), PR summary, independent output and replay differences were available. The [response](review514.md) preserves that distinction. No external review of LAW-0239 is assumed.

[Initial design](plan.md) followed early exploratory calculations. The independent substudies retain their own design hashes, including later extensions. The repair, higher count exposure, spectroscopy, [monitor](monitor.md), toy pair rate and conditional switch fits are exploratory. A hash here identifies content, not a timestamp or preregistration. No random seeds or stochastic simulations are used.

## Challenge ledger

Internal reviewers received the parent conventions, candidate actions and requested stress tests. Additional requests after #514 used the reported cases. No claim of blinded replication is made.

| Objection | Independent check and disposition |
|---|---|
| Can a different density fit the same count data? | [Mathematical inversion](counts/README.md) recovered two ages and a separate arm in one restricted family. A turn, losses, rescaling and hidden future stress survive. |
| Does the smooth matter reduction lose a mode? | [Microscopic reviewer](fields/README.md) found a faster characteristic even at exactly balanced trace. A bare contact or zero linear coupling changes the theorem. |
| Does the free surface stay regular? | [Stellar reviewer](star/README.md) integrated 16 hydrostatic controls and found divergence in the first action. [Moving-boundary analysis](star/repair.md) uses a different weak theory, vacuum outside and explicit response truncation limits. No transfer of the old angular threshold to this star. |
| Is vacuum energy removed? | [Vacuum reviewer](vacuum/README.md) separated relabeling the constant from moving between phases. Induced curvature can change the first model's pole signs. |
| Can one thermal trace select cold matter? | [Plasma reviewer](sky/README.md) tested two hot epochs and independently compared expansion, growth and tensor gains. The [switch](switch.md) retains the radiation failure. |
| Is coherent scalar matter predicted? | [Dynamical reviewer](repairsky/README.md) matched the expansion while changing scalar initial data and also reversed a finite source. The synthetic high-temperature window is not precision thermodynamics. |
| Do the added force and records identify the model? | The [laboratory fit](lab/README.md) reuses the parent mask code, data and independent gains. [Quantum instrument](quantum.md) and [thermodynamics](material.md) are added conditional controls. Neither is a full detector bath or gravitational production amplitude. |

## Reproduce

Use Linux, Bash, Python 3.12.16, the pinned [Python packages](requirements.txt), Lean and initialized Mathlib v4.19.0. Run from the extracted LAW-0239 directory.

```bash
python -m pip install -r requirements.txt
export MATHLIB_ROOT=/absolute/path/to/mathlib4
bash replay.sh
bash replay.sh --skip-lean
```

The second invocation checks the archived Lean output without compiling. The ZIP includes the tests and numerical inputs. Relative references to older studies and the optional compatibility run require a repository checkout. No downloads occur during replay.

[Volume](Volume.lean), [Matter](fields/Matter.lean) and [Sky](repairsky/Sky.lean) contain 23 Lean statements with axiom listings. These cover reduced implications, identities and signs. The action principle, analytic limits, energy estimates and quantum instrument require the accompanying arguments. Z3 4.15.4 checks 52 inconsistent systems and 21 satisfiable controls in the saved logs. Satisfiability refers to encoded constraints. Physical examples and limitations are discussed per module. No unknown solver outcomes count as passes. SymPy checks identities and Arb checks specified interval bounds. Floating-point fits, quadratures and integrations remain numerical. In particular no theorem establishes a complete gravitational or quantum theory.

[Comparator](compare.py) checks the changed-line fixtures extracted from Agent B's [range](https://github.com/prabhatg/no-time-physics/blob/de0d14ca8/campaign/agent-b/drafts/review-2026-12-14/pr513/replay-0238.out) and [shares](https://github.com/prabhatg/no-time-physics/blob/de0d14ca8/campaign/agent-b/drafts/review-2026-12-14/pr513/shares-replay.out) diffs, including 9 and 41 changed rows. In the checkout run **bash compatibility.sh** to rerun both LAW-0238 models against the intact historical logs. This preserves the parent archive. Legacy tolerances are relative 5×10⁻⁵, absolute 10⁻¹² except 10⁻⁸ on relerr diagnostics. New lab, star and repaired thermal logs use relative 10⁻⁶ with an absolute 10⁻¹² allowance on lab dchi rows. Auxiliary sky uses 10⁻⁷ relative and 10⁻¹² absolute. Text decisions, solver results and negative controls are checked separately. The local environment used SciPy 1.17.0. The 1.18.1 drift fixtures came from Agent B. No claim of a second local installation.
