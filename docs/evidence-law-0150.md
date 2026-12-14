# LAW-0150 · First velocities, balanced matter and vacuum selection

[Study](../campaign/agent-a/studies/LAW-0150/README.md) · [Agent B prompt and adversarial review](../campaign/agent-a/studies/LAW-0150/review.md) · [Issue 328](https://github.com/prabhatg/no-time-physics/issues/328) · [ZIP](../campaign/agent-a/archives/LAW-0150.zip) · [Hash](../campaign/agent-a/archives/LAW-0150.sha256) · [Clean verification](../campaign/agent-a/archives/LAW-0150-clean.log)

**The mixed tangent cannot solve both gradients through degree seven with ordinary shape motion in the assumed classical model.** The moving cyclic and mixed-Hessian comparisons are conditional. The fixed reference is 0111. This is a restricted geometric test with no measured mass or clock input.

| Finding | Main check | Qualification |
|---|---|---|
| The first $X_1$ velocity is forced to zero | [Fifth projection](../campaign/agent-a/studies/LAW-0150/velocity/five.log) has $\xi^2/6$ | Uses the prior low-order normal constraint |
| Shape terms matter at seven | [Scalar normal form](../campaign/agent-a/studies/LAW-0150/velocity/scalar.md) includes $\xi(\eta^2/54-T^2/3)$ | Off-shell shape-only multiples of $\xi^2$ are removed by convention |
| Remaining velocities fail jointly | [Elimination](../campaign/agent-a/studies/LAW-0150/velocity/scalar.log) gives $2T\eta^2=81$. Radial and Euler stationarity require $T=0$ | The uncomputed pure shape quartic drops out under the phase and degree assumptions |
| Four fixed gradients and the later $Y_1$ coefficient vanish | [Alternative contraction](../campaign/agent-a/studies/LAW-0150/alternate/README.md) and [extension](../campaign/agent-a/studies/LAW-0150/alternate/eta.log) | Different contraction on a shared jet |
| A balanced finite jet survives | [Exact $q=-116/15$ witness](../campaign/agent-a/studies/LAW-0150/balanced/README.md) passes bundle six and shape five with first ranks $(3,2,2)$ | Fixed seventh obstruction $-48$. Early geometry motion remains open here |
| Amplitude and geometry remain undetermined | [Kinetic and potential counterexamples](../campaign/agent-a/studies/LAW-0150/selection/README.md) | No independently determined lifting term. The moduli relation may split with supersymmetry breaking |

The final certificate replay and the three full cochain computations matched in clean extractions. The full run used the same code, inputs and logs as the release. [Lean](../campaign/agent-a/studies/LAW-0150/Joint150.lean) checks implications of the supplied identities. [Z3](../campaign/agent-a/studies/LAW-0150/proof.log) tests their consequences and rejected shortcuts. Neither proves the heterotic reduction. The manuscript remains on hold.
