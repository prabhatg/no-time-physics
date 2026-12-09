# T486 · Coherent erasure of a finite lap register

Candidate 7/7 and rival 2/7 on readable held-out preparations. The largest held-out candidate error was 5.5511e-16. At reverse, the rival predicted 0.1801512691, and the registered instrument read 0.603020463, a signed residual of -0.4228691939 in joint success probability at an output register port. Relabeling and reserializing admissible contacts changed terminal readings by at most 0.

| Case | Status | Observed | Candidate − observed | Rival − observed |
|---|---|---:|---:|---:|
| first-exit | returned | 0.2 | 8.3266727e-17 | 8.3266727e-17 |
| transparent | returned | 0 | 0 | 0 |
| medium | returned | 0.59016424 | 5.5511151e-16 | -0.41001297 |
| long-memory | returned | 0.25085727 | 3.3306691e-16 | -0.16688373 |
| threshold | returned | 0.53918369 | 4.4408921e-16 | -0.38064513 |
| reverse | returned | 0.60302046 | 3.3306691e-16 | -0.42286919 |
| dephased | returned | 0.18015127 | 5.5511151e-17 | 5.5511151e-17 |
| high-load | returned | 0.59016424 | 5.5511151e-16 | -0.41001297 |
| late-link | missed_return | — | — | — |
| full-recorder | exhausted_record | — | — | — |

All ten issued preparations are retained. Eight supplied a readable cohort measurement including one calibration; one missed and one exhausted the receiver. The mark and phase reading are defined by the instrument and supplied standards in the [protocol](protocol.md). The recorded cancellation, rival agreements and successes are specific to these preparations.

A phase-preserving register mixer allows amplitudes from different return bins to interfere; an unread dephasing operation eliminates cross terms. Co-trigger independent clocks on the same random return and compare their joint readings with products of their marginals.

![Recorded readings and forecasts](figure.svg)
