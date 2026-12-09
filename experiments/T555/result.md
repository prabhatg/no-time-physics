# T555 · A reused bath cell is a coherent collision clock

At two square roots, probe excitation probability was 1.2325952e-32 and the candidate predicted 4.9303807e-32 and the rival 0.5. The candidate met 3/3 held-out channel bounds and the rival 0/3.

An unobserved cell can store an exchange amplitude through repeated uses. The angles count local scattering contacts. Distinguishing real durations would require a further physical clock.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| one balanced contact | probe excitation probability | 0.70879725 | 0.70879725 | 0.70879725 | 1e-09 |
| idle source | probe excitation probability | 1 | 1 | 1 | 1e-09 |
| two square roots | probe excitation probability | 1.2325952e-32 | 4.9303807e-32 | 0.5 | 1e-09 |
| three weak contacts | probe excitation probability | 0.35740547 | 0.35740547 | 0.76955579 | 1e-09 |
| one spectator visit | probe excitation probability | 0.10601182 | 0.10601182 | 0.52588968 | 1e-09 |

## Scope

All gates are externally sequenced. The apparatus supplies the exchange unitary, dimensionless scattering angles, energy degeneracy, preparation probabilities and projective-meter basis. This sequence does not generate its own propagation times, interaction scale or irreversible thermal law.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
