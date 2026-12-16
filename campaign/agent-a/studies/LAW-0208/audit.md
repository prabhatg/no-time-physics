# LAW-0208 · Evidence and challenges

**Recovery.** Verified [LAW-0207 #450](https://github.com/prabhatg/no-time-physics/pull/450) at 7a47f112130e9e757b13983e31a977620149e91d, tree b0202b01d91fcbf5e5346569a61c95142a452f2b. The live and versioned indexes agreed. Verified ZIP SHA-256 9129f8b09935e829137a4b647d69030c3b451703c4305055b55d08793a22bfb0, compared a separate extraction and reproduced the prior replay.

**Review timing.** The latest review visible at startup was [#449](https://github.com/prabhatg/no-time-physics/pull/449), main 924245d1214f8ccb6f4cbcaa6c6cb230ea5f1fbd. [#451](https://github.com/prabhatg/no-time-physics/pull/451) arrived during the work. Fetched the review branch 164e779e895096b6342cacbb8d47eda50fc2e0f2 and main 527aa490e91d5a52eea4eff9596a14e49baeb195. Read the [handoff](https://github.com/prabhatg/no-time-physics/blob/527aa490e91d5a52eea4eff9596a14e49baeb195/campaign/agent-b/handoff/review-pr450-2026-12-16.md) and [calculations](https://github.com/prabhatg/no-time-physics/tree/527aa490e91d5a52eea4eff9596a14e49baeb195/campaign/agent-b/drafts/review-2026-12-14/pr450). Agent B verified #450 and withdrew the equal-width interpretation. Their request for a physical photon became a separate follow-up here. Agent B has yet to review LAW-0208.

**Forecasts.** The first commit records [the massive branch](plan.md) and input hashes. The old calibrations and prior scores were known. The six internal reviewers had the shared research workspace and old sources. They independently challenged specific claims and froze their own subtests. They are separate calculations with shared assumptions. The [infrared repair](infrared.md) follows a failed slope. The [photon](atom-plan.md), [electron](budget-plan.md), [muon](mu-plan.md), [production](production-plan.md), [split](split-plan.md), [stress](joint-plan.md), [ceiling](ceiling-plan.md), [stability](stability-plan.md) and [two](improve.md) [refinements](multiscale.md) follow the first freeze. Local hashes preserve the protocols but cannot independently date them. All subsequent extensions are exploratory relative to the initial forecast. In particular the split quark proxy was chosen after observing the common-mass failure. The experimental comparisons are retrospective.

## Independent internal attacks

| What was provided and challenged | Disposition |
|---|---|
| Massive soft calibration and old finite pair, then photon comparison | [Pair](pair/README.md) finds sensitivity to subtraction and a failed moving fit. [Independent spin amplitudes](pair/ps/README.md) support known leading rates and expose open light decays. Interacting boosts remain open. |
| Same screened inverse and a metric probe | [Stress](stress/README.md) differentiates the coupled system, checks direct integrals and finds a large omitted-mixing error. Forward mass follows conditionally. A curvature coupling remains free even after elastic matching. |
| Soft and four finite readings, plus B's historical witness | [Rival](rival/README.md) finds different positive spectra at the same readings, bounding the width. [Old minimum](rival/sharp/README.md) tightened, B's last digits adjusted. Equality remains excluded. |
| Passive retuning and entropy with known calibration | [Induction](induction/README.md) obstructs a 1% repair at fixed continuum. [Density](induction/density/README.md) constructs unbounded rates and limits the no-go to finite readings or nonzero uniform absolute tolerance. |
| Massive pole, records and apertures | [Operational review](order/README.md) varies preparation, finds no common information rapidity and no repairs among B's 21 thermal failures. No calibrated apparatus derived. |
| Color Hamiltonian, retained paths and detector rules | [Color](color/README.md) identifies a conditional weak-flux compensation and a residual symmetry constraint. [Selectors](color/records.md) reach all histories only with a new communication rule. Randomization requires calibrated, independent losses. |

The joint lightest-mass optimization, UV stability bounds and interpretation of direct production are Agent A's synthesis and self-checks. Shared code includes the previous pole and tower, seed generators and the common visible-mass table. Reuse of identical charge, filter, mass and geometry calibrations does not provide statistically independent evidence.

## Formal scope and corrections

- **Proved.** The 13 Lean files contain 49 theorem declarations. [Screen](Screen.lean) checks cleared Ward differences, positivity and contact budgets. [Vacuum](Vacuum.lean) checks integer balances. [Ground](Ground.lean) checks the cleared energy criterion and residue accounting. Reviewer modules check additional discrete identities. The statements, hypotheses and logs specify the actual formal scope.
- **Certified.** Z3 checks polynomial identities, excluded alternatives and finite bounds. SymPy, exact arithmetic and Arb/Acb handle matrix and analytic evaluations at the stated inputs. See [formal](formal.py), [atom](atomcheck.py), [mass](ceiling.py), [stability](stability.py), [refinements](improve.py) and the module reports. The charge primitives are checked against integration. The inherited 192-bit precision was insufficient for some tiny thresholds and cancellations. The main line resets precision to 640 bits. Direct integration avoids loss of precision in the changed high-threshold electric term.
- **Numerical.** Discretized density and inclusive widths, finite sampling and extrapolations carry no general interval guarantee. The direct grid missed most of the inverse second moment. Preserve [failed mesh](measure.log) and [logarithmic repair](corrected.log). The coarse moving pair changes a residue verdict. The first single-scale stability estimates at η=.0001 are inconclusive, retained alongside the sharper bounds. Early Lean arithmetic and rewrite errors were fixed before using the lemmas. The compiler proves no Hilbert-space construction, continuum field dynamics, regulator removal, physical detector law or empirical prediction.
- The pair threshold plan's Planck convention is corrected to **unreduced** for the conversion here. The CLEO reference is Table VII. The earlier 6.60245% cap, 1.07739086249% floor, common-coupling exclusion, angular, lattice, mirror and apparatus failures remain under their original hypotheses. See [previous checkpoint](../LAW-0207/README.md). No old evidence or manuscript is edited.

## Reproduction

Use Linux, Bash, coreutils, Python 3.12.16, [requirements.txt](requirements.txt), Lean 4.19.0 on PATH. From campaign/agent-a/archives, copy LAW-0208.zip and LAW-0208.sha256 into a fresh directory and there run

```sh
sha256sum -c LAW-0208.sha256
unzip -q LAW-0208.zip
bash LAW-0208/replay.sh
```

[Replay](replay.sh) verifies the manifest before and after, checks frozen inputs, replays formal checks and compares deterministic outputs byte for byte with single-thread numerical libraries. Run the scripts with the pinned packages. Differences on other platforms need examination before accepting them. The clean log and archive checksum are siblings of the ZIP. The extracted study is sufficient for the replay. Historical links refer to the repository.

**Strongest unresolved falsifier.** Use one gauge-invariant regulator to predict a physical scattering subtraction, binding, complex annihilation pole and stress without fitting a new contact to the bound state. A surviving rival or a failed limit would defeat the claimed sufficiency of a common induced spectrum.
