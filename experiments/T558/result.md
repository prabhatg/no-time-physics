# T558 · Finite thermal contacts clock the residual reset error

At one short contact, terminal bit error probability was 0.4128 and the candidate predicted 0.41194511 and the rival 0.099750489. The candidate met 3/3 held-out channel bounds and the rival 0/3.

Counting contacts predicts a relaxation history once the single-contact strength and gap-dependent Gibbs weights are supplied. A physical record of final error separates counting a collision from successful thermalization.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| equilibrium idle | terminal bit error probability | 0.50105 | 0.5 | 0.5 | 0.012 |
| full-swap ramp | terminal bit error probability | 0.121 | 0.11920292 | 0.11920292 | 0.012 |
| one short contact | terminal bit error probability | 0.4128 | 0.41194511 | 0.099750489 | 0.012 |
| four short contacts | terminal bit error probability | 0.24838 | 0.24790307 | 0.099750489 | 0.012 |
| interrupted cool ramp | terminal bit error probability | 0.25152 | 0.2529376 | 0.099750489 | 0.012 |

## Scope

A classical bit has tunable energy gap g in kBT units. Each contact supplies a fresh Gibbs ancilla with excitation 1/(1+exp(g)). Bath temperature, work control, gap calibration, swap probability and ordering are supplied. A real reset would also pay for the controller and for recycling any side-memory register. Seconds per contact are unmeasured.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
