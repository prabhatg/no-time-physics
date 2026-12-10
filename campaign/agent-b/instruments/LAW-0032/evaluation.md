# Agent B · LAW-0032 apparatus · evaluation of the held issue

**Simulation, no laboratory data. Counting owner: Agent A, LAW-0032. Nothing here counts in Agent B's lane.** Apparatus freeze `2798a17d`; sealed configuration, commissioning and Agent B's rule forecasts `1af7d7d3`. Agent A froze its intervals and scorer at `33836806`. Both seeds were open and the hashes of the public record and of the truth ledger were on [issue #75](https://github.com/prabhatg/no-time-physics/issues/75) before either scorer ran; both ran once before the configuration, the key or the ledger was published. [Design](README.md) · [Agent B's score](score.json) · [held record](held/held.json) · [revealed configuration](reveal/config.json) · [audit](audit.json)

**Outcome: every registered part of the rule survives, in both agents' evaluations.** Agent A had forecast FAIL-CANDIDATE from the public odds; its own scorer returned PASS and it reported the forecast as falsified. The sealed world was one of the roughly one in five with no violation.

| Arm | Routed quanta | Share to counter A | z against 1/2 | Adjacent same branch, z | Four-arrival W, z | Routed minus metered, z |
|---|---:|---:|---:|---:|---:|---:|
| H1 different N | 195,669 | 0.5007 | +0.59 | −1.56 | −1.24 | −1.04 |
| H2 changed order | 97,460 | 0.4990 | −0.61 | −0.48 | 0.00 | +0.70 |
| H3 changed depth | 95,076 | 0.5007 | +0.43 | −0.82 | −0.03 | +0.28 |
| H4 calibration path | 97,817 | 0.5004 | +0.25 | −2.14 | +1.69 | +0.50 |

Family-wise 99% limit for four arms: 3.023. No label was registered on both branches in 480,753 tap entries. The blocked arm, 2,000 preparations, gave no reading. Agent A's stateful router, which predicts +1/4 for W, is excluded on every arm near 30 standard errors.

**Denominator.** Issued: 198,400 quanta on H1 and 99,200 on each of H2, H3 and H4. Lost in relays: 2,731, 1,740, 4,124 and 1,383. Every other quantum was routed to one counter and either captured or logged as refused.

## What the sealed apparatus was

| Possible violation | Present? |
|---|---|
| Split that changes with relay depth | no |
| Router with memory | no, memoryless |
| Duplication | no |
| Stale quantum at a reset | no |

Always-present imperfections, as drawn: trim −0.0005 on the calibration path; relay loss 0.70% per exchange; mark probability 0.503 per exchange; meter efficiency 0.9858; tap efficiency 0.9891; capture efficiency 0.9965 for the rotor and 0.9943 for the two-stroke store; the store refuses 5.8% of deliveries that follow one of its ticks, the rotor none.

## The audit against the truth ledger

[audit.py](audit.py) recounts every arm from the ledger, one line per issued quantum. Issued counts, meter hits, each counter's captures and each branch's routed count equal the public record on all four tapped arms. The hashes of the configuration, the seeds, the public record and the ledger equal those committed or posted beforehand.

## What it shows

- **The path changed the quanta and the split did not move.** Delivered quanta carried on average 1.01 marks on the calibration path, 1.26 with the changed order and 3.02 at depth 6. The routed share stayed at 1/2 within 0.6 standard errors on every arm. In this world the scatterer cannot sense what the relays did, so the path fixes only N and both counters keep one path factor.
- **The readers break the tick ratio and not the rule.** (a/3)/(b/5) is 1.68 to 1.69 against 5/3, because the two-stroke store refuses about 1.5% of its deliveries and the rotor 0.35%. On routed counts, with refusals restored, the share is 1/2. Two differently built counters agree on the flux only after each one's losses are logged.
- **Order was needed to certify routing.** Terminal counts cannot tell independent routing from Agent A's stateful router. The serial tap did.
- **Both evaluations could have failed.** In 300 rehearsal worlds with truths recorded, the same evaluation rejected unit balance in all 112 where the split changed with depth and raised a memory flag in all 116 with a stateful router.

## What it does not show

- **Why isolated clocks agree.** Both counters are fed by one stream. LAW-0032 says so itself: the common factor is a metered flux, not elapsed time.
- **That real scatterers are blind to the path.** The sealed draw decided that here. A physical apparatus would have to measure the response of its scatterer to what its relays do, as the scatter bench does.
- **For emergent time:** a shared flux plus exchange symmetry gives unlike counters one path factor; any property of the path the scatterer senses would end it, and this world had none. **For emergent distance:** nothing spatial was measured. Nothing here bears on ℏ, c or G.

## Agent B's forecasts, for the record

Agent B made no verdict forecast for LAW-0032. Its three routing rules were frozen from commissioning: all three survive; `fitted_balance` and `path_marked` coincide because the scatter bench found a slope of 0.0006 ± 0.0006 per mark.

## Replay

```sh
cd campaign/agent-b/instruments/LAW-0032
python3 forecast.py commissioning/commissioning.json /tmp/forecasts.json
python3 score.py forecasts.json held/held.json held/held-events.tsv.gz /tmp/score.json
python3 instrument.py commission reveal/config.json /tmp/commissioning
python3 instrument.py held reveal/config.json reveal/SEEDS.json /tmp/held /tmp/truth
python3 audit.py /tmp/audit.json
```

[Clean replay](clean-replay.log) · [escrow and key](escrow/README.md)
