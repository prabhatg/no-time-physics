# T92 · First return to a finite home detector

The home detector registered 15.3659% of held launches, the bypass detector registered 69.1658%, and 15.4683% had no click by the cutoff. The resulting home miss fraction was 84.6341%. Conversion-tagged returns accounted for 7.9581% of launches. With a transparent contact, 1.3454% still registered at home and none had a conversion. Thus counting every home click as a completed collision would include launch and detection background.

| Capture probability per pad interrogation | Home first click per launch | Bypass first click per launch | Undetected by cutoff | Mean home time |
|---:|---:|---:|---:|---:|
| 0.25 | 0.105818 | 0.508237 | 0.385945 | 20.4416 |
| 0.70 | 0.153659 | 0.691658 | 0.154683 | 20.5590 |
| 1.00 | 0.092785 | 0.410877 | 0.496338 | 20.5301 |

A projective pad captured fewer returns than the intermediate-strength pad. Repeated blank outcomes change the state that reaches later bins. Simply rescaling the held detector efficiency mispredicted home yields by +0.05094 at p=0.25 and −0.12673 at p=1 (observed minus prediction). The associated shifts in mean home time were −0.11742 and −0.02890 generator units; the former crossed the registered 0.05 threshold. Across these histories the probability budget closed within 1.69×10⁻¹⁴. The recorded survivor includes late waves and modes poorly matched to both pads. [First-detection benchmark in monitored quantum walks](https://doi.org/10.1103/PhysRevE.95.032141)

## Preparation and scope

The generator supplies a finite lattice, hopping constants, open boundaries, a local two-channel interaction, a fixed home and bypass apparatus, a clock-rate ratio of 0.8 on the carrier and half-unit interrogation bins. A carrier pulse launches from the same five-site pad that reads its reverse mode. The free home and traveler clocks keep running, including during contact. The finite support moves in a seven-site well. A home capture is the first accepted detection at that pad during the forty-unit observation window. A converted home capture also certifies an earlier internal exchange. All results are numerical.

[Frozen protocol](protocol.md) · [Simulated measurements](observations.csv) · [Time bins](arrival_bins.csv) · [Figure](figure.svg) · [Replay](README.md)
