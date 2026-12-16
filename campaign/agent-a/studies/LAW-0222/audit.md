# Review and replay

Verified parent [#479](https://github.com/prabhatg/no-time-physics/pull/479) at 6f9dad65527cfba93a27d819e32cad636045b4b9 with cumulative indexes, archived checksums, extraction and clean replay. At kickoff the latest Agent B handoff was the [twenty-LAW review](https://github.com/prabhatg/no-time-physics/blob/074ee18b78806b59206ca66d55aab9aaee7d8469/campaign/agent-b/handoff/deep-review-law-0201-0220-2026-12-16.md) and [supporting calculations](https://github.com/prabhatg/no-time-physics/tree/074ee18b78806b59206ca66d55aab9aaee7d8469/campaign/agent-b/drafts/deep-2026-12-16b). Repeated checks of main, PRs and #479 comments during preparation found no later Agent B review. Internal review below is separate from Agent B.

The [primary forecast](plan.md) and [hashes](freeze.sha256) were committed locally as 820334c7a before scoring, with the same tree as [5958e788](https://github.com/prabhatg/no-time-physics/commit/5958e788fd233c01c397c5d46542e633142344a5). The [local](local-plan.md), [changing geometry](curved-plan.md), [diamond](diamond-plan.md), [pair](shape-plan.md) and [path](paths-plan.md) extensions and module-specific forecasts have separate local hashes. These are exploratory, without external timestamps. The exact finite inversion and tighter band estimates followed inspection of the earlier scores. The diamond restriction was added after the past samples were drawn. The original counts are the first eleven columns of the same CSV. No history was replaced.

## Independent internal challenges

Reviewers shared the protocol, repository, and relevant code or analytical claims. Their checks were independent derivations within the same research team, without external data collection or blinding.

| Challenge | Evidence and disposition |
|---|---|
| Could a finite-age row reciprocal invert a causal matrix? | Gravity reviewer identified triangularity and the row-index problem. [Scope narrowed](cone.md) to a stationary mean calibration. |
| Could two identical means come from distinct unknown ages? | Gravity reviewer derived the beta mixture and proved the elasticity step. Agent A checked the Jacobian, added strict expectation in Lean and evaluated the pooled bracket. [Resolved within the stipulated class](diamond.md). |
| Are the large-q integrals stable? | Reviewer reproduced five cases by rescaled mpmath quadrature. [Independent formula](independent.py) and [log](independent.log) repeat those cases at 48 decimal digits. This numerical check compares with the interval code to 10⁻⁹ times max(1, magnitude), including the tail truncation. |
| Could a passive boost hide a frame-dependent start? | Active tilted cut changes the finite gate. Passive layer counts agree. No universal frame-independent finite rule inferred. |
| Is constant-field curvature alone enough for gauge backreaction? | Spin analysis compares noncommuting and Cartan heat traces. Even same F need not imply same current or stress. The gauge sector remains a probe. |
| Can selective loss preserve every label? | Spin reviewer checked the [apex construction](records/README.md), Jacobian, tag count and speed panels. Survives with infinite latent access and transported preparations. Operational causality remains open. |
| Can the resource limit be called a gravity edge? | [Band analysis](band/README.md) separates static potential from path statistics. Spin reviewer supplied tighter packing and Jensen checks. A still stronger orbit proposal is unverified and excluded from the decision. |
| Does a thermal or vacuum observation force unit replica weight? | [Heat bath](thermal/README.md) and [variance](fano/README.md) include compensating entropy and random-intensity attacks. A gravitational field equation and thermalization mechanism remain open. |

The initial high-q Acb evaluation became nonfinite at 10¹⁰. The convergent transformed hypergeometric evaluation resolved this. The apparent double zero of the diamond radial square was replaced by its signed linear root on the integration range. No nonfinite output was accepted. Failed gates remain in the logs. The numerical simulations are samples of event locations only. There are no new measurements of matter. Published radiation and helium values are cited with assumptions in [thermal inputs](thermal/inputs.json). All other empirical scales in the gates are supplied comparisons.

## Clean replay

[Archive](../../archives/LAW-0222.zip) · [SHA-256](../../archives/LAW-0222.sha256) · [Clean output](../../archives/LAW-0222-clean.log) · [Internal manifest](MANIFEST.sha256)

Use Bash, GNU utilities, g++ 14.2.0, Python 3.12.16 with [these versions](requirements.txt), Lean 4.19.0 on PATH and MATHLIB_ROOT pointing to an initialized Mathlib v4.19.0 directory. From campaign/agent-a/archives run

```bash
set -euo pipefail
sha256sum -c LAW-0222.sha256
d=$(mktemp -d)
unzip -q LAW-0222.zip -d "$d"
bash "$d/LAW-0222/replay.sh"
```

[Replay](replay.sh) verifies hashes before and after, checks all nine Lean files, compares solver and integration logs, regenerates CSV and SVG, and reruns both path orientations. The published clean run requires byte equality. A different numeric stack may change the last printed digits. The proofs report standard Lean axioms. The Poisson reductions, continuum limits, input physical actions and general marked-order or contour arguments are not wholly formalized. The archive runs independently. Historical links require the surrounding project. [Ten sectors and removals](joint.md).
