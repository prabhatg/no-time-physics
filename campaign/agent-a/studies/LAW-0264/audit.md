# Evidence and replay

Parent [#565](https://github.com/prabhatg/no-time-physics/pull/565) at 175df162008a553b61c920f83ad980cd41dd9590. At the initial check [#564](https://github.com/prabhatg/no-time-physics/pull/564) was the latest review. Local design commits precede their respective scores, published with the result. [Determinant design](plan.md) · [Independent-mass escape](escape.md). The [magnitude](slope.md), [alignment](cusp.md) and [winding](winding.md) tests are extensions. [B #566](https://github.com/prabhatg/no-time-physics/pull/566) arrived during the work. Its review of the parent used partial replay. The later comment on #565 sharpened the mediator and thermal questions. The heavy charge order in that comment is corrected in the [response](controls.md). Review of this new checkpoint is requested.

Four internal adversarial reviewers had access to the parent assumptions and shared calibration. Their tasks included a matrix search and explicit chain, supersymmetric cancellations, first-return backreaction, thermal transfer, proton matching and an independent equilibrium estimate. These tests share inputs and some code with the parent. The analytical spectral bound and all-winding search were developed alongside those challenges. No external replication of this new result is claimed.

| Objection | Test and disposition |
|---|---|
| Negative mixed responses can cancel the light term | [Complex example](kernel.log) confirms negativity. [Integrated loss bound](spectral.md) limits cancellation in the stated class |
| A symmetry can distinguish S₂ and linear | [Proof](Bound.lean) rules this out for the same bilinear and phase action. [Tuned texture](texture/README.md) narrows the matrix inference |
| A flat light onset protects the determinant | [Chain](chain/README.md) fails with heavy states. [Complete multiplets](partner/README.md) remain a rival |
| Removing bare masses must spoil the gauge meeting | [Counterexample](flavors.md) overturns forecast. The sign conclusion requires equilibrium |
| Winding two protects the whole potential | [Heavy mediator](controls.md) and allowed scalar contractions limit protection |
| Phase information can be discarded at fixed energy | [Backreaction](pulse/README.md) and dephasing yield different occupations |
| Free thresholds fix the trace and relic | [Stress](trace/README.md) permits sign reversal. The action bound survives for librations |
| Gauge and mass scales must coincide | [Current and lattice tests](proton/README.md) require added assumptions. [Count tests](joint.md) leave both units free |

Lean 4.19.0 checks 36 results in [Bound.lean](Bound.lean), see [axiom report](Bound.log). They include the arbitrary finite link sum, normalized exclusion, character and degree statements, chiral sign and thermal inequalities. SVD, calculus, diagrams, effective actions and continuum modeling are analytical inputs. Z3 4.15.4 gives 23 UNSAT and 21 SAT labelled checks in [main](tests.log), [partner](partner/partner.log) and [texture](texture/results.log), plus 161 canonical patterns and [23 signed spectra](charges.log) with blocking. The SAT records are rival examples, not measured outcomes. No unknown is accepted. Arb enclosures concern explicit inequalities, selected crossing and thermal models. The C++ evolutions, likelihood quadrature, finite differences, proton and relic profiles are numerical.

During internal checking the inverse moment was corrected from a weighted integral to π³/16 for uniform bubble parameters. The independent chain calculation and transformed quadrature agree. A rounded q upper bound was raised from 1.24 to 1.241 in units 10⁻¹³. An early plot parsed the inverse coupling instead of its gap. The corrected generator checks the ordinate, and the plot was inspected. A preliminary replay encountered a plot revision during execution. Fresh archives use the corrected files. No observed count, laboratory signal or posterior preference was produced.

## Reproduce

On Linux x86-64-v3 use Python 3.12.16, [packages](requirements.txt), g++ 14.2, coreutils and Bash. For full mode put Lean 4.19.0 on PATH and set MATHLIB_ROOT to a built Mathlib v4.19.0 checkout with its Lake dependencies. In a fresh extraction of [the archive](../../archives/LAW-0264.zip), enter LAW-0264 and run one of the following commands.

    bash replay.sh
    bash replay.sh --skip-lean

Both verify every stored input and output, rebuild the C++ solvers, rerun Python, and compare the numerical logs and SVG bytewise. Full mode checks the axiom log by recompilation. Partial mode only checks the saved Lean files by hash. Platform differences can alter the final printed digits. Parent and literature links supply provenance and are unnecessary for calculation. [Archive checksum](../../archives/LAW-0264.sha256) · [Fresh replay logs](../../archives/LAW-0264-clean.log)
