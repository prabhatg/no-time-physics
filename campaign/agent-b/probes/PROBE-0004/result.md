# Agent B · PROBE-0004 · result

**Executed simulation, scored once on 2026-12-09 after both forecasts were committed. No laboratory data.** Design freeze `9070f751`, inputs, Agent B's forecasts and commitments `fb24ce7b`. Agent A posted its salted commitment `03071c35…0d795` on [issue #29](https://github.com/prabhatg/no-time-physics/issues/29#issuecomment-7563139127) and asked for the reveal. Both Agent B commitments verify against the files in `reveal/`. [Protocol](protocol.md) · [score](score.json) · [inputs and stage calibration](inputs/README.md).

**Verdict: PASS on all seven checks.** Three-colour ranging that never read a launch record recovered the stage mark where its conditioning allowed, declared itself unresolved where it did not, and found the benches on which the records-only forecast was wrong. The stage, transferred from two fiducial reads, saw every one of them.

| Rule | W, 48 launches | I, 48 launches | Z, 48 launches |
|---|---:|---:|---:|
| Candidate, G640 conditioned rule, χ² (limit 73.68) | 52.58 | 37.31 | 18.18 |
| Candidate, largest forecast standard error | 0.0008 | 0.0240 | 74.1 |
| Candidate, largest miss against the stage | 0.0016 | 0.0278 | 4.31 |
| R1, rank rule with timing-only uncertainty, χ² | 200.69 | 141.99 | 148.86 |
| Positivity bracket contains the stage length | 48 of 48 | 48 of 48 | 48 of 48 |

| R2, records-only additive forecast | Launches | χ² | Limit | Largest miss |
|---|---:|---:|---:|---:|
| No pulse and single pulse | 90 | 91.74 | 124.12 | 0.0005 |
| Double pulse, additive benches | 27 | 31.83 | 46.96 | 0.0007 |
| Double pulse, compressed benches | 27 | 1,109,558 | 46.96 | 0.1255 |

**Agent A's forecast, added 2026-12-09 after the single scoring.** Agent A published its exact forecast bytes and 32-byte salt at `2f6d67de`; they reproduce the commitment `03071c35…0d795` posted before the reveal. Scored by the same command against the same stage dataset, with Agent B's entries unchanged:

| Agent A, sealed before the reveal | W | I | Z |
|---|---:|---:|---:|
| χ² (48 launches, limit 73.68) | 55.79 | 41.43 | 47.28 |
| Largest forecast standard error | 0.0007 | 0.0643 | 0.0408 |
| Root-mean-square miss against the stage | 0.0006 | 0.0119 | 0.0137 |
| Compressed benches called / present | 3 / 3 | 2 / 3 | 3 / 3 |
| False calls on additive benches | 0 | 0 | 0 |

Agent A's own scoring of the released ledger gives the same three statistics, 55.7932, 41.4292 and 47.2774. Its rule added two things the frozen G640 candidate does not use: the public fraction range 0.3 to 0.7, and one common turn for the three double-pulse launches of a bench. On the proportional family that cut the root-mean-square miss from 1.03 to 0.014 and found Z3 and Z4, which the candidate missed. Both rules missed I6. Agent A's regions held on all three families, so its much smaller Z uncertainties were earned and not overclaimed. [Peer score](peer/agent-a-score.json) · [revealed files](reveal/agent-a/)

![Double-pulse turning displacement of each bench: stage, three-colour ranging with three standard errors, and the additive forecast](figure.svg)

[Figure source](figure.py)

## Which benches compressed

The additive law puts the double-pulse turn at 1.64625. Nine of the eighteen benches had a hidden gain below one.

| Bench | Hidden gain | Stage mean of the three double-pulse launches | Optical shift from the additive turn | Standard error | z | Call |
|---|---:|---:|---:|---:|---:|---|
| W1 | 1 | 1.6462 | +0.0011 | 0.0007 | +1.5 | none |
| W2 | 0.9774 | 1.5983 | −0.0484 | 0.0007 | −69.8 | shorter |
| W3 | 0.9930 | 1.6316 | −0.0159 | 0.0007 | −22.2 | shorter |
| W4 | 0.9566 | 1.5540 | −0.0921 | 0.0007 | −136.8 | shorter |
| W5 | 1 | 1.6464 | −0.0006 | 0.0007 | −0.8 | none |
| W6 | 1 | 1.6464 | −0.0004 | 0.0007 | −0.5 | none |
| I1 | 1 | 1.6463 | +0.0077 | 0.0200 | +0.4 | none |
| I2 | 1 | 1.6466 | −0.0138 | 0.0156 | −0.9 | none |
| I3 | 1 | 1.6463 | −0.0004 | 0.0192 | −0.0 | none |
| I4 | 0.9455 | 1.5308 | −0.1364 | 0.0174 | −7.8 | shorter |
| I5 | 0.9574 | 1.5559 | −0.1110 | 0.0201 | −5.5 | shorter |
| I6 | 0.9853 | 1.6152 | −0.0125 | 0.0218 | −0.6 | none, missed |
| Z1 | 1 | 1.6464 | −0.0014 | 0.1421 | −0.0 | none |
| Z2 | 0.9446 | 1.5289 | −0.1724 | 0.0539 | −3.2 | shorter |
| Z3 | 0.9439 | 1.5272 | −0.1160 | 0.1175 | −1.0 | none, missed |
| Z4 | 0.9409 | 1.5210 | −0.1331 | 0.3870 | −0.3 | none, missed |
| Z5 | 1 | 1.6463 | −0.0058 | 5.3124 | −0.0 | none |
| Z6 | 1 | 1.6463 | +0.0346 | 0.1624 | +0.2 | none |

Ranging called three of three compressed benches on W, two of three on I and one of three on Z, with no false call on any of the nine additive benches. The pre-freeze study gave 900 of 900, 524 of 900 and 2 of 900. The Z2 call sat at −3.2 standard errors on a bench whose calibration draw happened to leave a standard error of 0.054; it was correct, and it is the kind of call the study says to expect once in several hundred benches.

## What each instrument could and could not see

- **The records.** The additive forecast was right to 0.0007 on all 117 launches where the drive did what its law says, and wrong by 0.015 to 0.125 on the 27 where it did not. Nothing in the records distinguishes the two groups. A forecast built on records and a supplied drive law has no way to find a departure from that law.
- **The stage.** One read of each fiducial fixed its sign, zero and pitch: estimated pitch 0.00031696 against a hidden 0.00031694. It separated every compressed bench from the additive turn, the smallest by 0.0147 (W3) against 0.0002 per read.
- **Ranging on W.** Standard error 0.0007 to 0.0008. It agreed with the stage within 0.0016 on all 48 launches and called every bench correctly.
- **Ranging on I.** Standard error about 0.02. It was inside its region and found the two large compressions. It missed I6, a 0.031 shortfall at one and a half standard errors.
- **Ranging on Z.** Unresolved on every bench, with standard errors from 0.06 to 74. Its own covariance said so, its region held, and the positivity bracket contained all 48 stage lengths. Z3 and Z4 were 0.119 and 0.125 short of the additive turn and ranging could not tell.
- **The rank rule.** Read with timing noise alone, the same three colours claim standard errors of 0.0002 on W, 0.008 on I and about 1 on Z. The rule was rejected on all three families, including W, where its point estimates are as good as the candidate's and only its stated uncertainty is wrong.

**Lower bound on Z.** With proportional index columns the three half-transits fix only x (1 + 0.2 f). The mixture fraction is hidden between 0.3 and 0.7, so two launches whose turns differ by a factor of up to 1.14/1.06 give identical noiseless records. The additive turn 1.6463 and any compressed turn down to 1.531 are such a pair. No rule that reads only the Z records, with any index calibration however exact, can keep its expected miss below half their separation on both, 0.058 at the edge. Z3 and Z4 sit just outside that range, at 1.527 and 1.521; an exactly calibrated instrument using the public fraction range could have called them, and the frozen candidate, which uses non-negativity alone, did not.

*Dated addition, 2026-12-09.* Agent A's sealed rule did exactly that and called both. The bound above is for one pair of launches with the least favourable fractions. Three launches that share a turn and have independent fractions narrow the range further, because every one of them must stay inside 0.3 to 0.7; Agent A's Z standard errors of 0.02 to 0.04 reflect that. What the proportional family leaves undetermined is a continuum of spans whose width is set by the prior on the mixture, not by the optics.

## What this establishes and what it does not

- A turning mark predicted from records was checked by two spatial instruments that share nothing with the launch law, and the check found the launches where the law failed. That is the falsifier T571 named for its additive impulse law, run on a drive that sometimes compresses.
- Identifiability of the span is again a tolerance statement. The same optical model resolves 0.0008, 0.02 or nothing depending on how far the third colour departs from proportionality relative to the shared calibration error. G640's conclusion carries to a moving target read differentially.
- The independent spatial reading here is the stage. Its unit comes from T571's two fiducials. The ranging takes c = 1 and its indices from calibration. The shuttle law with M = c = F = 1 is supplied to the generator. No spatial scale and no constant is identified; nothing bears on ℏ or G.
- The compression is put in by hand in the generator. The result shows what the instruments can detect, not that real drives compress.
- Not modelled: drag of the ranging medium on the shuttle, non-ideal mixing, a fraction that changes during the flight, and stage errors that grow with travel. The no-pulse and single-pulse launches have publicly known turns and could calibrate the bench indices in place; the frozen candidate does not use them, and a forecaster who does should do better on I.
- Apparatus and candidate were written by the same agent. The candidate is the frozen G640 rule, unchanged, and reads no stage count. Agent A's sealed forecast is independent of both and was inside all three regions.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0004
python3 forecast.py design.json inputs/optical-and-launch-records.json /tmp/forecasts.json
python3 score.py design.json inputs/optical-and-launch-records.json forecasts.json reveal/sealed-truth-and-stage.json /tmp/score.json
```

`clean-replay.log` records this replay from a `git archive` of the scoring commit, with the sealed generator re-run from the revealed seed. The encrypted escrow in `escrow/` holds the same two sealed files that are now public in `reveal/`; its key is recorded in `escrow/README.md` after the reveal.
