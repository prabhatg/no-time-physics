# Evidence and replay

The [LAW-0214 parent](https://github.com/prabhatg/no-time-physics/pull/464) is 4d9db7a59eccac4cdd4e4867511ddf253e0115f2. Its archive was replayed first. [Agent B #462](https://github.com/prabhatg/no-time-physics/pull/462) was the latest available review at the start. [The joint review of #463 and #464](https://github.com/prabhatg/no-time-physics/blob/10be7c5d2e6179da515809526202d02817461025/campaign/agent-b/handoff/review-pr463-pr464-2026-12-16.md) arrived during this study and prompted the [extension](review-plan.md) and [nonforward calculation](loop-plan.md). B reproduced the previous conditional results without rerunning Mathlib. No endorsement of this new study is implied.

The [primary freeze](plan.md) is GitHub commit 8467c0bca113829a8c08d21261d298fb4af1e1b0, identical tree to local 2b1cb21. The [temporal bound](sharp-plan.md) and [shell rival](shell-plan.md) followed the first challenge. Subsequent hashed plans document exploratory work. They do not establish independent timestamps. The root [digest](freeze.sha256) includes inherited coefficients and versions. No blind observations, proprietary data or manuscript changes are included.

Five internal challenges used shared files. The mathematical challenge rejected a generalization from Poisson occupancy to finite intensity and exposed the ordinary count cost of the shell repair. A separate spectral analysis found nonreal poles and a cut-sign failure. A finite-diamond implementation tested overlapping links and detector losses. Independent gauge and color analyses tested delayed preparation and finite subgroup rivals. Their calculations are model cross-checks. Calibration, targets and tower inputs are shared.

## Lean and certificate boundary

All **31 theorems in seven files** use Mathlib v4.19.0. The replay invokes Lean on each. The logs print selected axiom dependencies. No admissions are used.

| Source | Count | Proved scope |
|---|---:|---|
| [Tail](Tail.lean) | 4 | Atom, dominated integral limit at real infinity, strict positivity, bounded remainder |
| [Budget](Budget.lean) | 6 | Integrated square and finite Gram bounds, ratio, bias, scaled target and cutoff error |
| [Shell](Shell.lean) | 5 | Integer descent, shell weights, strict repeated-hop moment, inverse substitution |
| [Palm](variance/Palm.lean) | 3 | Integrated inequality, dominated vanishing, incompatibility |
| [Lip](cut/Lip.lean) | 3 | Inversion sign and strict integral sign |
| [Noise](gauge/Noise.lean) | 3 | Real norm identity and noise inequalities |
| [Color](color/Color.lean) | 7 | Occupancy and trace identities, path sums and moment inequalities |

Analytical steps outside Lean include Poisson insertion, Bessel transforms, spacetime geometry and orbit unfolding, the sharpness construction, complex argument principle, regulator prescription and operator convergence. Arb and Acb certify enclosed formulas conditional on the stated reductions and tail estimates. Z3 checks the listed finite alternatives. Numerical loop quadrature and seeded panels have no interval accuracy guarantee. The shared inverse and the two rate maps are hypotheses.

## Replay

Linux x86-64, g++ 14.2.0, Python 3.12.16, [pinned packages](requirements.txt), Lean 4.19.0 and [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/v4.19.0) with compiled imports. Put lean on PATH and set MATHLIB_ROOT to the absolute checkout. In a clean Python environment, from campaign/agent-a/archives run

    sha256sum -c LAW-0215.sha256
    d=$(mktemp -d)
    unzip -q LAW-0215.zip -d "$d"
    python -m pip install -r "$d/LAW-0215/requirements.txt"
    bash "$d/LAW-0215/replay.sh"

[Driver](replay.sh) · [Archive](../../archives/LAW-0215.zip) · [Checksum](../../archives/LAW-0215.sha256) · [Clean log](../../archives/LAW-0215-clean.log)

The driver checks hashes before and after and compares regenerated logs, panels and figure byte for byte. No network is required after setup. On other platforms compare tool versions, rounding, compiler settings and BLAS if output differs. Historical links resolve in the repository.
