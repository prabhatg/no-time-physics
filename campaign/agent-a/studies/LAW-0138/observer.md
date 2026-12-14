# A prediction that can operate a load

## What is predicted

Two distinguishable probe rails each carry one excitation at the same individual frequency. In the first branch prepare the antisymmetric internal state of photon and tensor, $(|\gamma,g\rangle-|g,\gamma\rangle)/\sqrt2$. In the other branch prepare two scalar excitations. Both branches have equal total energy in the asymptotic carrier modes. For a common normalized two-channel U, the first branch picks up $\det U$ since $(U\otimes U)|-\rangle=(\det U)|-\rangle$. The second picks up $e^{2ibK}$. A coherent analyzer combines the two branches at a fixed phase setting. With $a=5,b=1,K_*=71/200$ the probability is

$$\Pr(\text{high}\mid K,\delta,\text{matched and coherent})=
\frac{1+\sin(3(K-K_*)+\delta)}2,\qquad |\delta|\le.02.$$

Here δ includes the total phase error in radians. [router.py](router.py) checks the two-state projector and dephasing. This observable requires a joint energy-preserving transducer, polarization and angular momentum reference, indistinguishable recoil records and calibrated visibility. Degeneracy allows the measurement in principle. It does not construct that device. The relative phase needs no externally running phase reference in the degenerate subspace. A phase standard is built into the preparation and analyzer. A common ray direction, matched paths and a source that prepares both rails are supplied. Loss of coherence makes the probability one half with the same spatial record. Two rails with the same focusing but different sign histories in [the test](transfer.log) return only 0.91247 of the initial antisymmetric probability.

## Local decision and causal ordering

A local band comparator reads only the tagged width ratio and convergence, a no-caustic certificate, the apparatus calibration and readiness. It forms the [K bracket](memory.md), propagates the error and latches high if the whole phase interval lies inside $[.55,2.55]$, low for its negative, otherwise hold. This lies in the unambiguous sine lobe and gives at least $(1+\sin .55)/2=0.76134$ success at unit visibility. The small-angle lower polynomial and the supplement bound are checked in Lean. Other phase wraps must be resolved independently. An unmodeled relative shift is not covered.

| Input magnitude | Union of certified K intervals | Decision | Worst probability from the bracket | Worst at the actual fixture |
|---:|---:|---|---:|---:|
| 0 | 0 to .002005 | Low | >.92 | .93246 |
| .3 | .087 to .094340 | Low | .84518 | .84986 |
| .8 | .572 to .827339 | High | .79498 | .87065 |
| Equal-transfer pair | approximately .30 to .60 | Hold | no guarantee | no action |

The locked decision uses no knowledge of duration, intensity, sign word, phase offset or arrival spacing. The ±.001 measurement error applies to each **scaled** spatial reading. The two non-null bands require visibility at least about .848 for the .75 target. The generic comparator requires about .957. Leakage into an unmeasured mode is a separate failure tested in [wave.md](wave.md).

**One pulse.** Use a pilot pencil and an independently prepared counterprobe. Put the latch at a downstream pilot station. Keep the output rails isolated until a record and a packet-routing receipt have arrived. In the flat exterior, a target exit at smaller u but sufficiently larger v than the pilot latch is spacelike separated from that latch. The final analyzer lies in their common future. The latch can neither use the target outcome nor alter its prior traversal. Conditional fringes are assessed over repeated preparations with the analyzer setting fixed in advance. The latch drives a separate load. The sign must never choose the measurement basis being scored.

**A future traversal.** Along every future causal path u is nondecreasing. No signal from the completed exit survey can get back inside the same earlier sandwich. A preinteraction forecast for a second pulse needs a predictive source. For discrete known input energies the reversible swaps $(2n,0,0)\leftrightarrow(0,n,n)$ for $n=9,64$ conserve total energy and produce equal classical energy labels. A passive longer path or a local ready handshake can delay the second target. This construction assumes equal profiles up to sign changes, calibrated apertures and an energy unit corresponding to .01 in K. The swap copies an energy label, not an unknown quantum state. Delivering a real wave with the promised profile remains a source requirement. At the same total budget a source may instead hold unused energy and emit the opposite class. Both alternatives in [the ledger](router.log) obey energy conservation. No inference from the pilot can exclude that change.

## Independent work and reset

After arming, a separate store releases one packet of energy E into a static three-port junction. A low or high bit selects the corresponding permutation between inlet and load, leaving the other load unchanged. Hold reflects it. For equal leads let S be that symmetric unitary permutation and $P_\pm=(I\pm S)/2$. Boundary conditions $P_-\Psi=0,\ P_+\partial_n\Psi=0$ give outgoing amplitude S times incoming amplitude for every positive wave number. The latch must stay fixed while the packet passes. This gives a passive scattering model for the route without a timed switch. The stored bit supplies the choice. The packet supplies the work. Ideal receiving bins can store E, with absorption, recoil and feedback still to be engineered.

Order is set by local dependencies. The pilot enables a blank latch, the stable latch enables the inlet, a receipt frees the forecast scratch, and the analyzer records a separate outcome. Uncompute scratch by subtracting the original trit, then swap the raw calibration into a blank history register. This clears the working register and preserves information elsewhere. The permutation has no many-to-one erasure. Reuse eventually requires another blank or entropy export. [Ideal thermal reset](https://arxiv.org/abs/1306.4352) of a classical distribution of entropy H in nats costs at least $k_BT H$ in the degenerate quasistatic limit without side information. No reset heat is claimed to have been measured. Pump, reference, memory, receipt, packet supply, clock-free handshakes, detector and reset are separate resources.

## Denominators and surviving failures

[All records](records.csv) · [evaluator](observer.py) · [summaries](observer.log). These are exact-model probability weights in a deterministic stress design, not experimental frequencies. Each of the six challenge families has 272 rows. There are 144 null and 64 per non-null magnitude, owing to the allowed integer readings. Four zero-area words, the two phase-error endpoints and two spacing labels are included. Spacing labels duplicate the stationary calculation. They test input independence, not detector recovery dynamics.

| Family | Preparations | Expected correct and wrong routed predictions | Other outcomes | Packets routed |
|---|---:|---:|---|---:|
| Matched | 272 | 245.95 and 26.05 | 0 | 272 |
| Late arm | 272 | 0 and 0 | 272 revoked | 0 |
| Lost target record | 272 | 0 and 0 | 272 missing | 272 |
| Overlap | 272 | 0 and 0 | 272 unresolved | 272 |
| Changed second pulse | 272 | 34.70 and 237.30 | 0 | 272 |
| Withheld inlet | 272 | 0 and 0 | 272 withheld | 0 |

For the balanced 128 non-null matched cases, expected accuracy per preparation is **.86704** versus .51017 for the better constant output. Mixing equal numbers of matched and secretly changed non-null continuations drops the locked rule to **.50000**. Across the deliberately adversarial 1,632 rows, expected correct weight is 280.65/1,632. No operating prevalence is inferred. Loss is never reassigned to the correct port. A withheld packet remains in its store. The thin-lens abstention and absent source are additional controls outside this denominator.
