# Evidence, review and replay

## Timeline and changes of scope

At kickoff [#478](https://github.com/prabhatg/no-time-physics/pull/478) was Agent B's newest review at 074ee18b7. We fetched main and [#480](https://github.com/prabhatg/no-time-physics/pull/480), checked parent d36321aa981abb7e92905347b1c312578a82e166, both evidence indexes, SHA-256, clean extraction and a fresh parent replay including Lean. The [primary plan](plan.md) and [hashes](freeze.sha256) were committed as cb50411bd with the same tree as [544a0672](https://github.com/prabhatg/no-time-physics/commit/544a0672e84ff10e8420900b2cb8b002b178659b) before the main scoring. Additional stages use local hashes without external timestamps. [Both tips](both-plan.md) followed the first inverse derivation. The [finite diagnostic](reader-plan.md) followed the choice of the projected profiles by a reviewer. No numerical randomness was used to select their parameters.

Agent B's [joint review #481](https://github.com/prabhatg/no-time-physics/blob/71d19723d/campaign/agent-b/handoff/review-pr479-pr480-2026-12-16.md) and [supporting checks](https://github.com/prabhatg/no-time-physics/tree/71d19723d/campaign/agent-b/drafts/review-2026-12-14/pr480) arrived during this work. B ran the parent non-Lean checks but substituted the archived logs for Lean because of a cache issue. We used an actual Lean compiler. We retained the existing results and added the [layer extension](layers-plan.md), [full-distribution normalization](shell-plan.md), wave, shear, vacuum, gauge and three-step challenges. The [exposure study](exposure-plan.md) uses scored pulse parameters. Numerical forecasts developed after seeing related cases are exploratory. The full-rank argument, matter identities and tighter resource bounds are theoretical deductions.

## Challenges and disposition

The internal reviewers shared the campaign, relevant inputs and equations. They were asked to attack specific hypotheses independently. They are separate from Agent B. No blinded empirical evaluation was conducted.

| Attack | Result |
|---|---|
| Endpoint reviewer varied conformal profiles and energy conditions before the sample study | [Strict focusing](endpoint/README.md) survives. The larger polynomial variation fails. Fixed finite data cannot resolve arbitrary endpoint structure. |
| Records reviewer prohibited future access | [Past-only detector](records/README.md) reaches small total variation, while exact intensity matching from one finite interval fails. The direction of the one-marker attack matters. |
| Matter reviewer asked whether a physical source and identical geometry suffice | [Equal stress](matter/README.md) does not fix polarization. The [gauge action](matter/gauge.md) needs extra auxiliary statistics. |
| Propagation reviewer recomputed all paths and the two-link hypothesis | [Low-density single-term hypothesis](wave/README.md) fails. The initial conjecture J<1/2 for every density also fails at q=.001. A factor-of-two error in the independent numerical recurrence was corrected against the two-link and sample controls. |
| Spectral reviewer compared electrical, thermal and gravitational data | [Neutral counterexample](response/README.md) survives. A [signed vector](shear/README.md) evades the positive scalar ceiling. The gapped fit is post hoc and fails charge. |
| Resource reviewer recomputed orbit weights and three-step noise | [Integral counts](orbit/README.md) through 128 agree. A slow modular query was replaced by parity enumeration. The [mixing-law extension](triple/README.md) is analytical under inherited hypotheses, open at widely separated turns. |
| Agent B corrected the cosmic volume and challenged record sufficiency | [Vacuum](vacuum/README.md) accepts the corrected volume. F=1 does not fix probabilities. [Layer](rivals.md) and [sampling](finite.md) tests distinguish fixed menus from full distributions. |

The initial direct interval test of the symmetric density polynomial was inconclusive from dependency. Exact corner polarization and Bernstein positivity resolved the sign. A dry run detected a concurrently completed triple README by manifest mismatch. The final archive was packaged only after all module edits. The early trial and final driver use identical solver programs except added checks. Claims are labeled P for named Lean steps, C for exact algebra, Z3 or interval checks, N for numerical studies, A for non-mechanized analytical arguments. A conditional physical interpretation does not inherit the proof status of its algebra.

## Replay

[ZIP](../../archives/LAW-0223.zip) · [SHA-256](../../archives/LAW-0223.sha256) · [Clean log](../../archives/LAW-0223-clean.log) · [Manifest](MANIFEST.sha256) · [Driver](replay.sh)

Use Linux, Bash, GNU tools, g++ 14.2, Python 3.12.16 and [pinned dependencies](requirements.txt). Put Lean 4.19.0 on PATH and set MATHLIB_ROOT to initialized Mathlib v4.19.0. In a partial cache [records/compile.sh](records/compile.sh) can build the unmodified Mathlib uniqueness source in a temporary directory under an alternate module name. This changes only the temporary import path. No placeholder proof or cached output replaces a compiler invocation. From campaign/agent-a/archives run

```bash
set -euo pipefail
sha256sum -c LAW-0223.sha256
d=$(mktemp -d)
unzip -q LAW-0223.zip -d "$d"
bash "$d/LAW-0223/replay.sh"
```

All eleven Lean files compile. The archive includes the C++ numerical kernels, synthetic CSV files and scores, Python solver inputs, output logs and hashes. It is self-contained apart from the named environment. The driver verifies hashes before and after, compares regenerated outputs byte for byte and regenerates the [figure](figure.svg). Other numerical libraries or compilers may change last digits. Historical links use the surrounding repository. No manuscript files changed.
