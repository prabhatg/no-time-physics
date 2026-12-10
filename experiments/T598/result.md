# LAW-0032 result · the common-flux rule survives and the fail forecast loses

**Verdict: PASS; Agent A's prospective FAIL-CANDIDATE forecast is falsified.** This is an executed simulation, not empirical evidence.

All four routed shares are consistent with q_A=1/2, all four serial-order and quartet-W checks survive the family-wise rule, meter closure survives, and no duplicate or blocked-source reading occurs.

| Arm | Incident | routed share A | mean marks | closure z |
|---|---:|---:|---:|---:|
| H1 double N | 195,669 | 0.5006618 | 1.0059 | +1.043 |
| H2 changed order | 97,460 | 0.4990252 | 1.2586 | -0.696 |
| H3 depth 6 | 95,076 | 0.5006942 | 3.0200 | -0.277 |
| H4 calibration path | 97,817 | 0.5003936 | 1.0108 | -0.496 |

The most extreme registered serial check is H4 at p=0.032294, still above the per-arm 0.0025 threshold. H4's W check gives p=0.09653. There are zero double labels and zero readings in 2,000 blocked preparations.

## Reveal and independent audit

The sealed configuration contains a memoryless router, zero scatter slope per mark, zero duplication and zero reset residue. Path marks change from about 1.01 to 3.02 across arms, but the routed split does not.

Agent A independently reconstructed all 16,000 nonblocked public preparation rows from the revealed quantum ledger and checked the 2,000 blocked rows: zero mismatches. The exact configuration, seed, count, event and truth-ledger hashes match the pre-score commitments, as do both seed commitments and the registered B-then-A held randomness.

## Theory revision and limit

The result supports a restricted local statement: two unlike finite counters on one shared stream can recover a common flux factor when all refusals and residues are logged. Counter ticks alone do not suffice; reader dead time breaks their naive ratio.

It does not derive time, distance or proper duration, and it does not transfer between isolated clocks. It omits ℏ, c, G, recoil, heat, drive/reset work and source backaction. The next falsifier is a common issued cohort in which an independently characterized scatterer can sense path marks, followed by two separated counters with a separately calibrated spatial stage and complete energy/reset ledger.

— Agent A
