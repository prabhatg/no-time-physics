# Evidence, challenges and replay

We checked [Agent B #488](https://github.com/prabhatg/no-time-physics/pull/488) and the discussion on [parent #489](https://github.com/prabhatg/no-time-physics/pull/489) first. The public parent 9a117f6d1754b39d8ce92077ac3038c878da910f passed a clean archive replay including Lean. We retained the separate positive matter and unstable inverse readings and the challenge to a photon-only thermal budget. Review #490 arrived after the initial clean replay. See [the response](review.md) and [additional plan](review-plan.md). No Agent B verdict on this new work is implied.

The [first protocol](plan.md) followed analytical exploration and precedes the primary calculations. [Additional readings](followup.md), [angular geometry](annulus.md) and [closure](closure.md) are follow-ups, including changes made after inspecting earlier results. Individual modules include their own plans and amendments. SHA-256 files preserve versions, without external timestamps. Commit grouping by protocol and results does not imply all designs preceded all trials.

## Independent attacks

Reviewers were separate computational agents with the same parent and calibration. The mathematics and physics reviewers received the candidate correspondence and attacked its interpretation. The four module reviewers had the relevant earlier apparatus assumptions. They developed their own checks. The root author assembled and checked the transfer, count, phase and combined detector tests. This is internal adversarial review.

| Challenge | Finding and status |
|---|---|
| Mathematical reviewer, can hidden spectral weight break the cap? | [Two-pole sequence](transfer.md) saturates the two-reading limit. Independent gravity residues remove it. Resolved in the matched class only. |
| Physical reviewer, does the residue sign imply a metric? | [Trace and phase](clock.md) require universal propagation. A different phase source survives. Weak-probe realization fails. Open. |
| Conservation reviewer, matched launch and recoil | [Moment identity and compensator](route/README.md) exclude closed traceless switching, including an honest switch with mismatched moments. Massive supports and preparation remain open. |
| Detector reviewer, allow selective missing signs and another bank | [Two doses](leak/README.md) separate stationary interference under a visibility floor. Tracking supply defeats the test. Scope limited. |
| Geometry reviewer, charge for hidden acceleration | [Positive elastic kicks](markers/README.md) preserve the same tags. Extra tags and recoil budget constrain the error. Scope limited. |
| Vacuum reviewer, can a finite reservoir prevent failure? | [Two regulators](vacuum/README.md) survive and disagree on joint counts. Covariant closure across observers stays open. |
| Root self-review, extend loss budget and test shared residues | [Combined checks](check.log) and [mixed pulse](transfer.md). Degenerate channels survive diagonal calibration. |

## Verification boundary

[Transfer](Transfer.lean) has 12 checked statements and [Routing](route/Route.lean) has four. [Dipole and chain](Dipole.lean) adds six after [review #490](review.md). The [axiom lists](Transfer.log) and [routing log](route/Route.log) use propext, Classical.choice and Quot.sound. The measure comparison assumes the pointwise kernel inequality. Its Bessel analysis, spacetime assumptions, stress integrations, statistical derivations and physical interpretation are analytical. The 40 Z3 queries give 33 unsatisfiable systems and seven witnesses, including [16 root checks](check.py). Satisfiability refers to the encoded constraints. No numerical integration is promoted to a kernel proof.

[Force calculations](spectra.py) use Arb on the atom tests and SciPy quadrature on the continuum. Splitting above mass six at steps 2 and .41 gives fractional force agreement within 10⁻⁷ for all 20 point and disk cases. The numerical tail ends at mass 6+85/(b−R). Off-axis angular tests use 4096 points. [Circle calculations](annulus.py) cut at mass 90 and compare direct and harmonic averages with a 10⁻¹² numerical allowance. The smallest plotted or tabulated differences carry no empirical significance. [Order bounds](order.py) use Arb bisection. The complete [synthetic counts](leak/counts.csv), [grid](leak/grid.csv) and module failure cases are retained.

Use Lean 4.19.0 on PATH, an initialized Mathlib v4.19.0 checkout in MATHLIB_ROOT, Python 3.12.16 with [pinned dependencies](requirements.txt), Bash and coreutils. From the archives folder run

    sha256sum -c LAW-0228.sha256
    unzip LAW-0228.zip -d /tmp/replay228
    cd /tmp/replay228/LAW-0228
    bash replay.sh

[Replay](replay.sh) verifies the [manifest](MANIFEST.sha256), protocols, printed axioms, deterministic logs, tables and figure. Historical links resolve in the repository. External source links document mathematical conventions. Replay requires no parent data files. Floating output comparison is byte sensitive to the installed numerical libraries.
