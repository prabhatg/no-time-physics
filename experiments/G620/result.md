# G620 · A retained correlated tag reduces the cost of resetting a record

At accurate tag, heat and cyclic work in kBT was 0.15304186 and the candidate predicted 0.15632222 and the rival 1.035212. The candidate met 3/3 held-out channel bounds and the rival 0/3.

Accessible initial side information changes the measured reset work. The tag’s creation and subsequent erasure are outside this measured stage and must enter any closed-cycle budget.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| uninformative tag | heat and cyclic work in kBT | 0.52828 | 0.53053558 | 0.53053558 | 0.025 |
| unused initial bias | heat and cyclic work in kBT | 0.379096 | 0.37924983 | 0.37924983 | 0.025 |
| accurate tag | heat and cyclic work in kBT | 0.15304186 | 0.15632222 | 1.035212 | 0.025 |
| noisier tag | heat and cyclic work in kBT | 0.35543058 | 0.35877933 | 0.6334324 | 0.025 |
| biased weak contact | heat and cyclic work in kBT | 0.18393784 | 0.18249522 | 0.83303344 | 0.025 |

## Scope

A classical bit has tunable energy gap g in kBT units. Each contact supplies a fresh Gibbs ancilla with excitation 1/(1+exp(g)). Bath temperature, work control, gap calibration, swap probability and ordering are supplied. A real reset would also pay for the controller and for recycling any side-memory register. Seconds per contact are unmeasured.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
