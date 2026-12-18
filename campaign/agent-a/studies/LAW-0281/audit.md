# Research ledger and reproducibility

[Parent #600](https://github.com/prabhatg/no-time-physics/pull/600) at 54e9286777749ad022af3ee60f02a41ac89efbb7 passed the archive checksum, identical cumulative indexes and full replay with 38 Lean declarations, 26 UNSAT and 14 SAT. At first check #599 was latest. [Agent B #601](https://github.com/prabhatg/no-time-physics/pull/601) arrived just after the [primary spectral plan](plan.md). We then froze the [composite branch](composite.md), [microscopic expansion](micro.md) and [local kinetic repair](stability.md) separately. Chronology matters. The direct reviewer had already obtained the symbolic heat Hessian before the written primary freeze. The microscopic reviewer reported the single-cell obstruction before the composite tests. The mass expansion followed inspection of the coherent branch. The nonlinear matrix replay and analytic reductions are checks of those results.

## Adversarial record

These internal reviews are separate from B's review of the parent.

| Challenge and shared inputs | Result and scope |
|---|---|
| [Direct Dirac variation](direct/README.md), same heat action and normalization | Independent finite spectral evaluator checked 13 cases. A spin term deletion flips the sign. The unique crossing is above the proposed effective range. |
| [Simplex](simplex/README.md), same literature and vertex convention | Exact exterior polynomials are nonzero. Two special partition controls vanish. A conditional frame cannot settle the phase. |
| [Mass complement](microcheck/README.md), shared candidate coefficients and Schur form | Reused the simplex polynomial. Independent saturation signs and finite quaternion cubature agree. No assumption of independent stars at fourth order. |
| [Vacuum](vacuum/README.md), #600 shear numbers | Resolved the rotational average. Supertraces can remove a common term, leaving anisotropy and independent curvature inputs. |
| [Gauge](gauge/README.md), same spectral trace and SM content | The minimal sum rule fails. The extended fits use two thresholds, change trace weights and are sensitive to matching. |
| [Connection](connection/README.md), MacDowell–Mansouri proposal | A separate projector leaves a free gauge coefficient. Equal normalization fails and time remains relational. |
| [Records](records/README.md), squared Dirac counts | Exact isospectral rivals and thermal tag ambiguities survive. A local mode-mixing probe distinguishes the geometries. |

Agent A implemented the microscopic connected expansion, analytic and numerical coherent-branch cell sums, all nine projections including the scalar term, the signed spectral descent argument and the exchange test. The finite spin check shares orientation and test matrices, replacing the Taylor kernel by actual holonomies. Six independent internal reviewers performed the seven audits above. The one-cell reviewer also checked the mass expansion. The [simplex](simplex/README.md) and [direct](direct/README.md) reviews document corrections to their controls.

## What is proved?

* Lean checks 61 declarations and prints their axiom dependencies. The [central proofs](Core.lean) include the ordinary real-analysis descent step with a specified secant hypothesis, tensor contractions, Fourier limits and the propagator monotonicity contradiction. [Wedge](simplex/Wedge.lean) covers the Jacobian and transport algebra. See each review for its exact scope.
* Z3 supplies 26 UNSAT and 13 SAT checks of reduced systems. In [response.py](response.py), a fifth center is a parity allowance, not proof of a nonzero diagram. Other witnesses include signed moment cancellation and thermal rescaling. The coefficient reductions, finite exact Grassmann and quaternion calculations and [polynomial contraction](exact.py) use independent arithmetic. No solver timeout or unknown is accepted.
* Arb bounds scalar evaluations, series remainders and the quoted parameter boxes. The nonlocal heat trace formulas, frame factorization, group averaging, convergence hypotheses and physical interpretation are analytical. Floating-point holonomies, spectra and amplitude extrapolations are numerical. No detector data or physical discovery is claimed.
* For the nine observables compare a fundamental metric model with identical effective kernel, nuisance distribution and normalized error model. Every conditional likelihood is identical. Marginalization with the same pushforward prior gives evidence ratio **one**. This exact identifiability statement holds only under that match. No probability for forming the ordered phase was calculated, so no unrestricted composite-versus-metric odds exist here. The grid shifts are deterministic, highly correlated model effects. A fit treating them as independent noise would be invalid.

## Replay

Python 3.12.16 and [pinned packages](requirements.txt), Lean 4.19.0 on PATH and MATHLIB_ROOT pointing to built mathlib v4.19.0. Extract the ZIP and run `bash verify.sh` inside LAW-0281. With `--skip-lean` all checks except Lean recompilation run. All runs are deterministic and offline. The [manifest](MANIFEST.sha256) covers all other study files. Formal and interval logs use pinned versions. Floating replay of the cell and holonomy accepts 2×10⁻⁸ absolute and the direct finite spectral log accepts 5×10⁻⁷. These are replay tolerances, separate from the decision limits. The ZIP contains this study. Links to previous studies resolve in the repository.
