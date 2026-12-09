# G615 · Two independent clock readers retain a shared-stop coincidence

At slow Ramsey, same-issue covariance was 0.069432292 and the candidate predicted 0.069249718 and the rival 0. The candidate met 3/3 held-out channel bounds and the rival 0/3.

Calibration of the two marginals leaves a joint test. Shared-gate fluctuations are an observable source of covariance even with separate readouts and no direct clock interaction.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| disabled phase | same-issue covariance | 0 | 0 | 0 | 0.012 |
| disabled click | same-issue covariance | 0 | 1.3988212e-13 | 0 | 0.012 |
| slow Ramsey | same-issue covariance | 0.069432292 | 0.069249718 | 0 | 0.012 |
| phase near wrap | same-issue covariance | -0.015246984 | -0.015856396 | 0 | 0.012 |
| fast bank | same-issue covariance | 0.026006459 | 0.025905864 | 0 | 0.012 |

## Scope

The apparatus supplies independent exponential emitter lifetimes in a common time unit, equal-start preparation, the irreversible emission approximation, oscillator radians per time and chemical activation rates. The clocks do not act back on the source. These comparisons cannot establish an absolute time scale or a quantum origin of the lifetime law.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
