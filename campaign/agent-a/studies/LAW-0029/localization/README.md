# Locating the source of an order-dependent clock phase

This synthetic qualification exercise belongs to the existing LAW-0029 family. The frozen primary third-confinement observable is the C−A cancellation-frequency shift. At nominal axial q = 0.80 and 0.34 the full and truncated harmonic forecasts are −171.335 and −170.314 kHz. The phase-memory extension below does not score that contrast. [Frozen primary protocol](https://github.com/prabhatg/no-time-physics/blob/c12d587461ac4d61baeaf5b4df111f8feca2b2af/campaign/agent-a/studies/LAW-0029/protocol.md) · [Exact reader counterexample](https://github.com/prabhatg/no-time-physics/tree/c12d587461ac4d61baeaf5b4df111f8feca2b2af/campaign/agent-a/studies/LAW-0029/order-memory/instrument-rival)

A slow response in the driven ion, the local trap waveform or the phase reader can produce the same terminal signal. A phase step injected after the ion and before the suspected reader measures the reader response at each lag. A separate monitor at the ion measures the local waveform mean u and an attenuated half-window difference βv. The clock's per-marker imbalance is u + av, up to a bounded residual. Calibration must establish the gain β, sensitivity asymmetry a, omitted waveform components and response to phase steps along the same reader path. An electrode command alone cannot supply those bounds.

The supplied example uses dimensionless phase units, a = 0.5, material retention 0.8 per marker and gain 0.16. Two opposite imbalances last 7 or 32 markers each. Readouts occur immediately and after eight recovery markers. Each model predicts the final phase in all four windows after applying the calibrated reader response. The code propagates bounded errors without assuming independent signs. A configuration qualifies only if both prediction bands remain disjoint after allowing for the observation error in every window.

| Synthetic case | Result |
|---|---|
| Material memory, with either a fast or slow reader | Only the material model fits all four windows |
| Instantaneous material with reader lag or upstream drive lag | Only the ordinary model fits all four |
| Low monitor gain or uncertain reader step response | Prediction bands fail the separation test |
| Monitor blind to the half-window difference | An explicit upstream waveform reproduces every increment of the material model |

The zero-gain case remains ambiguous even with perfect phase readout. At finite gain the inference assumes that the independently calibrated monitor spans the phase-sensitive part of the local waveform. Unknown modes, nonlinear response, changes between calibration and interrogation, or motion that the monitor cannot sense require separate bounds. Nothing here establishes a material memory in strontium. The [published VTT data release](https://zenodo.org/records/15793152) does not supply the new third-setting scan, covariance or injection-path calibration.

Run with Python 3.10 or later. The output contains every case, interval and the 256 seeded perturbation checks.

```sh
python3 localize.py | cmp - replay.json
```
