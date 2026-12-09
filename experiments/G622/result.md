# G622 · A finite receiving cell leaves a measurable erasure excess

At complete exchange, inverse-temperature-weighted bath heat was 0.75712346 and the candidate predicted 0.75712346 and the rival 0.32622219. The candidate met 3/3 held-out channel bounds and the rival 0/3.

The finite bath and its correlations carry a quantitative budget beyond the erased system entropy. Saturation at zero transfer is an insufficient calibration for erasure at finite heat.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| no exchange | inverse-temperature-weighted bath heat | 0 | 0 | 0 | 1e-09 |
| equal thermal states | inverse-temperature-weighted bath heat | -3.5129299e-17 | 0 | 0 | 1e-09 |
| half contact | inverse-temperature-weighted bath heat | 0.37856173 | 0.37856173 | 0.074046516 | 1e-09 |
| complete exchange | inverse-temperature-weighted bath heat | 0.75712346 | 0.75712346 | 0.32622219 | 1e-09 |
| warm bath | inverse-temperature-weighted bath heat | 0.076744915 | 0.076744915 | 0.035052792 | 1e-09 |

## Scope

Two equal-gap qubits, product initial state, Gibbs bath, unitary exchange angle and dimensionless thermal-energy scale are supplied. A cycle reusing this correlated two-cell state would require a separate calculation.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
