# G46 supplement · A calibration-equivalent pair of finite switches
Private research checkpoint · 7 December 2026

**Two finite quantum switches can give the same calibrated bits and reflection, yet favor opposite bits on the same held-out preparation.** The original G46 produced a bit by routing the head through a prescribed potential on each output bridge. Its archive replayed all 302 decisions. Here each bridge exchanges a mobile excitation with an initially empty neighboring switch. An excitation can reside on that switch, return, or exit through a separately counted leakage lead. This realizes the routed read through pairwise terms. A complete G45 controlled charge-copy and an enduring receiver remain open.

## Calibration, and exactly what it leaves free

In one conserved excitation sector the head or either switch carries the excitation. A two-state memory independently carries one P/B excitation. It has Hamiltonian [[0,g],[g,d]]. From a central site the head can reach either bridge, each of bare offset +1. It hops to the adjacent switch with amplitude −λ. The switch gap is 16+D, and its memory-dependent part is a density–density coupling. On the one branch D=D_f for P, D_n for B; the other branch interchanges them. All head and leakage leads carry the same carrier offset 16 and nearest-neighbor hopping −1. This branch preference and the graph are apparatus inputs.

With frozen memory, no leakage, and head kinetic energy ε, elimination of the switch gives a scalar bridge offset

    V(ε) = 1 + λ²/(ε−D).

At band center the desired offset is zero and the suppressed one is U. The original wrong-port fraction 1/(2+U²)=.01 fixes U=√98. For any chosen λ set D_f=λ², D_n=λ²/(1−U). At ε=0 this reproduces both static potentials and hence the entire frozen on-shell routing experiment. We selected λ=1 and 2 before scoring and applied the same design rule to each. For a pointer input at d=2,g=0 both gave one .987531, zero .009975, reflected .002494. The reverse input interchanged the two bit rates. The calibrated 99% is conditional on delivery.

For D=aλ² the difference of the two rational self-energy numerators after cross-multiplication is (λ₁²−λ₂²)ε. Away from poles, distinct positive strengths give distinct effective offsets at every nonzero ε. This proves underidentification from the single calibration. It does not assert that every port measurement separates the designs. At g≠0 the memory evolves during the switch dwell and the scalar denominator becomes a two-by-two resolvent. The joint scattering calculation handles this explicitly.

## Predictions on a second gap

These are probabilities per incoming head for d=.4, g=.2, upper memory eigenstate, k=.7, closed leak leads. The eigenenergy change is counted across all returns and deliveries. The unaltered parent implementation supplies the static benchmark.

| Apparatus | Reflected | Delivered one | Delivered zero | Memory changed energy state |
|---|---:|---:|---:|---:|
| Original static bridge | .00557 | .15828 | .83615 | 0.27092 |
| Finite switch, λ=1 | .12883 | .49554 | .37564 | .02404 |
| Finite switch, λ=2 | .09497 | .31050 | .59452 | .32029 |

For the same incoming head the most likely delivered bit reverses between the finite switches. A downhill memory transition adds √(.4²+4×.2²)=.565685 model energy units to the head. Its **frequency** distinguishes the switches even when the shift size is identical. At k=.1 the reverse transition is outside the head band and the uphill flux vanishes. On the lower input at k=.7 the two reflection probabilities were .13309 and .44058, against .02637 for the static contact.

Holding incident k=π/2 and g=.2 fixed isolates the gap change. On the lower input at d=2 the finite designs delivered a one with probabilities .98935 and .98704. At d=.4 these fell to .80669 and .82965. Their memory-transition rates at the second gap were .37553 and .27544. The larger differences at k=.7 therefore include incident head energy as a second controlled variable. At d=0 swapping both memory sites, both bridges, both switches and their leakage arms leaves the Hamiltonian invariant. Parity inputs then give equal one/zero flux even after resolving final memory energy. These are comparisons between constructed Hamiltonians. Selecting the one realized by an actual material requires measurements.

## Switch occupation, leakage, and resetting the local switch

Opening both leak connections with η=.25 lets excitation escape through two additional ordinary leads. At d=.4, k=π/2, lower input and λ=1, the per-launch probabilities were .03293 reflected, .70330 one, .11674 zero, .08475 and .06228 in the two leaks. The 14.70% leaked probability would be hidden by normalizing the delivered bits alone. The five-lead system conserves probability and energy.

An independent finite simulation launched a Gaussian packet down a 220-site input rail. Among the sampled times, the largest switch population was .153991 at t=24 for the lower input, λ=1 and η=0. For that state, swapping the two switches into two blank, decoupled dump modes transfers 2.46385 carrier energy units on average. The drive performing that counterfactual swap supplies another .0814713 units of work: removal of .0280330 in conditional switch energy and of −.1095043 in bond energy. The complete reset identity is W=−⟨conditional offset + all switch bonds⟩. Resetting the switch leaves the dump carrying the excitation and its correlations. Dump preparation, erasure, isolation of a receiver and a work source for the reset are outside this Hamiltonian. Without the swap, switch occupation in all eight tested wavepackets was below 6.6×10⁻¹² by the sampled times 80 and 100. These late values establish return toward the ready state for these inputs only.

## Independent checks

The primary comparison comprises 80 incident configurations, 800 stationary channels and 1,560 numerical decisions. In the finite rail, eight packets and seven time windows gave 209 decisions. All passed. Maximum stationary probability deficit was 1.12×10⁻¹⁵. At t=80 the five finite port probabilities, obtained by counting the packet beyond eight sites of each lead, matched incident-spectrum-weighted stationary predictions within 4.06×10⁻¹¹. Norm drift was under 6.7×10⁻¹⁵. Total energy including the carrier agreed within 1.1×10⁻¹³. Reset ledger errors were below 1.39×10⁻¹⁶.

For a separately specified check after the primary score, the finite readout measured kinetic energy directly from adjacent-site amplitude correlations in each lead, projected onto the outgoing memory energy. Eighty energy branches supplied 144 decisions, all passing. On branches of probability above .0001 the maximum conditional-mean difference from the stationary prediction was 3.98×10⁻⁸. For example, for the upper input, λ=2, η=0 and the delivered-one/lower-memory branch, the finite value was .5688333850 versus .5688333852 predicted. These are outgoing kinetic energies; filtering across the bandwidth of the incoming packet explains the difference from the monochromatic energy gain .565685. A stationary ledger using conserved total energy and dispersion alone is a kinematic check. The finite lead-bond reading tests that quantity independently.

Lean 4 checked 11 algebraic claims including elimination, equality at band center, dispersive separation, the impossibility of one static offset matching a nonzero exchange at two regular energies, the two-channel adjugate, equal flux for parity-related amplitudes, band exclusion and reset bookkeeping. Z3 separately returned 10 unsatisfiable negations and three satisfiable witnesses. The reduction from the Hamiltonian to the algebra and the interpretation of an outgoing lead as a bit are specified modeling steps. The port probabilities and finite-system evolution were computed numerically. The static rule’s held-out failures and both finite alternatives are retained in the tables. There were zero missed numerical cutoffs.

## Physical inputs and remaining question

The clock used to propagate the packet is the supplied Schrödinger evolution parameter, with action per radian κ=1. The stationary construction supplies coherent incoming lead phases, the preparation basis and a band dispersion. The packet supplies wavenumber, launch distance and width. Spatial inputs are the graph, the two labeled ports, unit lattice spacing, lead lengths and an eight-site exclusion for the finite audit. Other inputs are the memory energies and exchange, carrier offset, all contact signs, switch detunings, microscopic exchange strengths, and optional leak bonds. The reader gets a port; the kinetic-energy check additionally resolves memory energy and neighboring rail correlations. The reset audit uses externally chosen times and an ideal local swap. No empirical clock, ruler, Planck constant, electromagnetic interaction, relativistic dynamics or gravitational tide was inferred here.

The original G46 result and preregistration remain separately addressable. G47 remains the next open experiment: intercept the routed excitation with a finite receiver, allow escape, and test two successive local retrieval attempts with their full energy and leakage ledgers. The switch results identify incoming port, energy and leakage distributions for that receiver.
