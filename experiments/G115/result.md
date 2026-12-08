# G115 · Separating source yield, spectral shift and detector latency

On the same three-link route, two standard photons arrived with angular frequencies **0.4096 and 0.6144 rad per receiver tick**. Their unfiltered pulse centers arrived at the same clock time. The finite-memory contact added **8.826025 ticks for A** and **4.945022 for B**, changing the mean times of the recorded clicks. Their separately measured prompt-mirror echo gaps both stretched by **3.814697**. A constant recording latency calibrated on A missed B by 3.881003 ticks.

| Source/route | Clicks per launch | Conditional recorded mean (ticks) | Independent radar gap ratio |
|---|---:|---:|---:|
| A, three links, plus herald setting | 0.22509380 | 321.326025 | 3.814697 |
| B, three links, plus | 0.22509380 | 317.445022 | 3.814697 |
| A, three links, minus | 0.00530620 | 321.326025 | 3.814697 |
| A, three links, source marked | 0.11520000 | 321.326025 | 3.814697 |

The prepended T42 apparatus decides only whether to trigger a separately powered single-photon source. Switching that herald from plus to minus reduced yield by a factor of about 42 while preserving the normalized frequency and arrival distribution. T50 provided two calibrated material frequencies and the receiver's resonance setting. The single-bin contact uses G101's measured 0.8 straight and 0.6 turning amplitudes. Its all-pass transfer leaves the spectrum intact, while differential spectral phase shifts the count centroid. Averaging the phase derivative over the finite bandwidth predicted the observed delay. A separate evaluator traced null characteristics, propagated the contact memory by a unitary update and read the bin intensities and complementary temporal analyzers. The bin table retains every row with incident, stored or exiting mass above 10⁻¹²; the scorer uses the full 1440-bin record.

A static path with both emitter rates adjusted could reproduce the two frequency measurements. With a fixed-delay prompt mirror, it gives a radar gap ratio of one. Programmable source times and mirror waits could duplicate a larger set of receipts, as the G114 mirror example illustrates. This is a finite test of record sufficiency under specified rivals. The relay spacetime is flat and prescribed, probe and mirror recoil are neglected, and the independent source, clocks and transducer draw on external resources. A first-principles law connecting matter to an expanding gravitational background is still needed.

[All means and interferometer measurements](observations.csv) · [Detector time bins](counter_bins.csv) · [Active radar receipts](radar.csv) · [T42 herald data](T42_channel.csv) · [Phase-delay benchmark](https://doi.org/10.1103/PhysRev.98.145)
