# T93 · The full flight read by a co-located clock pair

The arrival-resolved weak-clock calibration predicted all three **aggregated full-flight** phasors at the held preparation within 0.01. Removing the known relative free-flight phase from each returned bin exposed larger contact errors for B and the exchange. The two tests answer different questions.

| Clock reading | Held full-flight error | Held excess-contact error | Strong-contrast full-flight error |
|---|---:|---:|---:|
| Material A | 0.005821 | 0.003892 | 0.020976 |
| Material B | 0.007070 | 0.029929 | 0.068457 |
| Single-excitation exchange | 0.008310 | 0.014869 | 0.044405 |

Each traveler and its own home oscillator start with one excitation coherently shared between them. Their home capture permits a joint local parity measurement of the flight phase without subtracting a freely evolved distant oscillator in software. The microscopic benchmark uses timed propagation and a prescribed ratio of moving to stationary frequencies. To predict the full ensemble reading it also uses the clock-dark bin histogram and each bin's weak-probe contact response. A free flight of different duration contributes a different complex phase even when the clock has no local rate contrast. The home yield was 0.153659 for the physical two-clock ensemble. It includes prompt home arrivals, as the transparent control in T92 demonstrates.

At η=0.03, both the full and contact-only versions passed all three bounds. At η=0.9, both failed. A post-primary audit retained absolute errors before averaging across the held detector bins. Weighted values were 0.004126 for A, 0.030482 for B and 0.015281 for the exchange. The aggregate pass therefore coexists with resolved failures. Enlarging the carrier lattice by 24 sites on each side changed the six aggregate errors and two accepted yields by less than 1.3×10⁻¹¹. [Audit design](audit/protocol.md) · [Bin and boundary audit](audit/results.csv)

Rows in arrival_bins.csv contain the actual per-bin reduced fringe for each clock, its complex components, the physical and calibration home weights and the weak contact exposure. The exchange conditions additionally on one traveling excitation. The analysis treats an unresolved bin with zero physical weight as zero contribution. These simulated results concern readouts at a finite detector on a calibrated lattice; they establish no clock-free equation of propagation.

## Preparation and scope

The generator supplies a finite lattice, hopping constants, open boundaries, a local two-channel interaction, a fixed home and bypass apparatus, a clock-rate ratio of 0.8 on the carrier and half-unit interrogation bins. A carrier pulse launches from the same five-site pad that reads its reverse mode. The free home and traveler clocks keep running, including during contact. The finite support moves in a seven-site well. A home capture is the first accepted detection at that pad during the forty-unit observation window. A converted home capture also certifies an earlier internal exchange. All results are numerical.

[Frozen protocol](protocol.md) · [Simulated measurements](observations.csv) · [Time bins](arrival_bins.csv) · [Figure](figure.svg) · [Replay](README.md)
