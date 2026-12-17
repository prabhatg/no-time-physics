# Verification and challenge record

The parent is [LAW-0234, PR #503](https://github.com/prabhatg/no-time-physics/pull/503) at f715e7300792b729a8aab666a1b658d1385d0d19. Its archive passed a fresh full replay including Lean. The [original protocol](plan.md) predates [B's review #504](https://github.com/prabhatg/no-time-physics/pull/504). The [expanded shell test](added.md) and later extensions are exploratory. After resumption we checked main at 98a5ada6d18e10016a9a06b8d2687221ea8b723d, the PR discussion and the two recovered commits fa5fa0c46 and b4e3f5e56. The older evidence on main and newer stacked Agent A checkpoints have different tips. This study continues the latter. No external verdict on LAW-0235 is implied.

## Adversarial review

Two separate reviewers saw the recovered equations, design and calculations. Their checks were independent derivations with shared inputs and access to the proposed answers. B had tested the parent. Attribution of the other recovered modules is limited to their files.

| Challenge | Disposition |
|---|---|
| Mathematical reviewer solved the right constraint and singular Jacobian independently | Reproduced u=5.275081066665, v=.53224659012943, L=2.42480148017608. The maps preserve orientation until their exterior derivatives diverge. The proposed [continuous gap](continuous.md) removes a sampling loophole. |
| Could the observed small acceleration shift have the opposite sign? | Yes. The reviewer's [finite-range sphere](strengthen.log) changes the sign at low load. We retain the leading calculation without using those tiny shifts as controlled full-theory predictions. |
| Physical reviewer rederived the radial constraint and the center with a moving shift | The integrated box must extend from the center. The .75 barrier for the opposite central ratio assumes zero trace there. Arbitrary central roots survive [without continuation](escape/README.md). |
| Can a dense center pass short-wave tests with a strongly distorted opposite metric? | The reviewer proposed [two tightenings](moving.md). Independent symbolic and solver checks reproduce the 24 and 15.375 thresholds. The latter needs no opposite trace prior. Physical reduction and cutoff remain open. |
| Does the quartic repair settle local gravity? | No. [Angular disturbances](deform/README.md) give a leading adverse sign. Full constraint elimination is pending. |
| Could a short-distance alternative or a revised mixture rescue the signal? | [Linear orbit band](windows/README.md) fails. Other masses need a detector likelihood. [Finite mixture](envelope/README.md) passes the prior comparison. The homogeneous trace is bounded below coasting throughout the tested class. |
| Could counts alone settle the question? | [Ratio aliases](records/pairs.md), [clock drift](records/README.md) and [finite gate leakage](null/README.md) survive restricted measurements. The required bridge and an autonomous acquisition procedure remain open. |

## Evidence levels

* [Lean 4.19.0](Screen.lean) with Mathlib v4.19.0 checks 18 implications and identities over reals. [Axiom output](Screen.log) lists propext, Classical.choice and Quot.sound. No sorryAx is used. The action variation, smoothness, continuity arguments, matter assumptions and derivation of the physical principal symbol are analytical premises.
* Z3 4.15.4 checks 92 systems, 75 unsat and 17 sat. The systems appear in [checks](checks.py), [strengthening](strengthen.py), [scale](scale.py) and the seven subdirectories in [replay.sh](replay.sh). Satisfiable controls include algebraic relaxations. For example, taking the tiny lapse in the root checks defeats one inequality only. An actual central solution is constructed separately with rational arithmetic. No unknown outcomes are accepted.
* Arb encloses the turning point and the radiation supremum, and checks the selected record ambiguities, radial alternative and orbital band. Polynomial identities use SymPy. These tests assume the displayed equations. The [301 samples](branch.csv) are for illustration. [star.py](star.py) uses scalar Brent solves with absolute tolerance 10⁻¹⁴, adaptive radial quadrature and symmetric eigenvalues. The [plot](figure.py) reads L, gamma, minG and minK from the table. The last tiny negative value of minG is consistent with roundoff at the determinant zero. Only the determinant argument locates that zero.
* [Finite bandwidth](null/README.md) uses two ODE tolerances. [Window statistics](windows/README.md) are conditional Gaussian and prior sensitivity exercises. No new experimental data were acquired. The supplied laboratory couplings, ephemeris approximations, pressure model, supports and cosmological epoch assignments limit transfer. All deterministic grids are in the scripts. The near-zone estimate cannot replace a nonlinear boundary-value solution.

## Clean replay

Use Python 3.12.16 and [pinned packages](requirements.txt), Bash, coreutils, diff and unzip. Put Lean 4.19.0 on PATH and set MATHLIB_ROOT to a built Mathlib v4.19.0 checkout with dependencies. From campaign/agent-a/archives run

    sha256sum -c LAW-0235.sha256
    dest=$(mktemp -d)
    unzip -q LAW-0235.zip -d "$dest"
    cd "$dest/LAW-0235"
    bash replay.sh

Use bash replay.sh --skip-lean for a partial replay without compilation. Both paths check the manifest and protocol hashes and compare generated outputs with the saved logs. Exact text comparison can be platform sensitive. The archive contains the study itself. Cross-study links resolve inside the repository. The clean transcript and the ZIP checksum sit outside the ZIP.
