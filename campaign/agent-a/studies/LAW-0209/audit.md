# LAW-0209 · Audit, failed controls and replay

**Recovery.** Checked PR comments, branches and main before proceeding. [Agent B #451](https://github.com/prabhatg/no-time-physics/pull/451) on LAW-0207 was the latest visible external review. The [handoff](https://github.com/prabhatg/no-time-physics/blob/527aa490e91d5a52eea4eff9596a14e49baeb195/campaign/agent-b/handoff/review-pr450-2026-12-16.md) and supporting calculations were read during LAW-0208. Rechecked main 527aa490e91d5a52eea4eff9596a14e49baeb195 and the review branch. No review of #452 was visible during preparation. Both #452 and this work await B's independent review.

Fetched [#452](https://github.com/prabhatg/no-time-physics/pull/452), head 6cf52c59fcb3d4db69ba9bd2ab516bf577b1239a, tree ea57d68e84fb18d716b829850500c123689708c5. Compared the cumulative indexes, verified ZIP aa21e374473e36e7ceb78f55911e43e686dad8ebd7080996ea08efd0ae28f880, extracted in a new directory, reran and compared all outputs and replay log. The [previous review ledger](../LAW-0208/audit.md), 6.60245% cap, old free minimum, positive spectral failures, massive moving and boost failures, order masks, thermal and detector negatives, angular controls, mirror and gauge tests remain under their original hypotheses. No historical evidence or manuscript is replaced.

## Sequence and evidence levels

The initial [forecast](plan.md) and five inherited calculation files precede the main scores. The boundary data are synthetic. The [radial thresholds](critical.md), [tower](tower-plan.md), [event hypothesis](rate-plan.md), [third reading](third-plan.md) and [causal comparison](density-plan.md) have scoped follow-up hashes. The third reading follows the two-energy result. The tower construction follows the inverse-propagator rival, the logarithmic argument follows the reviewer's challenge, and the density comparison follows the budget fit. The additional energy split follows an inconclusive bound. These extensions are exploratory relative to the first forecast. Input hashes protect the record but are not independent time stamps. No new experimental measurements are claimed.

- **Proved substeps.** Eight Lean files, 35 theorem declarations. [Match](Match.lean) checks finite positive aggregation, normalization and inequalities. [Shell](Shell.lean) checks finite weighted summation, cumulative bounds and integer exponent implications. Its integer statements describe cleared comparisons. The shell solver also checks the real power inequalities. Other files cover discrete signal identities, spin coefficients, group counts, spectral and metric constraints, graph and mirror calculations. Read the statements for the exact hypotheses.
- **Certified checks.** [Z3 and SymPy](algebra.py) test polynomial exclusions, signs, derivative and resolvent formulas. [Shell](shell.py) tests local thresholds. Arb/Acb encloses the specified functions, brackets, radial residual bounds, real and complex boundary poles and thresholds. The scripts implement the formulas in the reports. Interval widths cover arithmetic at supplied inputs. They exclude observational error and omitted physics.
- **Analytical arguments.** Positivity of the continuum limit, grouping, self-adjoint boundary equations, Hardy comparisons, summability, Wick or sheet choices, response to gravity and physical interpretations are reasoned arguments with checked components. No formal construction of interacting QED, a dynamical metric, or a full continuum no-go theorem in Lean is claimed.
- **Numerical evidence.** Independent radial shooting, synthetic erasure and finite history panels, plus numerical contributions quoted in the modules, are marked separately. Exact sample classifications do not imply population guarantees. External input sources and assumptions are linked in [radiation](radiation/README.md), [charges](charges/README.md) and [scattering](scattering.md).

## Six internal adversarial reviews

The reviewers worked separately in the shared workspace from the same prior checkpoint. They knew the physical aims, prior calibration and their assigned challenges. They could inspect shared code. This is independent internal derivation and criticism, with correlated inputs. Agent B is external to these checks.

| Challenge | Evidence and disposition |
|---|---|
| Does a positive inverse photon at the measured pins fix its UV behavior? | [Three exact rivals](rival/README.md) preserve Thomson and five readings. Two have zero bare fraction and disagree on collapse. The extension matches integrated stress by changing the filter, with extra rows needed to respect the cap. Scope limited. |
| Does binding and the pole derivative fix finite stress? | [Independent core construction](stress/README.md) from a common Coulomb exterior matches the pole and derivative. Fourth-order stress differs. Omitting a surface term fails integrated balance. The reviewer also checked the shell argument and supplied the logarithmic refinement. |
| Can a calibrated charge determine the hard vertex? | [Radiation](radiation/README.md) reconstructs a published one-loop formula, finds a common-factor rival within 1% and supplies a ratio test and a four-current counterexample. The action-level match stays open. |
| Can the charge table evade the ceiling? | [Alternative assignment](charges/README.md) changes a charge with common filtering, confronting production and running. It leaves the old unit ceiling intact. The reviewer then independently audited the ODE and threshold code. A displacement-error correction was incorporated. |
| Are the two references physically independent? | [Finite signals](records/README.md) include link and common losses, boosts and separate erasures. A hidden delay and phase survive. Smooth switching fails all 21 old thermal cases. No emergent units. |
| Can the color test reach every old sink and prove a mirror gap? | [Flow and spectral witnesses](color/README.md) give a one-slot obstruction and a two-slot construction with chosen sinks. A dark mode defeats a full-gap conclusion. |

**Corrections before packaging.** The initial scattering call selected the incoming square root on the positive axis. The positive-imaginary check failed, and conjugation now implements the outgoing lip. A fixed bare radius parameter flips a decision, motivating the physical on-shell recalibration. The first ODE draft omitted the highest coefficient left by multiplication by y on nonzero Yukawa steps. The final residual includes it. The reviewer required separate integration of displacement jumps at midpoint resets. The displayed thresholds survived both corrections. Direct excessive bisection of the tower multiplier reached interval overlap. The final code uses verified endpoints and stops wave bisection on overlap. The first S split was inconclusive and is printed alongside the refinement. The modified charge table, new paths, zero thermal repairs and full-induction contact misses are preserved. The hard amplitudes use published matching, independently of the new spectra. The synthetic loss lead and thermal channel are not measured photons.

## Replay

With Python 3.12.16 on Linux, Bash, coreutils, Lean 4.19.0 and [pinned requirements](requirements.txt), copy the archive and checksum from campaign/agent-a/archives into a fresh directory. Run

```sh
sha256sum -c LAW-0209.sha256
unzip -q LAW-0209.zip
bash LAW-0209/replay.sh
```

The [driver](replay.sh) checks the manifest before and after and invokes all six modules. It limits numerical libraries to one thread and byte-compares the deterministic logs and tables. The clean replay log is next to the ZIP. All replay inputs are included. Historical Markdown links resolve in the repository. Any differences on other platforms require inspection.

**Strongest remaining falsifier.** A relativistic microscopic completion that retains finite positive magnetic weight, common gravitational stress and exact induction while evading the static instability would identify which physical premise of the reduction fails. The experiment must determine the short-range coupling without fitting the binding or the decay rates.
