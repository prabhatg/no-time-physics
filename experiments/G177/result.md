# G177 · A reversible material probe measures a shorter span on the braced fixture

A rod probe on the short calibration specimen first contacted its far tag after three placements. Its series prediction gave six placements for the two-unit copper fixture and nine for three-unit ochre. The actual far-tag clicks occurred at six and seven. On ochre a brace allows one reversible placement to replace three ordinary contacts. The guided clock carrier does not use this brace.

| Fixture | Short-only forecast | First far-tag contact | Exact-count score |
|---|---:|---:|---|
| Copper | 6 | 6 | Pass |
| Ochre | 9 | 7 | Fail |

The probe queries newly contacted neighbors until the material goal tag responds. No flight duration, local clock phase, pointer firing, fitted wave speed or geometry from the held fixture is fed to the forecast. Ochre's shorter span is therefore an independent spatial reading on the same apparatus used for T112. Its failure illustrates that the serial launch instruction and one module’s contact calibration leave cross-module mechanical access unspecified.

Each reversible rod placement counts one prescribed bond; the simulator supplies connectivity and an assumption that material bonds are interchangeable as placement units. A uniform rescaling preserves all these counts. Absolute distance in metres and a metric inferred from the material clocks remain open. The traversal enumerates every reachable contact exactly, and the unbraced serial chain supplies a direct analytical control.

[Protocol](protocol.md) · [Local contact layers](measurements.csv.gz) · [Frozen count forecast](forecast.csv.gz) · [Scores](scores.csv) · [Figure](figure.svg) · [Replay](README.md)
