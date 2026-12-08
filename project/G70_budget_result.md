# G70 supplement · Can a finite recoil reservoir pay for a phase-sensitive click?

Private research record, 7 December 2026. Yes, in this exchange model. A register supplied from a reservoir with a fixed number of quanta clicked substantially more often when the four acoustic packets retained their relative phases. Independently dephasing the packets preserved their complete joint occupation probabilities and every packet's mean energy. The two preparations gave the same first-mark probability. Their responses separated over the subsequent marks.

## Original comparison and the stricter test

We replayed both parts of the archived G70 checkpoint. At excitation gap 10⁻⁷ the original four coherent-state packets gave at least one click on 71.193% and 69.895% of launches in the two held-out geometries. After independent number dephasing the corresponding probabilities were 37.058% and 36.991%. Its primary run passed 90 of 92 checks. The two failures were the prescribed large-population drive approximation at gap 10⁻⁶. The full finite channel and classical-drive approximation differed in five-outcome total variation by .053735 and .054895, above .05. Those are retained negative results. Independently testing the clock in the original archive also showed that powering an excitation did not supply a reliable tag for the click. [Original G70 report](G70_result.md)

The original coherent preparations used a mean energy constraint. A pure Glauber coherent state has a Poisson distribution over excitation number with an unbounded tail. The supplement replaced that input with an exactly finite reservoir, imposed the recoil budget on each launch, and reused the original pulse angles without a new fit. The state now has coherence between allocations of a fixed total number of quanta. A single packet viewed on its own has diagonal number statistics. The control dephases each packet separately, removing coherence across allocations while preserving the full joint energy distribution.

| Gap | Geometry | Quanta available | Mean total packet energy | Any click, intact | Any click, dephased |
|---|---|---:|---:|---:|---:|
| 10⁻⁷ | Perpendicular reference | 454 | 3.30789×10⁻⁶ | 44.533% | 20.656% |
| 10⁻⁷ | First tilt, impedance .9 | 454 | 6.68160×10⁻⁶ | 71.249% | 37.076% |
| 10⁻⁷ | Second tilt, impedance 1.6 | 454 | 6.43222×10⁻⁶ | 69.948% | 37.009% |
| 10⁻⁶ | Perpendicular reference | 45 | 3.30789×10⁻⁶ | 42.225% | 20.028% |
| 10⁻⁶ | First tilt, impedance .9 | 45 | 6.68160×10⁻⁶ | 67.921% | 36.003% |
| 10⁻⁶ | Second tilt, impedance 1.6 | 45 | 6.43222×10⁻⁶ | 66.529% | 35.826% |

Denominators are all launches. Silent launches are included. At the lower gap the first-mark probabilities on the held-outs were .116856 and .133278 for both preparations. All four relative-phase interventions compared across the two held-outs and gaps exceeded the .01 total-variation threshold on the full first-click distribution. Shifting all packet phases together by .83 radians left the probabilities invariant to 2.23×10⁻¹⁶. That control distinguishes the physically used relative phase from an overall phase convention in this model.

## Where the energy comes from

The G68/G69 hub plus register has mass 4.4 and receives momentum .02. The available acoustic recoil energy is B=.02²/(2×4.4)=4.54545×10⁻⁵ in model units. In G70 each temporal packet receives mean energy Eₖ=.1∫(vₓ+n·v)²dt from the two port velocities. The passive-rod balance bounds their sum by B for the materials tested. Directions, impedances, sound speeds, integration windows and the extraction coefficient come from the parent apparatus. The energy accessible to an equal-gap reservoir is NΔ, where N=floor(B/Δ); the remainder stays unused. The detector and record start blank.

Each resonant splitter releases a fraction fₖ=Eₖ/(NΔ−Σⱼ<ₖEⱼ) of the remaining reservoir in expectation. A reservoir holding r quanta emits n with amplitude proportional to the square root of the binomial probability, multiplied by exp(inφₖ). The joint number probabilities for the four input packets and the unspent reservoir are multinomial. Squaring the amplitudes gives the same probabilities for the independently dephased preparation. Unmeasured packet occupations need not be assigned definite values on the coherent runs. The total reservoir plus packets remains exactly N in either preparation.

A resonant Jaynes–Cummings exchange rotates |ready,n〉 and |bright,n−1〉 by θ√n. The project supplied this law, equal gaps, θ=.0930433 or .298316 and efficiency .55. A bright excitation is transferred with that efficiency into a stable one-quantum record. Misses retain the remaining bright amplitude. After a click the later packets pass without interacting. All gains came from the parent calibration on its first reference click; no supplemental fit used a held-out material. [Jaynes–Cummings model review](https://doi.org/10.1080/09500349314551321)

An elementary one-quantum example explains how shape and phase enter. For amplitudes a and b to put one quantum in the first or second packet, the second click can receive amplitude from either packet. After the first miss the earlier path has amplitude multiplier r=√(1−η). With s=sin θ, c=cos θ and relative phase φ, the excess second-click probability over independent dephasing equals 2ηs²abrc cos φ for real nonnegative a,b. The earlier and later paths end in the same outgoing field and record. Dephasing removes the cross term without changing a² or b². More general classical phase-sensitive readouts may also distinguish these preparations. This experiment addresses the specified passive channel and contains no quantum-gravity observation.

At gap 10⁻⁴, even one record quantum costs more than the available recoil. With ground-state auxiliaries and a strict upper bound on each launch's energy, a passive exchange cannot produce the record. The original mean-budget coherent source instead had an upper click bound of 36.53% from its vacuum probability; a mean constraint allows individual energetic trials. These calculations have different premises.

## Evidence, assumptions and replay

The no-click state consists of 2×2 density blocks indexed by total remaining number k. Tracing an outgoing packet with m quanta takes the state into block k−m. This is exact for the specified number-conserving channel. The computed ledger includes the residual reservoir on clicked branches, passed quanta, the bright excitation and the record. Accumulated closure errors were below 7.40×10⁻¹³ quanta. Independent small-system evolution explicitly enumerated the complete five-mode input and exponentiated the coupled Hamiltonian in every occupied sector. It agreed for both preparations to 4.45×10⁻¹⁶.

All 75 supplemental numerical checks passed. Six Lean statements cover local sector counting, the read energy ledger, the subgap obstruction and phase/interference algebra. Five Z3 queries returned UNSAT and one returned an explicit SAT witness. The archive contains solver inputs, proofs, logs and every readout. The formal algebra does not verify a physical recoil-to-packet converter.

There is still a supplied transformation from mechanical recoil into a number-resolved reservoir and its packet sequence. Preparing a fixed-number acoustic state, preserving relative phase, switching the couplings, identifying the four temporal modes and carrying their momentum are unmodeled physical resources. The four intervals remain .6 model time units apart. This supplement carries forward the input energy data; it computes no new clock resolution, gravitational tide, metric, absolute time or distance. The reference's reduced action .8 and the original linearized gravity benchmark remain external inputs where used. G71's open comparison is still to generate the marks using an explicitly budgeted clock or route and include its recoil and stress.
