# G79 · A pitch predicted from recoil restores a verified blank return

With the light phase source from G78, changing only the second grating period raised the probability of a verified outbound mark followed by a blank return receipt from **0.0454% to 78.2785% of all simulated launches**. The source retained its perfectly distinguishable even/odd exchange record. The correction came from the independently specified energy gap, without fitting any return data.

Changing the pitch also lowered the outward write probability from 94.3471% to 93.1860%. The 1.1611 percentage-point drop exceeded the separate one-point preservation tolerance. A preregistered follow-up redistributed the same stored energy between the two harmonics, matching the original outward yield to within 7 × 10⁻¹³ in absolute probability. At this common yield, **79.3413%** of launches produced verified erasure. Both corrected bypass controls gave zero within roundoff.

## Predicting the period

On this lattice, a carrier of kinetic energy ε has positive wave number k(ε) = arccos(−ε/2). A memory-lowering event releases Δ = 0.8 energy units. The light phase source, initially in its ground state, takes δ = 1/(Ma²) = 0.5, with M = 50 and site separation a = 0.2. At the reference total energy E = 0 the returning marked carrier has momentum −k(E−Δ) = −1.15927948. After the memory goes blank and the phase source is excited, the outgoing momentum is −k(E−δ) = −1.31811607. The carrier therefore needs a momentum change of −0.15883659 radians per lattice site.

The lowering transition is the complex conjugate of the raising transition. Its required raising slope is thus **+0.15883659 radians/site**, giving a period of **39.55754 sites**. The inherited second slope was +0.41151685, or 15.26836 sites. The first harmonic remained at −0.41151685. The new profile is fixed in the apparatus and is the same on both passes. There is no direction-dependent switch. The calculation uses the unexcited turnaround channel to select the pitch. The excited channel and finite-packet scores serve as tests.

## Finite-packet return

A launch starts with a blank memory and a finite packet. At gate 112 a separate measurement verifies the mark and finds the carrier past the writer on the outward path. Its unnormalized selected state propagates to gate 250. A blank receipt requires the returning carrier to cross the local read port and copy a blank memory. Each joint probability below uses all original launches. In separate runs without the outward measurement, the three ordinary receipt categories sum to one.

| Reference configuration | Marked outward departure | Ordinary blank receipt | Ordinary marked receipt | No receipt | Verified mark, then blank |
|---|---:|---:|---:|---:|---:|
| Inherited pitch, direct | 94.3471% | 5.1940% | 87.8629% | 6.9431% | 0.0454% |
| Predicted pitch, direct | 93.1860% | 84.9774% | 8.3669% | 6.6556% | 78.2785% |
| Predicted pitch, bypass | 93.1860% | 6.5686% | 86.2406% | 7.1908% | 0.0000% |
| Predicted pitch, matched write yield, direct | 94.3471% | 84.8591% | 8.4022% | 6.7386% | 79.3413% |
| Predicted pitch, matched write yield, bypass | 94.3471% | 5.4310% | 87.3001% | 7.2690% | 0.0000% |

The return gain over the inherited configuration was **78.2331 percentage points** with fixed amplitudes. The gain over the corrected bypass was **78.2785 points**. Both exceeded the frozen 25-point thresholds. A control that moved the slope by the same amount in the opposite direction gave 0.0056% verified erasure. At the later gate of 275 the ordinary blank-receipt probabilities were 5.2213% inherited, 86.4480% corrected and 86.3796% corrected at matched write yield.

The original calibration used equal harmonic amplitudes. The follow-up rotated this amplitude pair by changing α from π/4 to 0.76427071 radians. Only the outward score determined α. The sum of the two squared amplitudes stayed fixed at every site. The outcome establishes recovery at equal initial writing probability and equal energy in the stipulated preparation model.

## Does one predicted pitch transfer?

| Finite-packet incident momentum | Inherited ordered blank | Predicted ordered blank | Gain, percentage points | Inherited / predicted outward yield |
|---|---:|---:|---:|---:|
| k₀−0.12 | 0.0685% | 39.3650% | +39.296 | 91.588% / 88.675% |
| k₀ | 0.0454% | 78.2785% | +78.233 | 94.347% / 93.186% |
| k₀+0.12 | 0.0249% | 87.6098% | +87.585 | 94.346% / 93.422% |

Both held-out momenta passed the 25-point gain criterion at the primary gate. Outward equality was calibrated only in the separate reference comparison. For the lower-momentum corrected packet, 42.4303% of all launches were marked and past the writer at 112 yet lacked a receipt at 250. The reported probability is specific to this read window.

An independent computation removed the turnaround and sent a right-incident marked carrier of unit flux through the isolated writer. It measured transmission of a blank carrier to the left. The reference prediction used the ground router channel; excitation of the router lowers the energy available to the writer subsystem by 0.5.

| Incident packet center | Ground router, inherited / predicted blank transmission | Excited router, inherited / predicted blank transmission |
|---|---:|---:|
| k₀−0.12 | 0.0095% / 97.3828% | 0.3601% / 63.0768% |
| k₀ | 0.0353% / **97.4087%** | 0.0226% / **89.6151%** |
| k₀+0.12 | 0.0543% / 96.0254% | 0.0074% / 97.1878% |

The independent excited-channel test passed. Its reference-energy optimum from the same kinematics would have a slope of 0.18398566, leaving a mismatch of 0.02514907 at the actual pitch. In the full reference packet, 13.6300 percentage points of ordered erasure ended with the router in its ground state and 64.6484 with it excited. Those are final measured branch weights per launch. The stationary probabilities use independently prepared incident channels.

## The phase source kept its record

The second harmonic flips phase-source parity at each exchange. Free evolution preserves it. An auxiliary reversible counter tallied its net raising minus lowering exchanges modulo four in a separate experiment. After an observed outward mark and blank receipt, the phase source was in its ground parity state for even tallies and its excited parity state for odd tallies. For tally zero versus minus one modulo four, the final reduced states had trace distance **1.000000** for both corrected configurations. The corrected root fidelity computed from the two-state density matrices was below 6 × 10⁻⁹, consistent with the exact parity construction.

With the counter, the corrected ordered-blank total was 78.2736% and the minus-one channel alone accounted for 78.2474% of all launches. Without the counter the total was 78.2785%. A fully retained parity bit is compatible with effective transfer because nearly all successful returns use the same net exchange class. This parity bit does not encode the entire history of the launch.

## Resource ledger and both gravity probes

Each arm started with 150 units of support rest energy (three masses of 50), 3 units in the carrier and 5 in the preparation system. The fixed writer preload was 0.45419746 units, and the remaining battery held 4.54580254. The prescribed independent local latches store squared amplitude, making the total insensitive to spatial phase at fixed magnitudes. This assumption does not price a microscopic device for fabricating the longer period.

| Gate-250 expectation per arm, direct | Inherited | Predicted | Predicted at matched yield |
|---|---:|---:|---:|
| Carrier, including common offset | 1.822060 | 2.075798 | 2.069519 |
| Stored memory | 0.756319 | 0.087627 | 0.088351 |
| Contact interaction | −0.000246 | 0.000925 | 0.000932 |
| Writer kinetic energy | 0.005072 | 0.003622 | 0.003694 |
| Router kinetic energy | 0.411221 | 0.412198 | 0.412135 |
| Phase-source kinetic energy | 0.005573 | 0.419830 | 0.425369 |

The energy released by the memory reappeared primarily in the phase source and carrier. With the predicted pitch the phase-source centroid displacement at gate 250 was +0.003013 and its centroid momentum was −0.008189. The two gravity probes use the full unconditioned history, including moving rest energies, axial stress, both preparation components and the carrier–memory interaction.

| Signed relative acceleration per unit separation, model units | Probe at −24 | Probe at +24 |
|---|---:|---:|
| Common unprogrammed idle, full battery | +2.232092 × 10⁻⁵ | +3.476994 × 10⁻⁵ |
| Common prepared idle | +2.231045 × 10⁻⁵ | +3.474657 × 10⁻⁵ |
| Inherited, direct | +2.269413 × 10⁻⁵ | +3.579989 × 10⁻⁵ |
| Predicted, direct | +2.271239 × 10⁻⁵ | +3.579833 × 10⁻⁵ |
| Predicted, bypass | +2.265803 × 10⁻⁵ | +3.572486 × 10⁻⁵ |
| Predicted at matched write yield, direct | +2.271840 × 10⁻⁵ | +3.582407 × 10⁻⁵ |
| Predicted minus inherited, direct | +1.82625 × 10⁻⁸ | −1.56148 × 10⁻⁹ |
| Matched-yield predicted minus inherited, direct | +2.42745 × 10⁻⁸ | +2.41792 × 10⁻⁸ |

On the pure pitch change, the phase-source sector alone contributed +1.98002 × 10⁻⁷ and +3.18536 × 10⁻⁷ relative to prepared idle. The other histories largely cancel this sector in the comparison between textures. The small negative shift at the positive head retained its sign under numerical refinement. The independent metric-based evaluation changed any total by at most 1.01 × 10⁻¹¹ and either direct pitch-change difference by less than 8.7 × 10⁻¹³. The archive contains all per-sector values and signed differences from prepared idle.

## Verification and scope

The finite model reproduces the G78 light-source baseline. Independent explicit-bit propagation agreed within 3.25 × 10⁻¹⁴ and gave zero inconsistent copies. Direct evolution of the modulo-four counter agreed with the Fourier counter amplitudes to 1.38 × 10⁻¹⁵. The calculations check norm, total energy, all receipt outcomes and stationary flux unitarity. Lean checks the phase-matching identity and its converse, energy balance, same-preload redistribution and parity algebra. Z3 verifies the scalar slope and preload identities. Conversion efficiencies and probe readings are numerical results.

The lattice dispersion, two-site recoil spectra, initial phase texture, local read coupling, finite memory mode and numerical evaluation gates are supplied. The gravitational predictions assume a specified axial stress completion and linearized 3+1 retarded Einstein dynamics, with ℏ=c=1 and G=.001. The source has perfect parity only within these model assumptions. No universal erasure law, autonomous preparation cost, derived time scale or laboratory gravitational measurement follows from this simulation.

**G80.** Replace the evaluator's outbound projection at 112 with a physical local witness that records a marked departure when the packet crosses the outward port. Read that witness at the return port together with the blank receipt. Test whether one launch still supplies both records across the reference and delayed lower-momentum packets. Include the witness's energy and recoil in the two probe predictions.
