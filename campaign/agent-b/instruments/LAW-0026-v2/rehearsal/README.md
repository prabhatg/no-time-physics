# LAW-0026 v2 instrument · rehearsal

Everything here is public and reproducible. Nothing here is the sealed configuration or a held record.

## One complete run, configuration `public-1`

`config.json` shows every truth: weights 0.3218, 0.4686, 0.2096, twin fraction 0.2, and the eighteen z values. `commissioning.json`, `codes.json` and `held.json` are what the instrument issued; the seeds in `seeds.json` are hashes of fixed strings. `check.json` compares 22 readings with an independent calculation by adaptive quadrature ([rehearsal_check.py](../rehearsal_check.py)).

- χ² of the 22 standardised differences: 26.65.
- Largest: the missing/missing cell, 115 counted against 84.3 expected, z = 3.35. Forty further cohorts on the same configuration, four million particles, gave a total z of −0.21 for that cell, and the two pointers' misses are uncorrelated to 5 × 10⁻⁴. It is kept as issued.
- The reset code decodes the primary stream of 100,000 records exactly, and its length, 188,228 bits, equals the ledger entry.

## Sixty-four further configurations

[coverage-study.json](coverage-study.json). Mean χ² 22.8 on 22 checks. Of 1,408 standardised differences, 14 exceed 2.576 (14.1 expected) and 8 exceed 3 (3.8 expected). Every check's mean z is within 2.4 standard errors of zero. All five twin fractions were drawn.

The tails are somewhat heavier than normal for the small cells: late/early and the missing cells hold tens to hundreds of counts, and the spin sum in the late/early cell rests on about 300 particles.

## Reproduce

```sh
cd campaign/agent-b/instruments/LAW-0026-v2
python3 instrument.py init /tmp/r/config.json /tmp/r/commitment.json --rehearsal public-1
python3 instrument.py commission /tmp/r/config.json /tmp/r
python3 codes.py build /tmp/r/commissioning.json /tmp/r/codes.json
python3 instrument.py held /tmp/r/config.json /tmp/r/codes.json rehearsal/seeds.json /tmp/r
python3 rehearsal_check.py /tmp/r/config.json /tmp/r/codes.json /tmp/r/held.json /tmp/r/check.json
```
