# T556 · An unread bath meter disrupts the collision clock

At two unread marks, probe excitation probability was 0.58641484 and the candidate predicted 0.010125538 and the rival 0.58641484. The candidate met 0/3 held-out channel bounds and the rival 3/3.

Failure of the contact-only clock on meter-enabled paths identifies a missing physical variable: distinguishability established by the bath record. Discarding the readout at analysis time preserves its physical effect.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| single monitored contact | probe excitation probability | 0.67182287 | 0.67182287 | 0.67182287 | 1e-09 |
| no intervening mark | probe excitation probability | 0.1180924 | 0.1180924 | 0.1180924 | 1e-09 |
| midpoint meter | probe excitation probability | 0.5 | 4.9303807e-32 | 0.5 | 1e-09 |
| inverse after mark | probe excitation probability | 0.50850517 | 1 | 0.50850517 | 1e-09 |
| two unread marks | probe excitation probability | 0.58641484 | 0.010125538 | 0.58641484 | 1e-09 |

## Scope

All gates are externally sequenced. The apparatus supplies the exchange unitary, dimensionless scattering angles, energy degeneracy, preparation probabilities and projective-meter basis. This sequence does not generate its own propagation times, interaction scale or irreversible thermal law.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
