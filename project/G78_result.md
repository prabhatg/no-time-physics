# G78 · A finite phase source can keep a record while the memory returns to blank

**64.2388%** of reference launches produced an observed outward mark followed by a local blank receipt, even when the elementary source records for the two harmonics were orthogonal. Identical source records gave **73.3534%**. All five reference settings had a **95.0000%** outward marked departure and the same total initial energy. Returning around the writer gave zero ordered erasure at both endpoints. The survival criterion passed. The endpoint decrease was **9.115 percentage points**, below the separately preregistered 15-point suppression threshold.

## What was observed

Each launch began with a finite packet and a blank memory. The first observation at gate 112 verified a marked memory and a carrier in the outward departure region. We then propagated that branch without renormalizing. A second observation at gate 250 required the returning carrier to cross the local read port and register a blank memory. Erasure here means that this previously verified memory subsequently read blank. The probabilities use all launches, including failures to write and failures to return.

| Elementary overlap | Marked receipt | Blank receipt | Missing receipt | Verified outward mark, then blank receipt |
|---:|---:|---:|---:|---:|
| 1.00 | 18.994% | 75.363% | 5.643% | 73.353% |
| 0.75 | 14.620% | 80.208% | 5.173% | 77.079% |
| 0.50 | 18.818% | 76.227% | 4.955% | 72.277% |
| 0.25 | 24.107% | 71.017% | 4.875% | 66.582% |
| 0.00 | 26.340% | 68.797% | 4.863% | 64.239% |

The first three columns partition a separate run without an outward observation. The fourth is the sequential experiment. The gate values label the evaluator's numerical clock. The physical read is triggered by the local crossing. At gate 275, the ordinary blank-receipt probability was 70.687% with orthogonal tags and 76.035% with identical tags. The reference curve is nonmonotonic, with the highest tested erasure at overlap 0.75.

## What the phase source actually recorded

The G77 writer supplies two spatial phase factors. In G78 the first harmonic leaves a new two-position source untouched. The second acts with a phase operator exp(iθZ) on raising the memory, and its adjoint on lowering. Starting in the symmetric ground state, the source alternatives after one exchange have overlap η = cos θ. The probability of exciting the antisymmetric state in an isolated kick is 1−η². The source's free Hamiltonian is J(I−X), giving a kinetic gap 2J. The grating and turnaround retain their separate recoil coordinates.

To check whether a record survives the entire trip, a separate reversible counter tallied second-harmonic raising minus lowering events, modulo four. For each tally we computed the final state of the phase source alone, conditional on a verified outward mark and blank return. The comparisons below use root fidelity, which runs from zero for orthogonal states to one for identical states. Trace distance runs from zero for identical states to one for perfectly distinguishable states.

| Elementary overlap | Final source root fidelity, tally 0 vs −1 | Trace distance | Ordered blank, counter present | Ordered blank, no counter |
|---:|---:|---:|---:|---:|
| 1.00 | 1.000000 | 0.000000 | 73.3865% | 73.3534% |
| 0.50 | 0.975616 | 0.217755 | 72.3025% | 72.2770% |
| 0.00 | 0.000000 | 1.000000 | 64.2389% | 64.2388% |

At zero overlap, an odd number of second-harmonic exchanges puts the source in the excited parity state. An even number leaves it in the ground parity state. Free evolution preserves this distinction. Of all launches with the counter installed, 64.23867% landed in the −1 modulo four ordered-blank channel and just 0.000219% in the zero channel. The near-exclusive use of one channel explains why a strong record is compatible with frequent erasure. The source retains a parity bit. A complete chronology of exchanges would require more memory. At intermediate overlap the actual endpoint source states differ considerably from the elementary single-kick alternatives.

## Energy selectivity under held-out conditions

Gains were calibrated once per overlap using only outgoing data. The common total bank-plus-battery energy was five units per arm. Across the five reference gains, the largest absolute error from the 0.95 outward target was below 6 × 10⁻¹⁴. These gains remained fixed for the following comparisons.

| Held-out setting | Outward mark at η=1 / η=0 | Ordered erasure at η=1 | Ordered erasure at η=0 |
|---|---:|---:|---:|
| Light phase source, mass 50 | 95.000% / 94.347% | 73.353% | 0.0454% |
| Heavy phase source, mass 500 | 95.000% / 95.052% | 73.353% | 83.511% |
| Lower packet momentum | 92.447% / 92.214% | 36.847% | 43.403% |
| Higher packet momentum | 94.540% / 94.577% | 85.835% | 51.050% |
| Zero source kinetic gap | 95.000% / 95.060% | 73.353% | 73.405% |

At orthogonal tagging and light source mass, 87.848% of all launches verified an outward mark and returned with it still marked. Missing returns therefore account for little of the loss of erasure. An independent reverse-incidence scattering calculation removed the router and sent a monochromatic marked carrier through the writer, with both local supports initially in their ground states. At total energy zero, left-transmitted blank conversion was 0.0353%, 43.994% and 92.794% at source masses 50, 125 and 500. The corresponding gaps were 0.5, 0.2 and 0.05. For an incoming energy reduced by 0.5, representing excitation of the turnaround, conversion was 0.0226%, 76.633% and 95.031%. Almost every converted carrier in these tests excited the new phase source. The source gap thus changes reverse conversion even with the same fully distinguishable single-exchange record. This stationary test uses two ideal incident channels; the full return involves a finite packet and entangled hardware.

## Source budget and both gravity probes

The finite source adds 125 units of rest energy per reference arm. The writer and router each start with 50, the prepared carrier supplies 3 including its common offset, and the bank plus battery supplies 5. Total energy is **233 per arm**. The harmonic preloads range from 0.453798 to 0.454325 across overlaps. The remaining preparation energy stays at the battery port. Selecting η is an input coupling, and fabrication or switching work specific to this setting is unspecified.

| Gate-250 energy per arm, direct route | Identical records | Orthogonal records |
|---|---:|---:|
| Remaining carrier including offset | 2.405675 | 2.222428 |
| Memory | 0.172254 | 0.225234 |
| Contact interaction | 0.000768 | 0.000154 |
| Writer kinetic excitation | 0.008218 | 0.003465 |
| Router kinetic excitation | 0.413086 | 0.413059 |
| Added phase-source kinetic excitation | 0.000000 | 0.135660 |
| Latched bank | 0.453798 | 0.454197 |
| Residual battery | 4.546202 | 4.545803 |

The orthogonally tagged phase source was excited on 67.8301% of unmeasured launches at the primary gate. Its mean displacement at that gate was −0.0004811 and its centroid momentum was −0.02094 in model units. The field calculation includes the entire source history, its displaced rest energy, kinetic energy, and associated axial stress. It also includes the other two supports, the depleted carrier, memory, contact, bank and battery. Both probes sample the full unobserved ensemble.

Signed relative acceleration per unit probe separation in model units follows. Both total columns are in units of 10⁻⁵. The two changes from prepared idle are in units of 10⁻⁷.

| Overlap and route | Total at −24 | Total at +24 | Change at −24 | Change at +24 |
|---|---:|---:|---:|---:|
| 1.00, direct | +3.798624 | +6.005633 | +2.469105 | +8.257618 |
| 0.75, direct | +3.815648 | +6.032823 | +4.171588 | +10.976742 |
| 0.50, direct | +3.815657 | +6.032791 | +4.172587 | +10.973614 |
| 0.25, direct | +3.810320 | +6.024393 | +3.638803 | +10.133851 |
| 0.00, direct | +3.801954 | +6.011204 | +2.802225 | +8.814909 |
| 0.00, bypass | +3.812484 | +6.029177 | +3.855215 | +10.612177 |

The common unprogrammed, full-battery baseline at −24 and +24 was +3.774979 × 10⁻⁵ and +5.925392 × 10⁻⁵. In the orthogonal direct setting the corresponding prepared-idle values were +3.773932 × 10⁻⁵ and +5.923055 × 10⁻⁵. Relative to identical records on the direct route, the two active totals rose by **+3.3303 × 10⁻⁸** and **+5.5709 × 10⁻⁸**. The isolated new phase-source sector contributed +2.6299 × 10⁻⁸ and +4.4403 × 10⁻⁸ above its prepared idle. The intermediate settings give larger signals. A finer retarded-metric calculation changed any total by at most 1.03 × 10⁻¹¹ and the paired endpoint differences by less than 4.9 × 10⁻¹⁴. These comparisons address numerical resolution within the stipulated field model.

## Validation and scope

Using the old G77 gain and identical records recovered its 73.6568% ordered erasure. Propagating both receipt bits explicitly agreed within 1.71 × 10⁻¹⁴ and gave zero inconsistent copies. A separate four-register matrix evolution agreed with the Fourier counter amplitudes to 2.21 × 10⁻¹⁵. The initial oracle comparison required a correction to the order of its array axes. All primary scoring and calibration were independent of that diagnostic. Lean verifies the isolated overlap and kick-energy identities, the parity-flip algebra and preservation of parity by the free source generator. Z3 checks the isolated energy and budget identities. The reported packet and probe probabilities are numerical.

The model supplies a lattice, clock for evolution, finite tapered grating, relative coupling rule, local read port and single extended memory mode. The new source has two bounded mechanical positions. The background field law is linearized 3+1 Einstein gravity with a specified axial stress completion, no incoming wave, and ℏ=c=1, G=0.001. This is a simulation of a reusable parity record and a local logical blank read. It does not derive a thermodynamic reset cost, a microscopic phase-preparation mechanism, or gravity from events.

**G79.** Test whether retuning only the return-active harmonic for the light source's measured excitation gap restores ordered erasure while its parity record remains perfectly distinguishable. Freeze the correction from energy and momentum matching before testing the finite packet. Hold out an incident momentum and the alternate router recoil channel. Keep the preparation budget fixed and track any change of outward yield.
