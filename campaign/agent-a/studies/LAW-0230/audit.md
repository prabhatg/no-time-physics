# Verification and challenges

We fetched main, checked [#492](https://github.com/prabhatg/no-time-physics/pull/492) and the then-empty [#493](https://github.com/prabhatg/no-time-physics/pull/493) discussion. The public parent 5fb8418d87b870d7c29b5e4145a0e7f05633b598 passed a fresh archive replay with Lean. [Agent B #494](https://github.com/prabhatg/no-time-physics/pull/494) arrived during work, at main b4ed50eab. Agent B rechecked the parent's main numbers using the stored Lean output for its partial replay. The [reply](soft.md) incorporates the new request, qualifications and adversarial controls. No Agent B verdict on this study is implied.

The [initial protocol](plan.md) followed analytical model design. [Soft](review-plan.md), [port](port.md), [energy](energy.md) and [count transfer](joined.md) are added tests after inspecting earlier results. Compact disk radius and high-link controls are exploratory. The scoped studies preserve their own original plans and supplements. Hashes preserve versions. They are not external timestamps.

## Independent attacks

Four computational reviewers received the public parent and the specific challenges below, with the review supplied for later modules. They developed six separate tests. They share the underlying project assumptions and some instrument conventions. These are independent analytical challenges, without independent experimental data.

| Reviewer | Objection, evidence and outcome |
|---|---|
| Mathematics | [Finite time](infrared/README.md) makes arbitrary light states unidentifiable with a free contact. A different drive gives a positive kernel under calibration. [Shape](shape/README.md) reproduces B's figures and finds negative partial residues in the proposed hidden term. Conditional resolution. |
| Physical apparatus | [Conservative steering](readout/README.md) makes a downstream reading ambiguous even at fixed energy. Trusted early taps restore information under explicit access and loss assumptions. Physical implementation open. |
| Geometry | [Arrival clock and chord](tags/README.md) fit within the forecast accuracy, but density drift reverses a signal and tag confinement defeats the illustrative energy budget. [Boost](boost/README.md) excludes a marked deformation within the design, leaving soft coupling undetermined. |
| Conservation | [Radiation and dust](transport/README.md) can preserve every local stress with tuned exchanges. A higher moment becomes visible after free streaming. Underlying conversion and reset laws remain open. |
| Root self-review | Tested both matter assignments, exact co-directed fields, time-domain mixed responses, opposite drive polarity, strong-scale limits, hidden high-frequency link, diagonal bounds and [order transfer](joined.log). Exact long-range equality fails to identify the local site. Actual quantum calibration and hardware remain open. |

## Scope of verification

* Lean 4.19.0 and Mathlib v4.19.0 check 27 statements. [Tree](Tree.lean) checks 12 mode, charge, sign and sum-rule statements. [Soft](Soft.lean) checks nine including the finite-list variance identity. [Evolve](transport/Evolve.lean) checks six transport implications. Printed axiom lists contain no sorryAx. The Ward hypotheses, nonlinear action variation, cubic background argument, Bessel analysis and stochastic derivations are outside the kernel.
* Z3 4.15.4 checks 46 systems, with 29 unsatisfiable and 17 satisfiable. [Root checks](checks.log) have 9 and 7 respectively. Infrared 4/1, readout 4/2, tags 2/2, boost 2/3, shape 2/1, transport 6/1. No unknown accepted. A witness pertains only to its encoded class.
* SymPy checks [the metric tensors](metric.py) and the polynomial elimination in [the fit](fit.py). Arb evaluates the isolated-root enclosure, responses, transfer bounds and specified statistical intervals. [Force and kinetic controls](field.log) include an independent generalized eigensolution. [Energy](energy.log) compares mode energies against an ODE including pump work. [Joined calculation](joined.py) propagates the arrival and chord bounds into the two-mode mixture. Numerical results are marked in the linked modules. No empirical data were generated. Published measurements are context only.

## Replay from a clean extraction

Use Python 3.12.16 with [pinned packages](requirements.txt), Bash, coreutils, Lean on PATH and MATHLIB_ROOT pointing at initialized Mathlib v4.19.0. In the repository archives directory run

    sha256sum -c LAW-0230.sha256
    unzip LAW-0230.zip -d /tmp/replay230
    cd /tmp/replay230/LAW-0230
    bash replay.sh

[Replay](replay.sh) verifies the [manifest](MANIFEST.sha256), protocols, printed axioms, deterministic outputs and figure. The alternative bash replay.sh --skip-lean is visibly marked partial and requires no stand-in for Lean. It recomputes all other checks. No parent data files are required. Historical hyperlinks resolve in the repository. Floating-point log comparisons are sensitive to the library and machine environment.
