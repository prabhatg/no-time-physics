# Review, scope and replay

## Sequence of work

Verified parent [#475](https://github.com/prabhatg/no-time-physics/pull/475) at 97308b63612564f10b87bc31ca321ec2c73555ca against its checksummed ZIP, extracted files and a clean replay including Lean. The most recent Agent B review at kickoff was [#473](https://github.com/prabhatg/no-time-physics/pull/473). The [initial plan](plan.md), [frozen inputs](freeze.sha256) and inherited spectrum code were committed locally as 8315ed8fd and published with the same tree in [94288773](https://github.com/prabhatg/no-time-physics/commit/9428877377e6776a93d1b6d412f86e5c24923842). No random draws or physical observations are used for the new scoring. The continuum probabilities are model predictions.

Two Agent B reviews arrived during the study. We checked the PR comments and the merged reviews. B's environment did not compile the Lean proofs. B has not reviewed the new results.

* [LAW-0219 review #476](https://github.com/prabhatg/no-time-physics/blob/563b09d1d49e8fe884991ded16e89537b1cd1e87/campaign/agent-b/handoff/review-pr474-2026-12-16.md) and [support](https://github.com/prabhatg/no-time-physics/tree/563b09d1d49e8fe884991ded16e89537b1cd1e87/campaign/agent-b/drafts/review-2026-12-14/pr474) prompted the [invariant-thinning and weak-field analysis](boost.md). Retain the n=64 correction to 1.36417×10²⁰.
* [LAW-0220 review #477](https://github.com/prabhatg/no-time-physics/blob/9dec3adbe4c0569fae709507964cbd110d39f5bc/campaign/agent-b/handoff/review-pr475-2026-12-16.md) and [support](https://github.com/prabhatg/no-time-physics/tree/9dec3adbe4c0569fae709507964cbd110d39f5bc/campaign/agent-b/drafts/review-2026-12-14/pr475) prompted the [reciprocity challenge](swap.md), [constant fields](target/README.md), [electric loop](electric/README.md) and [tile counterexample](tile/README.md). The earlier reply on #475 anticipated the formal w g² cancellation. The finite dynamical example tests the objection that one could have used different forward and reverse couplings.

The [relay](relay-plan.md), [boost](boost-plan.md), [swap](swap-plan.md), [octave](octave-plan.md) and module plans have independent local hashes, without external timestamps. Treat them as exploratory. The two-residue idea followed the tile challenge. The 1/16 thinning, full octave calibration and subsequent [7/3 count audit](counts.md) were developed after estimating the exponents. No claim of preregistration is made for those deductions. The original 1/4 design and its failed sufficiency bound remain visible.

## Independent internal checks

Five internal reviewers worked separately from Agent B. The routing reviewer found the reset failure and a continuation-bit alternative, then developed the marked counterexample and angular overlap bound. A second reader independently attacked the counterexample. This caught the need to discard individual first-leg depth gates before rotation averaging and to split the two residue orientations. The second reader checked the ordinary pair estimates and supplied the higher count-moment argument. Separate reviewers derived current and electric comparisons, noncommuting color and the closed retarded targets, and all-site records with loss. We combined the continuous weighting and root-transfer bounds with these tests. The independent checks used the inherited spectrum and chart laws. They cannot verify those shared assumptions by agreement alone.

The [reset](attack/README.md), [loss](records/README.md) and [stress](swap.md) rivals survive the stated restrictions. The initial weak-field length-only cap .15932 was inconclusive and was improved by using the return endpoint. The .01 shell misses its unit gate. The finite preparation bound is too large for practical use. The new mixing constructions use different profiles and access rules. A shared event-level vacuum and gravitational source remain missing.

## Machine proof map

P means a theorem checked by Lean and Mathlib v4.19.0. C means exact algebra, Z3 or an Arb enclosure for the stated reduction. A means an analytical derivation outside Lean. Rounded predictions refer to the adjacent calculations. A label A/P/C never denotes a kernel proof of the whole physical model.

| File | Theorems | Proved steps |
|---|---:|---|
| [Layer](Layer.lean) | 4 | Factorial domination and integrated power from term bounds |
| [Shell](Shell.lean) | 5 | Radial comparison, logarithmic integral, test and variance inequalities |
| [Swap](Swap.lean) | 9 | Coupling, integer rival, hidden direction, proper-time comparison and integral |
| [Boost](Boost.lean) | 6 | Null rotations, finite dual orbit exclusion and Bessel bound |
| [Octave](Octave.lean) | 6 | Full-band support, log integral, gains, exponents and summability |
| [Delay](attack/Delay.lean) | 11 | Missing chords, routing, traffic, discounted paths and bit |
| [Tile](tile/Tile.lean) | 10 | Annulus and arbitrary positive measure integral, residues and angle bounds |
| [Cut](current/Cut.lean) | 8 | Regulated Ward integral, improper current sum rule and rival reductions |
| [Poles](electric/Poles.lean) | 8 | Electric poles, normalization, moment integral and trace reduction |
| [Schwinger](target/Schwinger.lean) | 7 | Series, limiting and finite iteration identities and excited level |
| [Color](color/Color.lean) | 9 | Connection comparisons and heat inequalities |
| [Superpose](records/Superpose.lean) | 9 | Countable layer variance, cuts, audit and visibility |
| Total | 92 | No admitted proofs |

The full lattice unfolding, mixing, compact second and higher moments, Fourier completeness, angle-conditioned multiplicities, distributional PDE arguments, determinant interpretation, analytic continuations, instrument models and physical interpretation are analytical. The main Lean builds needed explicit factorial rewrites, integrability hypotheses, polynomial normalizations and removal of redundant goals. The subnotes record local failures and revisions. No result uses a substituted Lean executable.

## Clean replay

The [ZIP](../../archives/LAW-0221.zip), [SHA-256](../../archives/LAW-0221.sha256) and [clean log](../../archives/LAW-0221-clean.log) accompany the [internal manifest](MANIFEST.sha256). Use Bash, GNU utilities, Python 3.12.16 with [pinned packages](requirements.txt), Lean 4.19.0 on PATH and MATHLIB_ROOT set to the initialized Mathlib v4.19.0 directory. From campaign/agent-a/archives run

```bash
set -euo pipefail
sha256sum -c LAW-0221.sha256
d=$(mktemp -d)
unzip -q LAW-0221.zip -d "$d"
bash "$d/LAW-0221/replay.sh"
```

The [driver](replay.sh) checks hashes, compiles each theorem file, reruns the solver and interval programs, regenerates the [figure](figure.svg) from the current log and compares outputs byte for byte. The scripts need no previous archive. Historical links use the surrounding checkout. [Ten sectors](joint.md) · [Next](next.md).
