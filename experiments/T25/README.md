# Replay T25

Run `bash replay.sh` in this directory. A temporary output directory holds the independently regenerated rest calibration, analytic forecasts and finite-field scattering results. The replay verifies frozen input hashes and checks every saved numerical table against the regenerated output. It also regenerates the figure and runs the exact downstream witness. The full report lists the scope and limitations. [Protocol](T25_protocol.md) · [Results](T25_result.md) · [Optional Lean and Z3 checks](formal/README.md)

| File | Contents |
|---|---|
| specimens.csv, calibration.csv, forecast.csv | Device settings, independent resting pulses, analytic zero-field amplitudes and slopes |
| fields.csv, density.csv | Signed responses and all complex raw spin-state entries at each field and exit |
| extrapolation.csv, slopes.csv | Central differences, Richardson extrapolations, signed physical slope and normalized weak time |
| checks.csv | Control values, fixed inequalities, outcomes |
| forecast.py, transfer.py, run.py | Retarded reference, independent finite-field matching and scorer |

Manual commands are `python forecast.py --out /tmp/t25_forecast` and `python run.py --lock /tmp/t25_forecast --out /tmp/t25_measurements`. The specimen endpoint phases correspond to incident amplitude 1 at lattice site 0 and transmitted amplitude at site 2. All comparisons use a common phase convention before differentiating the local onsite energy.

With Lean 4.19.0 on PATH and Z3 4.13.3 installed, `bash replay.sh --formal` also checks the signed-response identities and the conditional-slope bounds.
