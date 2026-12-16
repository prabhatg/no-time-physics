# Verification and adversarial review

At the outset main was 245cc45fd, with [Agent B #490](https://github.com/prabhatg/no-time-physics/pull/490) and no discussion on [#491](https://github.com/prabhatg/no-time-physics/pull/491). We fetched main and checked the parent archive on public 57531b3e7f7308886982e94a59ed47bd511a06e7, including a fresh Lean replay. [#492](https://github.com/prabhatg/no-time-physics/pull/492) arrived during work at d4179d1e7. We read the review and comment, extended the coherence, pressure, statistics and finite-width tests, and kept the original controls. Agent B independently confirmed the parent's checked numbers without rebuilding Lean. For clarity, the Bessel part of the parent proof was analytical, with the measure comparison in Lean. The new study has yet to receive Agent B review.

[Initial protocol](plan.md) followed analytical exploration. [Window](window.md), [slope](slope.md), [response to review](review-plan.md) and [additional controls](controls.md) are extensions after earlier results. Each independent module has its own plan and checksum, including amendments for recoil and vacuum. Hashes protect versions but are not external timestamps. Git batches group multiple protocols ahead of their outputs.

| Reviewer | Challenge, information and resolution |
|---|---|
| Independent mathematics | Given the parent calibration and single-time challenge, [two close poles](inverse/README.md) cancel at t=3 while reproducing paired data. At split 10⁻⁶ the short-horizon error lower bound reaches .491 at a million launches. Scope limited by frequency resolution. |
| Independent physics | Given the parent dipole and switching constraints, [closed quadrupole](recoil/README.md) survives recoil with monitored aperture. A positive aperture rival survives weaker controls. [Two-sided packets](width/README.md) fail the trace measurement. Open implementation. |
| Independent geometry | Given the parent tail and order sampling, [three settings](ranging/README.md) identify an affine mass and speed conditionally and reject one curved rival. Unknown scale and phase tags remain. |
| Independent conservation | Given the homogeneous rules, [two null fronts](cones/README.md) refute additive dust completion. A radiation bath preserves total stress. More composition data required. |
| Independent noise analysis | Given #492 and the root author's Gaussian proposal, the mathematics reviewer independently evaluated [additive errors](noise/README.md). Positive correlations reduce contrast noise and refute the module's forecast. Miscalibrated gains still mimic a deficit. |
| Root self-review | [One metric](action.md), [coherence](coherence.md), [private choices](switch.md), [force](force.md). The alignment claim requires the actual full source. The tiny-pole example breaks extrapolation from the earlier three readings. Spectral compensation, aperture and slope calibration each do different work. |

All reviewers were computational agents with access to the parent. The four independent reviewers wrote the six scoped modules. Shared calibration, software and analytical premises preclude counting them as independent experimental replications.

## Evidence classes

* **Lean 4.19.0 with Mathlib v4.19.0.** [Mix](Mix.lean) checks 15 algebraic and integral results. [Bound](Bound.lean) checks four results on the light-pole control and residual. [Coherence](Coherence.lean) checks four, including the equality condition for a positive kernel over an arbitrary measure space. [Cones](cones/Cones.lean) checks four stress implications. All 27 print axioms, excluding sorryAx. Tensor interpretation, spectral continuation, compact-window integration by parts, Bessel estimates and experimental assumptions remain analytical.
* **Z3 4.15.4.** [Root](control.log) gives 11 unsatisfiable systems and six witnesses. Inverse 4/0, recoil 6/1, ranging 2/4, cones 4/3, noise 3/1, width 2/0. Total 32/15. Satisfiable witnesses refer to the encoded controls only. No unknown verdict is accepted.
* **Numerics and statistics.** Arb for the four-factor spectral envelope, deficit and module bounds as identified. [Pulse quadrature](law.log) resolves three windows and three cutoffs. SciPy Bessel force integrals use two panel refinements and require fractional agreement within 10⁻⁷. Exact rational paths and numerical phases are in [the switch ledger](switch.log). [Gaussian ratio power and likelihood integrals](coherence.log), [acoustic propagation](control.log) and [wave propagation](width/packet.log) are numerical. No new observations or physical detector trials are claimed. Empirical comparison sources are linked in [the joint ledger](joint.md).

## Clean replay

Use Python 3.12.16 with [these packages](requirements.txt), Bash, coreutils and Lean on PATH. Set MATHLIB_ROOT to the initialized Mathlib checkout. From the repository archive directory run

    sha256sum -c LAW-0229.sha256
    unzip LAW-0229.zip -d /tmp/replay229
    cd /tmp/replay229/LAW-0229
    bash replay.sh

[Replay](replay.sh) checks the [manifest](MANIFEST.sha256), protocols, printed axiom lists, all deterministic logs and the figure. For a clearly marked partial replay without Lean installed use bash replay.sh --skip-lean. It checks the preserved Lean outputs and recomputes the non-Lean work only. Historical links resolve in the repository. The numerical comparisons are byte sensitive to platform and library versions.
