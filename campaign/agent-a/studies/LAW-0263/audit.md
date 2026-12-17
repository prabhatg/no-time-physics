# Provenance and adversarial checks

Parent [#563](https://github.com/prabhatg/no-time-physics/pull/563), a298e6d699c124ce5ed8b9288ece8b3ac7022930. At the initial check main was #562, no comment on #563. The [plan](plan.md) and [pulse design](transfer.md) were committed locally before their respective scores. Both design trees are published together with the results. The singlet algebra and possible 1250 GeV control were already discussed. [Shell](shell.md), [B response](B.md), the lower spectator and additional profile are exploratory. Agent B [#564](https://github.com/prabhatg/no-time-physics/pull/564) at 71f9199c6221e972da6edcb190314f5d0bb0443e arrived during this work. It accepts the doublet running correction and withdraws the earlier 10⁻¹² ceiling. Its updated sudden-preparation estimate is tested here. B's physics replay of LAW-0262 omitted the PDF rebuild. The full parent archive also passed here with reportlab installed. This checkpoint uses no PDF dependency.

Four internal reviewers worked from the shared calibration. One derived the singlet matching independently and tested lattice refinement. A second challenged the light singlet and thermal estimate. A third checked the gauge integral and assessed proton decay. A fourth constructed the conserving metric rival. Two arrived separately at the same gauge Laurent expansion. Their calculations share physical assumptions and some parent code. B reviewed the parent. Independent review of this new study is still requested.

| Proposed inference | Attack and outcome |
|---|---|
| Splitting forces a PeV hazard | An exact 1250 GeV rival passes the single hard term. The heavy gauge response persists |
| A local subtraction cures an entire family | Sharp three-point residual for affine matching. A curved or retuned counterterm defeats it |
| Neutral L is equivalent to winding L | Same gauge meeting in the truncation, different anomaly, thermal transfer and allowed couplings |
| The first derivative fixes particle production | Same mass and derivative, different coherent yield. Dephasing changes the outcome again |
| Large tilt fixes abundance | Vary displacement, ramp and momentum. The leading pressure correction is uncontrolled at the next order |
| A stable coarse readout establishes strings | Native grid fails at later times. A random-phase rival also winds |
| The gauge meeting predicts the lifetime | Vary heavy-vector mass or remove baryon violation, preserving the running |
| Counts single out spacetime | A conserved stochastic metric reproduces the synthetic records |

**Evidence boundaries.** Lean 4.19 checks 26 algebraic implications, including cancellation, finite differences, minimax sharpness, neutral polynomial, pulse identities and rescalings. The calculus reduction is analytical. The local Mathlib build lacked the logarithmic derivative module, so the checked result uses finite differences. Z3 gives 19 unsatisfiable and 29 satisfiable labeled checks across the main and sky logs plus five enumerated charge assignments. Interval results rely on the external formulas. The solver checks use rounded conservative stress levels or explicit examples, with no numerical inference from SAT alone. No formal proof of the Standard Model, inflation, thermalization or the dynamics of a measurement. A factor-of-two transcription error in the derivative of the neutral mass was corrected before release and cross-checked against eigenvectors. The perturbative trace, a ramp guess, some boundary crossings and late winding convergence failed their intended interpretations. The synthetic sky draw favors the homogeneous rival. Retain these failures.

## Reproduce

On Linux x86-64-v3 use Python 3.12.16, [packages](requirements.txt), g++ 14.2, coreutils and Bash. For full mode put Lean 4.19.0 on PATH and set MATHLIB_ROOT to a built Mathlib v4.19.0 checkout with its Lake dependencies. In a fresh extraction of [the archive](../../archives/LAW-0263.zip), enter LAW-0263 and run one of the following commands.

    bash replay.sh
    bash replay.sh --skip-lean

Both verify every stored input and output, rebuild the C++ solvers, rerun Python, and compare the numerical logs and SVG bytewise. Full mode checks the axiom log by recompilation. Partial mode only checks the saved Lean files by hash. Platform differences can alter the final printed digits. Parent and literature links supply provenance and are unnecessary for calculation. [Archive checksum](../../archives/LAW-0263.sha256) · [Fresh replay logs](../../archives/LAW-0263-clean.log)
