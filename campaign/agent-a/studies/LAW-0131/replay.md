# Verification map

[Design commit](https://github.com/prabhatg/no-time-physics/commit/b6ecc2f8095b6f0e07f092dfbccad57f8ca8222e) · [Frozen input](freeze.sha256) · [Environment](environment.txt) · [Manifest](MANIFEST.sha256)

Extract the archive and run the following from LAW-0131 with Python, Lean and Z3 on PATH.

~~~bash
bash verify.sh
~~~

The script checks payload hashes, copies inputs to a fresh directory, checks the protocol hash and compares regenerated hashes. The clean log and ZIP checksum are external. Byte matching is environment-specific, especially for linear algebra and figures. Floating-point identities have an absolute tolerance of 1e−9. Rational and symbolic comparisons are exact, with deterministic case selection throughout. The LAW-0130 archive was replayed separately.

| Artifact | Scope |
|---|---|
| [action.py](action.py) · [log](action.log) | Simple-wave derivative, arbitrary two-jet Hessian, mixed rival, determinant reduction, vector currents and stress. 480 evaluated cone rows use the derived formula. |
| [lift.py](lift.py) · [log](lift.log) | 54 independent exact second variations and inverse action on collective directions, reaching 4,096 fields. |
| [guide.py](guide.py) · [log](guide.log) | Exact ray inversions versus clipped overlap intervals, spatial quadrature at every knot and 33 outgoing labels per profile. |
| [observer.py](observer.py) · [score.py](score.py) · [log](score.log) | Predictor separated from hidden evaluator. Arrival inversion compared with algebraic margins. 456 configurations including challenges and 256 status choices each. |
| [challenge.py](challenge.py) · [log](challenge.log) | Four-gradient rival, 120 polarization tests, tracking, overlap, material and phase controls. [Graphic](chart.py) uses characteristic polygons and the station table. |
| [Spectral.lean](Spectral.lean) · [axioms](Spectral.log) | 13 statements on algebraic cancellation, axis ODE reduction, supremum contraction, stability, abstract induction and speed split. |
| [Signals.lean](Signals.lean) · [axioms](Signals.log) | 19 statements on scaled delay margins, additive laws, probe intervals, tracking, hidden parity, latch persistence and indistinguishability. |
| [solver.py](solver.py) · [models](solver.log) · [SMT-LIB](queries.smt2) · [standalone](standalone.log) | 65 exact real queries including discrete alternatives. 53 counterexample exclusions, 12 satisfiable constructions. Standalone replay matches. |

The Lean developments use Std and cleared integer algebra. The contraction proof assumes the bounds obtained by integration. The slice induction assumes the analytic implication. The solver checks algebraic consequences and witnesses, including a pressureless density contribution, without verifying a dynamic material realization. Smoothness, functional uniqueness arguments, continuum dynamics and the actual physical observer remain partially or wholly analytical. No admissions, final warnings, timeouts or unknown solver results.

A preliminary collective test failed at N=4 because a chosen sign pattern repeated the constant row. Replacing it by the product of two independent sign patterns restored rank four. A Lean reassociation and unused hypotheses were corrected. Review identified the need to retain both the bare and tapped outer-station columns. The frozen center monitor's ambiguity and the matched timing rivals are retained. The [review](review.md) separates exploratory changes from the original scores.
