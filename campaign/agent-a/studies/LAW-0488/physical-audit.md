# Physical audit

**Self-review.** Same author as the study. [physicalcheck.py](physicalcheck.py) was written separately from the other scripts and repeats the data arithmetic in 40-digit decimals. Independent physical review is open.

|Objection|Check|Disposition|
|---|---|---|
|**The frozen test pair is not matched.** ABAB and AABB dwell at different controller states. A state-dependent loss gives a first-order difference with no new physics.|Dwell and edge counts for all six words. With rates 1:2:3 and unit rate times dwell .01 the frozen pair differs by .019.|**Material. The frozen design is withdrawn and replaced**, labelled as a change after the freeze: odd pair ABAB, BABA against even pair ABBA, BAAB. First order cancels. The remainder is second order, 1.9 × 10⁻⁴ in the same example, and scales as dwell squared.|
|Who pays for the quantum that the one-qubit record emits?|Energy ledger over 2,731 closed words through length 12. A events do no work. B events deliver the order bit times ℏω, at most half a quantum per event.|Resolved. The B drive pays. The drive is a phase reference in the sense of the Wigner–Araki–Yanase theorem and is counted as supplied.|
|Then the drive's photon number is an additive record that sees order.|It differs by one quantum between odd and even words.|Scope-limiting. A drive able to apply the reflection coherently has a number spread far above one, so the missing quantum cannot be resolved. A number-state drive cannot apply the reflection.|
|A record that radiates will emit in mid-history.|Exact populations after each event and a direct calculation with decay between events.|Resolved and reported as the stated residual: ¾ to 9/4 times γτ for even four-event words.|
|Thermal quanta excite the record without any history.|Not modelled.|Open. At occupation n̄ the false-mark rate is of order n̄γ times the window. It adds equally to both arms.|
|Does an odd closure signal to a distant party?|Spectator entangled with the probes: its state changes by 0 between odd and even in 2,000 random cases.|Resolved. The sign is a joint property of the two probes.|
|Ion data: the gate closes two loops of phase π/4 each. Neither is the sign −1.|—|Scope-limiting. The mapping applies M1 to any nontrivial central phase, once per gate. Stated in [data.md](data.md).|
|Ion data: preparation and readout corrections could hide a mark that fires at readout.|—|Open.|
|Giant atom: the phase is a propagation phase and the maximum rate is the top of a fitted law.|Two published numbers for the residual disagree by a factor of six.|Scope-limiting. Kept as descriptive, looser value carried.|
|Moving clock: the measurement is of Doppler-shifted frequencies. The clock deficit is inferred through a kinematic test theory.|Coefficient 7.9956 recomputed three ways.|Resolved for the arithmetic. The erratum to the source was not readable in this session. Recheck.|
|For real rotations, could a classical pointer record the order of two half turns?|The two half turns commute as rotations of any body.|Resolved. No orientation record exists. Only spinors differ, by a phase.|
|Conservation, backreaction and locality of the device itself.|Both gates commute with the two probe labels. Only multiples of the identity commute with both gates on the carrier.|Resolved for the finite model. The model has no spatial locality to audit. It is a device algebra.|

**Rival with the same information.** Ordinary quantum mechanics on a fundamental spacetime predicts every number in this study. A classical device with a parity memory reproduces every mark. The strongest remaining falsifier of the main claim is a dwell-independent difference between the odd and even pairs on a meter whose response is fixed by event type.
