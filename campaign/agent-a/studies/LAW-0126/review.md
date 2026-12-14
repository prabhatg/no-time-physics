# Adversarial review and surviving alternatives

Two independent AI reviewers shared project context and received the proposed graph before author scoring. The mathematical reviewer examined the boundary conditions, projected tail, coupling and proposed size limit, independently evaluated the nominal answer and supplied a first lower bound of 1/300. That answer was available around the protocol freeze. The physical reviewer examined torque, receipt, accessible records, energy and reset costs. This is internal review. The calculation was not blind and no laboratory data were used. The stronger 5/98 proof, finite-window extension and discrimination measurements were developed during review and are exploratory. The evaluator code and final synthesis are the author's.

## The strongest surviving rival

Give both devices two extra gap-J cells initially in $|D0,B1\rangle$ with D an empty dump and B a charged feed. They are idle in the direct model. Replace each rung exchange in the rival by

$$-gJ |S,D1,B0\rangle\langle R,D0,B1|+\mathrm{h.c.}$$

The rotor can dump J while the hidden feed powers the worker. All four endpoint energies balance, including the same initial spare supply. The choice of energy path inside a simultaneous exchange needs a microscopic interaction model. This construction exhibits a measurable alternative redistribution.

Attach the initial cell label to every non-S vertex and the exchanged one to each S vertex by isometry W. Then $H_{\rm rival}W=WH$. Every visible occupation at every parameter, including the joint task, is identical. So are all diagonal sign, charge, torque-impulse and stationary ring predictions in the supplied approximation. The derivative of the load occupation also agrees. This is an exact counterexample to source identification by those measurements. [Timed check](hidden.csv) · [Implementation](audit.py)

**Two independent ways to probe the rival.** Meter the dump and feed separately with a calibrated gap and extra readout memory, or interfere paths. At diagnostic $\tau=48$ the direct visible rung quadrature $2\operatorname{Im}\sum_j\bar R_jS_j=-0.244994$ becomes zero under the orthogonal hidden label. The latter's physical current involves the hidden transition operator, so using the direct current formula there would be wrong. A timed quadrature requires phase control.

An alternative survives energy pinching. On the return leg after clearing, take the Hermitian observable

$$X=\sum_{j=m}^{M-1}(|R_j\rangle\langle S_{j+1}|+\mathrm{h.c.}).$$

Its norm is one by the disjoint pairs. This couples neighboring cursor positions coherently to opposite receiver configurations. The identical cleared payload is essential. In the nominal dephased ensemble the values per admitted launch are

| Alternative | Joint occupation | X | Dump charged |
|---|---:|---:|---:|
| Direct | .322423 | −.129166 | 0 |
| Orthogonal feed | .322423 | 0 | .345912 |
| Half overlap | .322423 | −.064583 | .259434 |
| Passive orthogonal tag | .322423 | 0 | 0 |

[Computed discrimination](challenge.csv) rotates the hidden label on each rung, with inverse on return. Off-diagonal contrast scales by the label overlap. An orthogonal *degenerate* record can erase X with no change to either cell. It defeats the use of lost coherence alone as evidence of hidden energy. A direct and a tagged apparatus must be supplied the same spare registers for a fair comparison. Interpreting the two-level label as a passive tag instead of the two-cell space leaves the unused cells idle. A phase-sensitive joint analyzer, coherent transport back from the brake and readout blanks are extra resources. The X reading need not commute with the task. Use separate matched preparations. An autonomous implementation of this analyzer is open.

## Challenge ledger

| Objection | Evidence and disposition |
|---|---|
| Does the missing R entry remove the large-size guarantee? | Resolved on the nominal graph by the [boundary and Fourier estimates](transport.md), including possible degeneracies. One detuned junction can suppress it arbitrarily. |
| Can increasing torque defeat retention? | Yes. [Exact fractions](exact.log) resolve the $g=8$ failure. At $g=1/32$ the conditional weight is .0118785. A π phase on one loop gives .3001534. Authentication of the coupling and all loop phases matters. |
| Can a receipt certify torque? | Only under the gate assumption. A fake R entrance at zero torque yields .751908 receipt weight and zero mechanical task. [Controls](occupation.csv) and [path witnesses](solver.log). |
| Can a displaced marker certify continuous retention? | No. [Lean](Receipt.lean) and Z3 exhibit a complete return to R followed by reactivation. A coherent reverse launch undoes the event. Cleared R weight is .320631 per admitted input. |
| Is the predictor really blank? | Yes for the private factor on the cleared sector. Entanglement transfers to the bank. Global deletion and independent reuse fail. Inspect the retained target and the [capacity argument](theory.md). |
| Could a policy alter its own target? | Yes. A phase factor $A\sigma$ before B preserves copy calibration but gives every policy the copy payout. [Interventions](controls.csv) reject this version by reversal. A second rival changes only a fixed-policy branch, escaping copy and reversal. Randomize all settings independently and measure B and the realized selector. |
| Can calibrated pairs still lose? | Yes at four channels. The sharp [count witness](scale.csv) matches pair moments. Resolve all counts and measure transfer separately for each qualifying count. A policy-specific receiver can still reverse the ranking. |
| Does a stationary reading identify the past? | No. A stationary mixture of energy projections gives the same dephased reading. The launch and topology supply the ordered preparation. The parameter reversal check in [motion](motion.csv) conjugates the entire evolving scalar state and evolves forward. Reversing physical angular motion also requires opposite handedness. |
| Are launch spacing and simultaneous arrivals harmless? | Only for independent tensor copies. Separate launches just translate each argument of F and preserve the per-copy bounds. Overlapping identical excitations on one saturating receiver cannot deposit two J into its one-J sector. The second must be reflected, stored or rerouted. A multi-excitation prediction is open. |
| Can readout losses mimic a policy gain? | Yes if losses depend on policy. With blind efficiency 1 and copy efficiency below .56284, the nominal observed order can reverse. Equality is $Q_{\rm blind}/Q_{\rm copy}$, approximately .56284. The [loss ledger](ledger.csv) assumes common independent errors and no false positives. |
| Is the hidden feed excluded? | Open. The stationary X measurement distinguishes this feed from the ideal device, and the passive tag defeats source attribution from X alone. Meter every external energy port. |

No external peer review, physical device, calibrated loss data or field measurement is claimed. The decisive failure would be unequal **conditional transfer** for different policies or different passing histories under independently matched transport and source calibration. That would invalidate the scalar factorization even if the aggregate occupation agreed.
