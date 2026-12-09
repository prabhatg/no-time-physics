# T559 · Equal contact counts and reset errors can conceal different work

At overshoot return, heat and cyclic work in kBT was 1.023504 and the candidate predicted 1.0225485 and the rival 0.42604796. The candidate met 3/3 held-out channel bounds and the rival 0/3.

Distinct four-contact ramps end at the same Gibbs bit error and count. The bath resolves their work difference because it records the intermediate gap at each exchange.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| zero gap | heat and cyclic work in kBT | 0 | 0 | 0 | 0.025 |
| uniform calibration | heat and cyclic work in kBT | 0.42611 | 0.42604796 | 0.42604796 | 0.025 |
| delay the lift | heat and cyclic work in kBT | 0.76524 | 0.76159416 | 0.42604796 | 0.025 |
| two lifts | heat and cyclic work in kBT | 0.53232 | 0.53053558 | 0.42604796 | 0.025 |
| overshoot return | heat and cyclic work in kBT | 1.023504 | 1.0225485 | 0.42604796 | 0.025 |

## Scope

A classical bit has tunable energy gap g in kBT units. Each contact supplies a fresh Gibbs ancilla with excitation 1/(1+exp(g)). Bath temperature, work control, gap calibration, swap probability and ordering are supplied. A real reset would also pay for the controller and for recycling any side-memory register. Seconds per contact are unmeasured.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
