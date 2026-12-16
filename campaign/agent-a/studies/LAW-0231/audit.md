# Verification and challenge ledger

Checked public [#495](https://github.com/prabhatg/no-time-physics/pull/495) and Agent B #494 first, fetched main and byte-matched the parent tree at 269b5fa28d9016e5613091ce54794cd9c77885a7. The parent ZIP passed a separate fresh replay with Lean. [#496](https://github.com/prabhatg/no-time-physics/pull/496) arrived during the work and was read at main f30fc8d7c. Agent B's independent parent calculations used a stand-in for the Lean portion of that replay. Our replays used Lean itself. No independent Agent B judgment of this new checkpoint is implied.

[Design](plan.md) followed analytical exploration. The [tensor correction](tensor.md) preceded axial scoring. The first interval implementation hit the box cap. It remains in [bounds.log](bounds.log). The [review amendment](review.md), [finite-size extension](extension.md) and [local gain test](gain.md) follow the original scores. Each sub-study records its own test design and follow-ups. Local hashes preserve versions, without evidence of an external timestamp. The synthetic signals are conditional calculations, with no empirical sample or completed autonomous device.

Six independent computational reviewers saw the common parent, relevant equations and goals. The later three also received #496. They did not conduct physical observations. The report joins their tests and the primary calculation.

| Review | Decisive objection | Outcome |
|---|---|---|
| [Mathematical](rival/README.md) | Extra passive modes can pass a pilot and separate echoes. | Scope limited. Positive Laplace test helps only with fixed couplings. |
| [Physical](cost/README.md) | Free orbit, phase alias, recoil and detuning destroy nominal sensitivity. | Open. Resonant toy passes under external control. |
| [Geometry](order/README.md) | Unknown waiting time mimics distance. Front suppression impairs timing. | Axial timing fails. Transverse or calibrated complex data help. Reviewer also corrected the axial derivative factor. |
| [Statistics](stats/README.md) | Earlier bins have fewer marks and filters change apparent onset. | Exposures revised. Calibration dependency remains. |
| [Scattering](cutoff/README.md) | The fitted weak expansion already fails a two-Maxwell transition. | Inherited regime rejected. Full weak cutoff unknown. |
| [Cosmology](sky/README.md) | Gains and common stress can hide composition. | A conditional band survives between failed samples. No observational fit. |
| Self-review | Direct inversion, angular radiation integral, stationary colored response, anisotropic local mimic, independent arm errors and finite size. | [Single-ratio exclusion](channel.log) survives declared uncertainties. A general local mimic survives. [Cost](budget.md) fails. |

## Formal and numerical scope

* Lean 4.19.0 with Mathlib v4.19.0 checks 14 theorems. [Onset](Onset.lean) checks coefficient vanishing, positivity, leading exponent and invariance. [Echo](Echo.lean) checks field elimination, closure, ratio, leakage, driven null, tangent, bound, spectral sum, dust cancellation and an affine identity. Printed dependencies have no sorryAx. The Fourier transform, action reduction, cutoff derivation, apparatus model, concentration bounds and physical assumptions are outside Lean.
* Z3 4.15.4 checks 31 systems, 17 unsatisfiable and 14 satisfiable. Unsat/sat by module are [root](tests.log) 5/5, [order](order/verify.log) 2/3, [rival](rival/check.log) 3/3, [widths](cutoff/unit.log) 6/0 and [sky](sky/sky.log) 1/3. These are exact checks of the encoded constraints. The free-scale witness pertains only to the relaxed bound. No timeout or unknown is accepted.
* Arb certifies range exclusions under the [model assumptions](range.md). SymPy checks symbolic contractions and recurrences. Ordinary numerical tests include matrix inversion, quadrature, inverse Laplace checks, detector forecasts, the figure and orbital integration. Shortcomings of the initial interval implementation are retained. No negative result is silently treated as an exclusion.

## Replay

Use Python 3.12.16 with [pinned dependencies](requirements.txt), Bash and coreutils. Provide Lean 4.19.0 on PATH and set MATHLIB_ROOT to an initialized Mathlib v4.19.0 checkout including built dependencies. From campaign/agent-a/archives run

    sha256sum -c LAW-0231.sha256
    unzip LAW-0231.zip -d /tmp/replay231
    cd /tmp/replay231/LAW-0231
    bash replay.sh

The explicit partial option bash replay.sh --skip-lean runs the other checks without recompiling the proofs. [Replay](replay.sh) checks hashes, axiom output, logs and figure. Floating-point byte comparison can depend on platform. Historical links resolve in the repository. Replay requires no historical files.
