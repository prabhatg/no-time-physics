# T553 · Two passive clocks stop at the same depleted-source emission

At last of four, two-step latch probability was 0.5982875 and the candidate predicted 0.60199774 and the rival 0.31101711. The candidate met 6/6 held-out channel bounds and the rival 0/6.

The stopping-time distribution is sufficient to transfer two independently set clock responses here. Their common waiting-time coordinate and the measured response frequencies are indispensable inputs.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| one emitter | Ramsey dark probability | 0.370575 | 0.3714653 | 0.3714653 | 0.012 |
| one emitter | two-step latch probability | 0.283225 | 0.28610059 | 0.28610059 | 0.012 |
| first photon | Ramsey dark probability | 0.0745125 | 0.0764955 | 0.0764955 | 0.012 |
| first photon | two-step latch probability | 0.049925 | 0.049863324 | 0.049863324 | 0.012 |
| third of four | Ramsey dark probability | 0.5134125 | 0.51558634 | 0.36080678 | 0.012 |
| third of four | two-step latch probability | 0.3354125 | 0.33497496 | 0.21756277 | 0.012 |
| last of four | Ramsey dark probability | 0.6351875 | 0.63714305 | 0.51315686 | 0.012 |
| last of four | two-step latch probability | 0.5982875 | 0.60199774 | 0.31101711 | 0.012 |
| third detuned bank | Ramsey dark probability | 0.55695 | 0.55349066 | 0.36463672 | 0.012 |
| third detuned bank | two-step latch probability | 0.3321 | 0.33230677 | 0.16576127 | 0.012 |

## Scope

The apparatus supplies independent exponential emitter lifetimes in a common time unit, equal-start preparation, the irreversible emission approximation, oscillator radians per time and chemical activation rates. The clocks do not act back on the source. These comparisons cannot establish an absolute time scale or a quantum origin of the lifetime law.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
