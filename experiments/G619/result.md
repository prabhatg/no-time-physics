# G619 · Equal-temperature bath marginals conceal two-contact energy correlations

At weak return to first, probe and second-cell joint excitation probability was 0.45190739 and the candidate predicted 0.45190739 and the rival 0.22595369. The candidate met 3/3 held-out channel bounds and the rival 0/3.

Equal local excitation populations do not identify the joint bath state. The transfer requires an independently measured correlation or a preparation constraint.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| product reference | probe and second-cell joint excitation probability | 0.089160599 | 0.089160599 | 0.089160599 | 1e-09 |
| no exchange | probe and second-cell joint excitation probability | 2.5023402e-34 | 0 | 0 | 1e-09 |
| paired bath | probe and second-cell joint excitation probability | 0.4050904 | 0.4050904 | 0.2025452 | 1e-09 |
| antipaired bath | probe and second-cell joint excitation probability | 0 | 0 | 0.2025452 | 1e-09 |
| weak return to first | probe and second-cell joint excitation probability | 0.45190739 | 0.45190739 | 0.22595369 | 1e-09 |

## Scope

All gates are externally sequenced. The apparatus supplies the exchange unitary, dimensionless scattering angles, energy degeneracy, preparation probabilities and projective-meter basis. This sequence does not generate its own propagation times, interaction scale or irreversible thermal law.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
