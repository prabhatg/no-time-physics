# T459 extension · Internal phase at a first material exchange

Readings are exact-population synthetic expectations evaluated by numerical integration. The X and Y columns are phase components multiplied by the probability of receiving the first exchange on a writable record. The same convention applies to marked span.

| Preparation | Returned | No exchange | Missed | Exhausted | X per issue | Y per issue | Span per issue |
|---|---:|---:|---:|---:|---:|---:|---:|
| reference | 0.90294786 | 0.021026741 | 0.076025402 | 0 | 0.58126061 | 0.43853083 | 2.4575441 |
| half-barrier | 0.79530965 | 0.070765148 | 0.1339252 | 0 | 0.29355446 | 0.39955095 | 2.1645863 |
| fast-barrier | 0.95522627 | 0.0045601902 | 0.040213541 | 0 | 0.82423312 | 0.32989277 | 2.5998297 |
| all-double-fixed-gap | 0.90294786 | 0.021026741 | 0.076025402 | 0 | 0.79548467 | 0.29623812 | 2.4575441 |
| all-double-co-gap | 0.90294786 | 0.021026741 | 0.076025402 | 0 | 0.58126061 | 0.43853083 | 2.4575441 |
| reverse-launch | 0.83631427 | 0.080347657 | 0.083338077 | 0 | 0.6308636 | 0.36687807 | 2.1738944 |
| full-ledger | 0 | 0.021026741 | 0.076025402 | 0.90294786 | 0 | 0 | 0 |
| empty | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| blocked-material | 0 | 0.56983124 | 0.43016876 | 0 | 0 | 0 | 0 |
| weak-exposure | 0.84687993 | 0.039698646 | 0.11342142 | 0 | 0.44242797 | 0.43334959 | 2.1198056 |

All 70 registered forecasts agreed with the independent time-domain evaluator within 1.14e-13. The largest tolerance-refinement change was 9.91e-12. The phase-lock rival missed 10 quadratures by more than 0.005.

The shared-debit mark does not depend on spectator phase. A barrier change alters which preparations return. In this first-event model both directional rates scale together before any reaction, so the conditional tip span is invariant under the barrier-only change. The cold-recoil preparation tests a different initial occupation and loaded span. The fixed-gap intervention measures the relative phase-to-reaction scale, whereas co-rescaling the gap leaves the unresolved overall time unit free.

[Prospective protocol](protocol.md) · [Complete signed errors](scores.csv) · [Raw flux and refinement](readings.csv)
