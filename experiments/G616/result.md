# G616 · A color-resolving calorimeter distinguishes equal clock gates

At whole specimen, mean deposited energy was 8 and the candidate predicted 8 and the rival 11.2. The candidate met 3/3 held-out channel bounds and the rival 0/3.

Interchanging line energies at fixed lifetimes leaves every timestamp law unchanged. A calibrated calorimeter probes the additional energy marks. The frequency of a Ramsey clock is not a calibration of those marks.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| first photon | mean deposited energy | 2.800125 | 2.8 | 2.8 | 0.04 |
| equal gaps | mean deposited energy | 3 | 3 | 3 | 0.04 |
| fast blue | mean deposited energy | 6.936425 | 6.937799 | 8.4 | 0.04 |
| fast red | mean deposited energy | 5.064375 | 5.062201 | 3.6 | 0.04 |
| whole specimen | mean deposited energy | 8 | 8 | 11.2 | 0.04 |

## Scope

The apparatus supplies independent exponential emitter lifetimes in a common time unit, equal-start preparation, the irreversible emission approximation, oscillator radians per time and chemical activation rates. The clocks do not act back on the source. These comparisons cannot establish an absolute time scale or a quantum origin of the lifetime law.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
