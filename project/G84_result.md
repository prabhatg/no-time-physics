# G84 · Can a local pointer protect a completed write?

**The pointer advanced reliably on the first transmitted write and failed to protect it on the next passage.** In the reference simulation the pointer stood at the next slot for 98.35% of transmitted one-symbol writes. It also advanced on 17.17% of reflected launches. An already committed F survived only 10.55% of subsequent arrivals. The same interaction that advances a pending cell can unlock a committed one.

## From the write head to a local address

G83 advanced a supplied address on the return link. G84 replaces that operation with four physical pointer positions for three initially blank slots. The carrier encounters a five-site address pad at each end of the original two-zone writer. Both pads have the same time-independent coupling. The write strength, finite support, incoming packet distributions and output collectors are inherited from G83. The return-link operation propagates phase only.

Two write operators act on the slot under the pointer. The first exchanges its charged blank state with R and the second exchanges R with F. The address pad couples adjacent positions only when the cell under the lower address is occupied and the following cell is blank (or beyond the last slot). On this transition the pointer moves and a tooth of its spring releases stored energy. The Hermitian conjugate restores the tooth and moves the pointer backward. The bank and the carrier's copy stay coherent across visits; neither is read at the turn. No part of the local Hamiltonian knows which output port a carrier will eventually take.

The numerical model includes completed prefixes and a possible final symbol awaiting commitment. Expanding the three physical cells and four pointer positions gives 108 bank/address states. The 29-state subspace used for propagation closed exactly on all three physical operators. The travelling copy records only cell changes. All 56 directed elementary transitions agreed with an explicit fixed-size copy. A receiver sees the same three cells and blank return tag for every route. Pointer state, pass count and reflection history are inaccessible to this decoder.

## First-write success and the two failure modes

Single-visit tests mix forward and reverse incidences equally. The first three rows begin with an empty bank. Prefix survival starts a separate run with the stated initial word. Every conditional denominator is shown.

| Measured event | Reference packet | Held-out packet | Frozen criterion |
|---|---:|---:|---|
| Pointer at 1 given transmission with exactly one symbol | 98.350% | 95.590% | ≥95%, passed both |
| Pointer advanced given reflection | 17.175% | 32.839% | ≤1%, failed both |
| Pointer advanced given a transmitted empty tape | 0% | 0% | Empty control |
| Original F survives given another arrival | 10.546% | 11.177% | ≥95%, failed both |
| Full FFF survives intact given another arrival | 10.581% | 11.393% | Capacity control |

The probability of a transmitted one-symbol write with the pointer at 1 was 86.021% of all reference launches and 80.785% of held-out launches. Reflection and an advanced pointer occurred together on 0.6494% and 2.7347% of all launches. Those joint probabilities are smaller than the error rates among reflections because most carriers transmit. One encounter ended more than one detent ahead on 0.0838% and 2.1156% of launches. These are final-state measurements; they do not count unobserved intermediate hops.

A supplemental isolated-pad test removed the writer and the other pad. At the reference bandwidth one pad advanced a prepared pending cell with probability 97.5466%. The identical pad undid a prepared committed cell with **exactly the same probability**. The held-out value was 92.4786% in each direction of the address transition. For a given incidence this equality follows from exchange symmetry of the two material states. At the full head, unlocking exposes the old symbol to the writer, where it can be changed or erased. A separate algebraic obstruction applies to a stricter ideal latch: if two distinct incoming states must both end in the very same committed state, a reversible operation must leave some other degree of freedom distinguishable. The formal check does not exclude other finite powered recorder designs.

## What one receiver recovered

Each entry below uses equal prior probabilities for the two routes. F and R are incidences from opposite sides of the same head. All percentages except the last column use original launches. Other arrivals include blank and partial words. A reflected carrier remains in the energy ledger and produces no blank-tag return at the receiving port.

| True route pair | Packet | Correct exact word and blank receipt | Opposite word and blank receipt | Other arrivals | Reflected | Accuracy among decoded words |
|---|---|---:|---:|---:|---:|---:|
| FR / RF | Reference | **4.3001%** | 0.00015% | 88.0388% | 7.6609% | 99.9965% |
| FR / RF | Held-out | **8.5360%** | 0.00233% | 74.7594% | 16.7022% | 99.9727% |
| F / FRF | Reference | **39.8321%** | 16.2016% | 36.2693% | 7.6970% | 71.0860% |
| F / FRF | Held-out | **39.6047%** | 18.2095% | 26.0020% | 16.1837% | 68.5034% |

Neither comparison met both requirements of more than 30% correct per launch and more than 95% accuracy among decoded words. The equal-length order comparison rarely produced either candidate word. The one-versus-three comparison often misidentified the longer route as a single crossing. On the reference FRF route alone, 32.4030% of launches delivered a single F and only 0.0442% delivered FRF. G83's supplied advance gave 70.7459% correct per reference FR/RF launch, compared with G84's 4.3001%. Locking the pointer reproduced G83's *single-pass* control probabilities while making a two-slot exact word unreachable. Disabling writing and advancing left the initially blank bank blank.

## Depletion, recoil and the two gravity probes

The comparison below uses unconditioned FR/RF launches. The address spring starts with 0.375 energy units, in addition to 0.75 for slot preparation. A net step consumes 0.125: 0.0625 enters the detent and 0.03125 enters each of two oppositely kicked address rotors. Each net stored symbol consumes 0.25 from the slot bank, divided equally among symbol, two slot rotors and spent cell. Reverse transitions restore those modeled resources. The ledger measures net depletion at collection, not cumulative actuator work.

| Mean per original FR/RF launch, model units | Reference | Held-out |
|---|---:|---:|
| Final pointer position | 0.383737 | 0.464578 |
| Address-spring depletion | 0.047967 | 0.058072 |
| Slot-bank depletion | 0.099014 | 0.129193 |
| Kinetic excitation of shared movable head | 0.030052 | 0.049269 |

The address rotors carried opposite mean momenta of magnitude 0.383737 on reference launches and 0.464578 on held-out launches. At collection the reference pointer distribution over positions 0–3 was 66.4872%, 28.6553%, 4.8542% and 0.00334%. The field calculation uses this distribution for the pointer and counterweight positions individually. It includes the energy of both springs/banks, the records, all rotor pairs, the recoiling shared head, and the remaining carrier and tag energy at the distinct accepted and reflected calorimeters. The common launch source, inactive preparations and static hardware are matched in the paired predictions.

| Settled signed shift, model units | Probe at −24 | Probe at +24 |
|---|---:|---:|
| Reference, active minus dark | **−5.36460×10⁻⁹** | **−8.37402×10⁻⁹** |
| Reference, active minus pointer locked with writer on | −5.30032×10⁻⁹ | −8.25507×10⁻⁹ |
| Held-out, active minus dark | −2.47093×10⁻⁸ | −3.83956×10⁻⁸ |
| Held-out, active minus pointer locked with writer on | −2.44500×10⁻⁸ | −3.79784×10⁻⁸ |

For the reference dark comparison the address hardware's own net contribution was positive, +9.83×10⁻¹² and +2.25×10⁻¹¹. Redistribution of the carrier and tag between the two collectors made the total shifts negative. Halving the two assumed pointer masses in the field source alone gives −5.37310×10⁻⁹ and −8.39353×10⁻⁹. This is a sensitivity of the settled field calculation at fixed scattering dynamics. It does not predict a lighter rotor's scattering. The integrated paired energy difference closed within 3.6×10⁻¹⁵. Independent metric differentiation reproduced both shifts across all comparisons within 2.8×10⁻¹⁷.

## Scope and reproducibility

This is a finite-Hamiltonian simulation with supplied routing, energy gaps, spatial profiles, quantum action scale, terminal collection, and a weak stationary gravitational law. The settled probe predictions assume dephased support, trapped position distributions and no residual axial stress after capture. They do not describe forces during collision. There is no irreversible latch, thermal bath or reset actuator. The two address pads and their strength were fixed before scoring.

Independent scattering solvers agreed to within 1.9×10⁻¹⁵ in amplitude at the audited momenta. Increasing packet quadrature from 32 to 64 points changed one held-out aggregate by 5.61×10⁻⁴, so the final results use 256 points. The largest 128-to-256 change was 7.1×10⁻¹⁰. Branch probabilities independently reconstructed both visible-word confusion matrices. Lean and Z3 checked an ideal two-state commit/undo map, the obstruction to merging two distinct states reversibly, and the compensated address-energy balance. The reported scattering and field values are numerical.

**G85 question.** Can a finite local latch transfer a distinct commit record to an outgoing material mode before the next carrier arrives? Test whether that mode protects a stored prefix while suppressing advances on reflection. Keep its preparation, exhaustion, reset and recoil in the two-probe ledger. The crucial control is to return the spent mode coherently and see whether the old unlock path reappears.
