# G630 extension · delayed light in two sky apertures

At identical redshift, rod angle and steady core fluence 0.74081822, the near screen returned 0.15211743 per issue by three observer microticks; the far screen returned zero by then and 0.10706435 in the outer aperture after nine microticks. The absorbing twin returned zero halo. The mixed screen returned 0.12959089 in the full halo and rejected both pure models.

| Preparation | Steady core | All halo | Halo by 3 μticks | Outer halo after 9 μticks | Inner halo | Absorbed | Pure scattering | Pure absorption |
|---|---:|---:|---:|---:|---:|---:|---|---|
| clear | 1.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | pass | pass |
| absorbing_twin | 0.74081822 | 0.00000000 | 0.00000000 | 0.00000000 | 0.00000000 | 0.25918178 | fail | pass |
| near_echo | 0.74081822 | 0.25918178 | 0.15211743 | 0.00000000 | 0.12959089 | 0.00000000 | pass | fail |
| far_echo | 0.74081822 | 0.25918178 | 0.00000000 | 0.10706435 | 0.12959089 | 0.00000000 | pass | fail |
| mix | 0.74081822 | 0.12959089 | 0.00000000 | 0.05353217 | 0.06479544 | 0.12959089 | fail | fail |

Each fluence is relative to the full issued pulse. Core is the direct image. For nonabsorbed scattering all halo weights sum to one minus the core. The 1,024 radial strata resolve the near-screen arrivals from 1.0877 to 4.3430 microticks and far from 3.2632 to 13.0289 microticks. The largest 512-to-1,024 change was 0.00025311 per issue, below the registered 0.0011 tolerance. In the matched angular distribution the two screen locations returned the same integrated inner-halo weight; their time-resolved spatial records distinguish them. An arbitrary emission history or angular redistribution would require independent calibration before this inference could be made on a sky image.

[Frozen protocol](extension/protocol.md) · [Predictions](extension/forecast.json) · [Individual ray strata](extension/rays.csv) · [Instrument tables and residuals](extension/readings.json) · [Sky-angle/time comparison](extension/figure.svg)
