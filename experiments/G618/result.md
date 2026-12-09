# G618 · A local energy record limits whole-specimen reversal

At both baths marked, joint initial-string return probability was 0.35172783 and the candidate predicted 0.35172783 and the rival 1. The candidate met 3/3 held-out channel bounds and the rival 0/3.

Reversing the unitary contacts can leave entropy in an inaccessible detector. Whole-specimen return directly tests this loss of reversibility.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| unmarked inverse | joint initial-string return probability | 1 | 1 | 1 | 1e-09 |
| meter in sharp state | joint initial-string return probability | 1 | 1 | 1 | 1e-09 |
| half exchange mark | joint initial-string return probability | 0.5 | 0.5 | 1 | 1e-09 |
| inverse on two bonds | joint initial-string return probability | 0.50932713 | 0.50932713 | 1 | 1e-09 |
| both baths marked | joint initial-string return probability | 0.35172783 | 0.35172783 | 1 | 1e-09 |

## Scope

All gates are externally sequenced. The apparatus supplies the exchange unitary, dimensionless scattering angles, energy degeneracy, preparation probabilities and projective-meter basis. This sequence does not generate its own propagation times, interaction scale or irreversible thermal law.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
