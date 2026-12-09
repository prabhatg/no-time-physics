# G621 · Rare work returns test the exponential work identity

At return excursion, mean exp(−work/kBT) was 0.99208005 and the candidate predicted 1 and the rival 0.39633127. The candidate met 3/3 held-out channel bounds and the rival 0/3.

The fluctuation observable retains the effect of rare negative-work trajectories. The fitted mean heat alone loses that information. This exercise tests a known equality on the specified model; the calorimeter does not derive bath temperature.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| zero drive | mean exp(−work/kBT) | 1 | 1 | 1 | 0.05 |
| decoupled bit | mean exp(−work/kBT) | 1 | 1 | 1 | 0.05 |
| sudden full lift | mean exp(−work/kBT) | 1.00451 | 1 | 0.44003691 | 0.05 |
| two thermal contacts | mean exp(−work/kBT) | 0.994677 | 1 | 0.65402855 | 0.05 |
| return excursion | mean exp(−work/kBT) | 0.99208005 | 1 | 0.39633127 | 0.05 |

## Scope

A classical bit has tunable energy gap g in kBT units. Each contact supplies a fresh Gibbs ancilla with excitation 1/(1+exp(g)). Bath temperature, work control, gap calibration, swap probability and ordering are supplied. A real reset would also pay for the controller and for recycling any side-memory register. Seconds per contact are unmeasured.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
