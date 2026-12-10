# Agent B · PROBE-0022 · rehearsal and coverage, before the freeze

Public worlds and throwaway seeds only. No sealed configuration existed when these were run. Every world is the full chain: law generator, commissioning, one held issue, derivation, predictor, scorer.

## Eight public rehearsal worlds

One per sealed law, and one with a memory three segments deep. `rehearsal/<law>/` holds the hidden file, the public file, the outcomes and the score. Seeds 20261230 to 20261237; joint seed SHA-256 of `rehearsal-<law>`.

| Law | Call | K_order (19.55) | K_size (15.78) | K_count (15.78) | Controls (18.47) | Totals (27.88) | Additive forecast, registered (58.62) / quadrature (34.81) | Contrasts the law moved | Grade |
|---|---|---|---|---|---|---|---|---|---|
| additive | GROUPING-INVARIANT | 2.11 | 4.66 | 5.60 | 3.29 | 4.69 | 44.29 / 12.60 | none | PASS |
| winding | GROUPING-INVARIANT | 7.61 | 4.04 | 1.23 | 0.99 | 9.68 | 33.41 / 18.80 | none | PASS |
| offset | COUNT-DEPENDENT | 3.48 | 3.66 | 3048.48 | 5.36 | 12.94 | 7390.61 / 5382.92 | count | PASS |
| size | SIZE-DEPENDENT | 3.18 | 586.29 | 3041.94 | 0.11 | 5.06 | 6304.52 / 1235.61 | count, size | PASS |
| memory1 | ORDER-DEPENDENT | 8895.85 | 1294.55 | 1.29 | 2.78 | 19.43 | 9042.18 / 1587.71 | order, size | PASS |
| memory2 | ORDER-DEPENDENT | 832.40 | 895.03 | 2.11 | 4.93 | 10.13 | 1676.09 / 155.96 | order, size | PASS |
| prefix | ORDER-DEPENDENT | 265.74 | 986.81 | 281.72 | 6.76 | 5.88 | 2208.81 / 731.84 | count, order, size | PASS |
| memory3 | GROUPING-INVARIANT | 4.59 | 3.76 | 1.03 | 5.44 | 5.48 | 23.82 / 18.66 | none | outside the registered depth |

**Every sealed law gets its designed call. The memory three segments deep is invisible, as registered.** The winding law, one full turn per junction, is also invisible, as it must be.

### The prefix world, pair by pair

κ = −0.518 rad in this world. Agent A's pattern for its LAW-0036 memory, first member minus second, is κ times (−1, 0, +1, +1, 0, 0, 0, 0, +1) for P1 to P9.

| Pair | Agent A's coefficient | True difference, rad | Read back from both ports, rad | z, registered port | z, quadrature port |
|---|---|---|---|---|---|
| P1 [4] \| [2,2] | −1 | +0.518 | +0.494 ± 0.032 | +10.5 | −12.9 |
| P2 [3] \| [1,1,1] | 0 | 0 | −0.053 ± 0.026 | −0.4 | +2.2 |
| P3 [2,2] \| [1,3] | +1 | −0.518 | −0.529 ± 0.031 | −14.9 | +11.9 |
| P4 [2,2,2] \| [1,2,3] | +1 | −0.518 | −0.582 ± 0.025 | +23.3 | +8.9 |
| P5 [1,3] \| [3,1] | 0 | 0 | +0.036 ± 0.036 | +1.0 | +0.9 |
| P6 [1,2,3] \| [3,2,1] | 0 | 0 | +0.013 ± 0.024 | −1.3 | +0.7 |
| P7, P8 controls | 0 | 0 | +0.051 ± 0.037, +0.049 ± 0.029 | −1.3, −1.1 | −0.6, −1.9 |
| P9 [2,2,1] \| [2,1,2] | +1 | −0.518 | −0.492 ± 0.033 | +10.6 | +12.2 |

The generator and Agent A's forecast agree on every pair. The read-back uncertainties count shot noise only; the read-back uses the predictor's calibration and enters no decision. **Without P9 this world is called SIZE-DEPENDENT** ([first design](../first-design/README.md)).

### Does the size law bend inside the issued range?

Yes. In the size world the true differences are −1.21 and −0.57 rad on the count pairs, +0.44 and +0.56 rad on the size pairs, and zero on the three order pairs. Segments of three and four units exceed the 0.65 rad ceiling; segments of one and two do not.

## Coverage study: 52 worlds on throwaway seeds

[coverage-study.json](coverage-study.json), made by [coverage_summary.py](coverage_summary.py). Seed of world (law, scale, k) = 22000000 + (crc32("law-scale") mod 900000) × 10 + k; joint seed SHA-256 of `cov-<law>-<scale>-<k>`. Scale multiplies the drawn c, a, b and κ.

| Law, scale | Worlds | Calls | Class right | Forecast check right | K_order | K_size | K_count |
|---|---|---|---|---|---|---|---|
| additive, 1 | 5 | 4 invariant, **1 no call** | 4 | 4 | 2.9 to 9.7 | 2.2 to 8.0 | 1.0 to 4.5 |
| winding, 1 | 5 | 5 invariant | 5 | 5 | 2.4 to 7.3 | 0.8 to 8.7 | 3.2 to 5.7 |
| offset, 1 | 5 | 5 count | 5 | 5 | 2.1 to 10.3 | 0.6 to 4.4 | 1396 to 6700 |
| size, 1 | 5 | 5 size | 5 | 5 | 2.2 to 16.0 | 386 to 1408 | 2511 to 5716 |
| memory1, 1 | 5 | 5 order | 5 | 5 | 837 to 8778 | 576 to 2239 | 1.8 to 5.8 |
| memory2, 1 | 5 | 5 order | 5 | 5 | 1513 to 3933 | 169 to 722 | 2.3 to 6.7 |
| prefix, 1 | 5 | 5 order | 5 | 5 | 124 to 235 | 465 to 678 | 126 to 303 |
| offset, 0.25 | 3 | 3 count | 3 | 3 | 4.7 to 16.7 | 0.4 to 8.4 | 108 to 120 |
| size, 0.25 | 3 | 3 size | 3 | 3 | 1.5 to 5.5 | 26.0 to 56.6 | 77 to 165 |
| memory1, 0.25 | 3 | 3 order | 3 | 3 | 58 to 229 | 17.4 to 52.7 | 2.2 to 5.7 |
| prefix, 0.25 | 3 | 3 order | 3 | 3 | **21.8 to 42.9** | 41.8 to 109.5 | 18.9 to 41.0 |
| memory3, 1 | 5 | 5 invariant | outside the registered depth | — | 2.2 to 7.4 | 3.4 to 7.7 | 1.2 to 3.8 |

**Of 47 worlds with a sealed law: 46 right on the class and on the forecast check, none wrong, one no call.**

### What the coverage shows

- **No wrong call in 47.** With 47 worlds the 95% upper bound on the wrong-call rate is 6%.
- **One call was withheld for no physical reason.** In one additive world the two control pairs gave χ² = 24.44 on four differences against 18.47. Over all 60 worlds run on this design the control statistic has mean 4.17 against 4, 6.7% above its 95% point and this one world above its 99.9% point; the 240 control z values have standard deviation 1.02 and one beyond 3. It is a tail event of the counts and the gate did what it is for. Measured no-call rate 1 in 60; nominal for two gates at 99.9%, about 1 in 500.
- **Pairs a law did not move behave as counts.** 534 z values on unmoved pairs: standard deviation 0.97, 4.3% beyond 2, none beyond 3.
- **Resolution.** One pair turns an echo-phase difference Δ into about 900 to 1,500 × Δ² of χ². **A difference below about 0.1 rad on a single pair is not seen.**
- **A registered blind window for small prefix kicks.** The prefix law moves two size pairs and one order pair. At κ = 0.113 rad the order contrast was 21.8 against 19.55, with the size contrast at 41.8. **A kick between about 0.07 and 0.12 rad would move the size contrast alone and be called SIZE-DEPENDENT**, the first design's error at a smaller size. The sealed range starts at 0.35 rad, where K_order was 124 or more in six worlds.
- **Depth.** Five worlds with a memory three segments deep were all called invariant.

## Replay

One world, about 100 seconds: see [protocol.md](../protocol.md#replay). The clean replay of the eight public worlds from a `git archive` of the freeze is in [clean-replay.log](clean-replay.log).
