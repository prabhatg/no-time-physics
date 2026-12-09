# T554 · Equal initial hazards conceal a spectrally dark tail

At mixed fourth, two-step latch probability was 0.9369875 and the candidate predicted 0.93943009 and the rival 0.60199774. The candidate met 6/6 held-out channel bounds and the rival 0/6.

A single rate from the first release does not identify the spectrum of a finite source. Color-resolved single-emitter rates remove this ambiguity in the specified family.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| uniform late | Ramsey dark probability | 0.6374 | 0.63714305 | 0.63714305 | 0.012 |
| uniform late | two-step latch probability | 0.6034 | 0.60199774 | 0.60199774 | 0.012 |
| mixed first | Ramsey dark probability | 0.0771875 | 0.0764955 | 0.0764955 | 0.012 |
| mixed first | two-step latch probability | 0.0513 | 0.049863324 | 0.049863324 | 0.012 |
| mixed third | Ramsey dark probability | 0.5451875 | 0.5447284 | 0.51558634 | 0.012 |
| mixed third | two-step latch probability | 0.669 | 0.67059083 | 0.33497496 | 0.012 |
| mixed fourth | Ramsey dark probability | 0.510675 | 0.51050527 | 0.63714305 | 0.012 |
| mixed fourth | two-step latch probability | 0.9369875 | 0.93943009 | 0.60199774 | 0.012 |
| one slow cell | Ramsey dark probability | 0.5333 | 0.53091891 | 0.63714305 | 0.012 |
| one slow cell | two-step latch probability | 0.8832125 | 0.88475305 | 0.60199774 | 0.012 |

## Scope

The apparatus supplies independent exponential emitter lifetimes in a common time unit, equal-start preparation, the irreversible emission approximation, oscillator radians per time and chemical activation rates. The clocks do not act back on the source. These comparisons cannot establish an absolute time scale or a quantum origin of the lifetime law.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
