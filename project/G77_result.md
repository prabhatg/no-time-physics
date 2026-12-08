# G77 · A fixed writer can erase a mark on the return trip

The returning packet erased a previously verified mark on **73.6568% of all reference launches** through the two-harmonic writer. Passing through a single-harmonic writer calibrated to the same outward yield gave **0.000365%**. Returning around the two-harmonic writer gave zero to numerical precision. These are simulated joint probabilities for a marked outward departure followed by a local blank receipt. The result includes failed departures, reflections and late returns in its denominator.

The original calibration target was missed. G76's single harmonic produced an outward mark and departure on 98.9767% of launches. The best paired gain in the frozen scan was 1.01691484, giving 98.3353%. The 0.6414 percentage-point gap exceeded the permitted 0.5 points. The primary composite criterion therefore failed. A separately frozen comparison reduced the single writer's gain to 0.96285085 and matched the paired yield to 3.2 × 10⁻¹² in absolute probability. This second comparison establishes erasure at the lower common yield.

## What the instrument read

The reference starts with a finite packet, a blank extended memory and symmetric ground states of the two moving supports. The same waveguide first carries the packet through the writer and then turns it back at site 150. An equal-length bypass can avoid a second interaction. Direct return uses exactly the same writer as outward travel. At a local crossing on the return path, the packet toggles a receipt bit and copies the memory value to a separate bit. A reverse crossing undoes the operation. The read has no programmed clock trigger. Gate 250 is an evaluator coordinate used to count the outcomes.

| Reference setting | Marked receipt | Blank receipt | No receipt | Verified outward mark, then blank receipt |
|---|---:|---:|---:|---:|
| Original single, direct | 91.927% | 1.004% | 7.069% | 0.000394% |
| Matched single, direct | 91.344% | 1.637% | 7.018% | 0.000365% |
| Paired, bypass | 91.555% | 1.637% | 6.808% | 0.000000% |
| Paired, direct | 19.229% | 74.939% | 5.831% | 73.657% |

The first three columns are exclusive outcomes on the unobserved launch ensemble. The last column comes from a separate sequential measurement. At 112 we project onto a marked memory and a carrier past the writer in the outward departure region. We propagate this branch without renormalization and require an actual blank return receipt at 250. This distinguishes erasure from an initial failure to write or a missing packet. At the later evaluation gate of 275, the paired direct run gave 75.525% blank, 21.463% marked and 3.013% missing on the unobserved ensemble.

## Transfer with the two gains held fixed

| Setting | Verified mark then blank, paired direct | Gain over matched single, points | Paired minus adjusted single outward yield, points |
|---|---:|---:|---:|
| Reference | 73.657% | +73.656 | +0.000 |
| Lighter writer | 73.685% | +73.685 | +0.179 |
| Lighter router | 40.538% | +40.538 | +0.000009 |
| Heavier supports | 94.369% | +94.369 | −0.819 |
| Lower carrier momentum | 34.810% | +34.810 | −3.253 |
| Higher carrier momentum | 91.129% | +91.128 | +1.482 |

All five held-out cases cleared the 25-point improvement over both the matched single and the paired bypass. Equality of outward yield was imposed only at reference. The widest held-out mismatch was 3.253 points. The original full-gain single also gave essentially zero ordered erasure in every case. In the zero-coupling control no mark formed. With rigid supports, the fixed paired writer gave 97.869% verified mark then blank return. This finite-packet control and the stationary benchmark below address different questions.

## What changed in the interaction

The original grating has a writing term proportional to exp[iq(x−u)] with q = k₁−k₀. Its lowering term supplies −q. A marked packet traveling back from −k₁ to −k₀ requires +q. In the paired writer both harmonics are present throughout the experiment, so its lowering term supplies that component as well. The taper, route, gap and packet remained fixed. A two-site quantum support at displacement u controls the sampled phase and can absorb kinetic energy.

An independent calculation removed the router and solved stationary scattering at the packet's central energy, using flux-normalized channels at both ends. For the paired writer the blank-to-marked ground-support channel converted **98.6534%** forward and **98.6534%** in the reciprocal direction. The adjusted single gave **98.4520%** forward and **0.000265%** reverse. Over the six inputs, the real paired writer's entire scattering matrix agreed with its transpose to numerical roundoff. This verifies the isolated writer's reciprocity. In the full finite-packet run, different arrival momenta and excited recoil channels affect the return.

Of the 73.657 percentage points of ordered erasure at reference, **14.715** ended with the router in its ground state and **58.941** with it excited. Of the previously marked launches that returned still marked, **0.185** points had a ground-state router and **18.685** an excited one. The excitation label is a final-state projection. These numbers describe correlations and do not establish an independent causal effect of the recoil channel.

## Energy accounting and both gravitational readings

Each arm starts with a five-unit preparation battery. A local latched pair of quadratures stores energy equal to the squared modulus of each harmonic amplitude, summed over the 49 writer sites. The paired writer used **0.584640** units and left **4.415360** at the battery. The original single used **0.282676**, and the adjusted single used **0.262064**, leaving **4.737936** for the latter. Programming thus relocates energy across the source. The bank remains latched during scattering, and energy is debited from the battery exactly once. The assumed stiffness and reversible preload set this cost. Build-up transients and latch microphysics are outside the model.

| Energy per arm at gate 250, direct return | Matched single | Paired |
|---|---:|---:|
| Carrier, including common offset | 1.797179 | 2.396539 |
| Stored memory | 0.786627 | 0.174850 |
| Carrier–writer interaction | 0.000212 | 0.000812 |
| Writer kinetic excitation | 0.003040 | 0.014858 |
| Router kinetic excitation | 0.412943 | 0.412941 |
| Latched preparation and remaining battery | 5.000000 | 5.000000 |

Adding both 50-unit support rest energies gives 108 units per arm. As the paired writer erased the memory, the carrier regained energy. The probes use the unconditioned energy histories of two mirrored arms, including the rest-energy displacements, both kinetic energies and the compensating axial stress. Static bank and battery contributions enter separately at their actual locations.

| Signed tidal acceleration per unit separation in model units | Head at −24 | Head at +24 |
|---|---:|---:|
| Common unprogrammed idle, full battery | +1.203501 × 10⁻⁵ | +1.844729 × 10⁻⁵ |
| Paired, prepared idle | +1.202154 × 10⁻⁵ | +1.841721 × 10⁻⁵ |
| Original single, direct | +1.247552 × 10⁻⁵ | +1.964973 × 10⁻⁵ |
| Matched single, direct | +1.246365 × 10⁻⁵ | +1.962157 × 10⁻⁵ |
| Paired, direct | +1.230133 × 10⁻⁵ | +1.933938 × 10⁻⁵ |
| Paired, bypass | +1.245331 × 10⁻⁵ | +1.959588 × 10⁻⁵ |
| Paired minus matched single, direct | −1.62319 × 10⁻⁷ | −2.82190 × 10⁻⁷ |

Preparation alone shifts the paired heads by −1.34723 × 10⁻⁸ and −3.00828 × 10⁻⁸ relative to the common idle. The probe response also includes the changed memory and carrier histories. The independent differenced-metric/refined-grid evaluation changed any total by at most 1.09 × 10⁻¹¹, and the paired-minus-matched direct difference by at most 3.1 × 10⁻¹³. The archive includes both single-writer bypasses and all sector contributions.

## Scope and verification

This is a reversible scattering model of a logical blank read. It supplies a lattice pitch of 0.2, a clock for evolution, a 0.8 memory gap, grating phase, route, finite kinetic supports and a single spatially extended memory mode. Gravity uses a prescribed 3+1 linearized retarded Einstein field on a flat background with no incoming wave, fixed head kernels, a one-dimensional axial stress completion and ℏ = c = 1, G = 0.001. The model does not derive the action scale, intra-memory transport, preparation dynamics or gravity. No thermodynamic reset work or laboratory gravitational sensitivity was measured.

The independent explicit-bit propagation agreed within 1.7 × 10⁻¹⁴ and gave zero inconsistent copies. G76's single-writer marked-return probabilities were reproduced within 10⁻⁸. Lean checks the harmonic cancellation, reverse momentum and budget identities. Z3 checks the reverse-momentum and fixed-budget identities. The odds and probe readings are numerical. The README maps each result to its raw CSV and replay command.

**G78.** Give the phase preparation a finite dynamical source that can retain a distinguishable record of which harmonic exchanged momentum. At the same outward writing probability and total preparation energy, vary the overlap of the two possible final source states. Test how much ordered return erasure survives when the phase-setting hardware itself can carry information, and include its excitation and recoil in both probe predictions.
