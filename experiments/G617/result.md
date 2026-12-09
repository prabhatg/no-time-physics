# G617 · Deadline losses distinguish a shared preparation failure from independent dark emitters

At early first return, returned probability per issue was 0.6505625 and the candidate predicted 0.64891999 and the rival 0.94636841. The candidate met 3/3 held-out channel bounds and the rival 0/3.

Returned-event selection hides a correlated source failure. Counting all starts and calibrating the common pump state make capture efficiency testable.

The raw instrument records are in [records.json](records.json). All scored channels, including controls and misses, are tabulated in [scores.csv](scores.csv).

| Case | Channel | Measured | Candidate | Rival | Bound |
|---|---|---:|---:|---:|---:|
| single cell | returned probability per issue | 0.4786125 | 0.47886209 | 0.47886209 | 0.012 |
| reliable pump | returned probability per issue | 0.8182625 | 0.81628008 | 0.81628008 | 0.012 |
| fourfold at deadline | returned probability per issue | 0.2647875 | 0.26372432 | 0.072425291 | 0.012 |
| early first return | returned probability per issue | 0.6505625 | 0.64891999 | 0.94636841 | 0.012 |
| detuned triple | returned probability per issue | 0.4837875 | 0.47990077 | 0.28473935 | 0.012 |

## Scope

The apparatus supplies independent exponential emitter lifetimes in a common time unit, equal-start preparation, the irreversible emission approximation, oscillator radians per time and chemical activation rates. The clocks do not act back on the source. These comparisons cannot establish an absolute time scale or a quantum origin of the lifetime law.

## Replay

Run `bash replay.sh` with Python and NumPy. The executable uses the frozen input and forecast files.
