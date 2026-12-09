# T557 · Collision order changes which bath cell carries the clock excitation

At alternating cells, first bath cell excitation probability was 0.15421621 and the candidate predicted 0.15421621 and the rival 0.96403636. The candidate met 6/6 held-out channel bounds and the rival 0/6.

The terminal distribution of energy can distinguish sequences with identical multisets of contacts. A grouped bond count loses dependence on which cell was visited before the return.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| one contact | probe excitation probability | 0.67182287 | 0.67182287 | 0.67182287 | 1e-09 |
| one contact | first bath cell excitation probability | 0.32817713 | 0.32817713 | 0.32817713 | 1e-09 |
| sorted pair | probe excitation probability | 0.41079488 | 0.41079488 | 0.41079488 | 1e-09 |
| sorted pair | first bath cell excitation probability | 0.27320194 | 0.27320194 | 0.27320194 | 1e-09 |
| first cell revisited | probe excitation probability | 0.12423966 | 0.12423966 | 0.0064075217 | 1e-09 |
| first cell revisited | first bath cell excitation probability | 0.52345466 | 0.52345466 | 0.98298966 | 1e-09 |
| second cell revisited | probe excitation probability | 0.53811424 | 0.53811424 | 0.16763146 | 1e-09 |
| second cell revisited | first bath cell excitation probability | 0.10713818 | 0.10713818 | 0.56442225 | 1e-09 |
| alternating cells | probe excitation probability | 0.17470332 | 0.17470332 | 0.0012933838 | 1e-09 |
| alternating cells | first bath cell excitation probability | 0.15421621 | 0.15421621 | 0.96403636 | 1e-09 |

## Scope

All gates are externally sequenced. The apparatus supplies the exchange unitary, dimensionless scattering angles, energy degeneracy, preparation probabilities and projective-meter basis. This sequence does not generate its own propagation times, interaction scale or irreversible thermal law.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
