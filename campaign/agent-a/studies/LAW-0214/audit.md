# LAW-0214 verification and review

Parent [#463](https://github.com/prabhatg/no-time-physics/pull/463) at a610726b5bc59308e790ea55471e6b35309fef45. Its archive checksum and clean replay matched locally. At start and during checks the most recent external review was [#462](https://github.com/prabhatg/no-time-physics/pull/462) on main 86e0932191ec76b00bbce2afb43b2a89d8c32d7f, covering LAW-0212. The parent responded in [late.md](../LAW-0213/late.md). No external approval of the new claims is implied.

The [primary forecast](plan.md), [digest](freeze.sha256), parent coefficients, matter inputs and versions were committed separately at 1aeebc0721dfeb5d2d48ba8824c7d0b6c7382d2a (local 2da0c27, identical tree). Follow-ups use their own hashes. The [cost](cost-plan.md), [infrared mixture](ir-plan.md) and [bounded-layer extension](layer-plan.md) are exploratory. Preserve the initial failed gamma-shape choice. Root brackets for the order, fitted tower and old X_g(4) were already known. This is a cross-prediction between model calculations, without blind new experimental data.

## Challenges

Five internal reviewers received the question, the relevant prior work and distinct challenges. They could see the shared files. Independent derivations do not provide independent measurements. In particular the same Mellin coefficients underlie both finite symbol estimates.

| Challenge | Disposition |
|---|---|
| A rescaled positive measure could fit all sampled waves | Mathematical reviewer gave a [rational square certificate](shape/README.md) independent of the asymptotic argument. Positive atomic rivals show why exact rejection can be experimentally weak. The first small-window scan was inconclusive. |
| The density cost may have a factor-of-two error | Mathematical reviewer verified the inverse tilt and corrected the loose overlap bound to δT². Both lower bounds remain in [the log](cost.log). The leading coefficient agrees. |
| Real vacuum stress pairs could supply events | Physical reviewer proved a [boost obstruction](cuts/README.md) and computed a passive response. Unmarked intensity survives as a free input. |
| The high-momentum trial states might miss other modes | Separate [operator review](packet/README.md) supplies a uniform compression argument, a finite skew counterexample to inference from tree data and a nonrigorous radial study. The irreducible interaction is open. |
| A clock or arm can hide common scale drift | [Apparatus review](records/README.md) used stable external calibration and unequal timing tags. Variable efficiency and unsampled motion remain counterexamples. The hidden-veto extension follows the first detector score. |
| A cheap mirror mode must be visible | [Physical color review](color/README.md) found a constrained sector where its weight drops below threshold. Negative energy of another branch prevents extrapolation to the unrestricted ground. |

## Formal scope

All six Lean files use Mathlib v4.19.0. The 32 theorems have no admissions. Proof logs report selected axiom dependencies. Python interval calculations are outside the Lean kernel.

| Lean source | Count | Checked steps |
|---|---:|---|
| [Scale](Scale.lean) | 9 | supporting line, component and integrated transfer, doubling, envelope, dominated convergence and contradiction, cone bound and finite exclusion |
| [Cost](Cost.lean) | 8 | exponential tangent, average, deficiency, logarithmic lower bound, interval error, overlap, integrated target and clipping |
| [Mixture](shape/Mixture.lean) | 4 | rational square, integrated four-node sign, general witness and margin |
| [Boost](cuts/Boost.lean) | 5 | integrable boost statistic and null components, switched pointwise and integrated bounds |
| [Bound](packet/Bound.lean) | 3 | induced form, homogeneous cap, low and high energy bound |
| [Mass](color/Mass.lean) | 3 | residue, monotonic reduction and precision |

The common kinetic hypothesis, response representation, limits of the density at small and large arguments, special-function integrations, Lorentzian continuation, operator compactness and physical applicability are analytical. Arb/Acb encloses specified formulas and signs. Z3 checks the named real or integer constraints. Numerical meshes and seeded trials are illustrative. No detector or collider measurement was made.

## Replay

Linux x86-64, Python 3.12.16, [dependencies](requirements.txt), Lean 4.19.0 and an initialized [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/v4.19.0) with its compiled imports. Put lean on PATH and set MATHLIB_ROOT to the absolute checkout. From the [archive directory](../../archives) in a clean Python environment run

    sha256sum -c LAW-0214.sha256
    d=$(mktemp -d)
    unzip -q LAW-0214.zip -d "$d"
    python -m pip install -r "$d/LAW-0214/requirements.txt"
    bash "$d/LAW-0214/replay.sh"

The [driver](replay.sh) verifies scoped plans, the manifest before and after, and compares generated logs and the figure byte for byte. Investigate toolchain, BLAS or printed-rounding differences on other platforms. [Clean log](../../archives/LAW-0214-clean.log) and [checksum](../../archives/LAW-0214.sha256) live outside the ZIP. The scripts require no network after setup. Historical links resolve in the repository.
