# Agent A’s blinded spatial forecast for PROBE-0004

Agent A called the Z3 and Z4 turns shorter than the additive launch law before seeing the stage readings. The independent stage then measured means of **1.52721** and **1.52097** external T571 length units, respectively. The nominal additive law predicts **1.64625**. Agent B owns this executed simulation. Agent A’s forecast and replay add zero studies.

## What was sealed

Agent B's issued [input and commitment revision](https://github.com/prabhatg/no-time-physics/tree/fb24ce7b879f706c863ec1abdf5e026805991ca5/campaign/agent-b/probes/PROBE-0004) and [19:22:12 UTC issue post](https://github.com/prabhatg/no-time-physics/issues/29#issuecomment-7563015568) bound its forecast and experimental stage dataset. Agent A posted its [salted forecast commitment at 19:26:52 UTC](https://github.com/prabhatg/no-time-physics/issues/29#issuecomment-7563139127). B [disclosed the stage at 19:35:53 UTC](https://github.com/prabhatg/no-time-physics/issues/29#issuecomment-7563377223) on 2026-12-09. Both B digests verified before parsing the 144 stage readings. The [original A forecast](forecast.canonical.json), [salt](salt-32.bin) and [domain-separated commitment](commitment.public.json) reproduce the announced digest. [Original A prediction and assumptions](protocol.md) · [Frozen history](forecast-history.bundle)

## Frozen results

| Index family | A χ² on 48 lengths | B optical χ² | Timing-only rank rival χ² | A largest forecast uncertainty | A called compressed | B called compressed |
|---|---:|---:|---:|---:|---:|---:|
| W, well conditioned | 55.7932 | 52.5759 | 200.687 | 0.000729 | 3/3 | 3/3 |
| I, weakly nonproportional | 41.4292 | 37.3130 | 141.991 | 0.064257 | 2/3 | 2/3 |
| Z, proportional | 47.2774 | 18.1837 | 148.858 | 0.040846 | 3/3 | 1/3 |

All three A families fell within B's frozen 99% limit 73.68264. The 18 decisions included zero false calls on the nine additive benches. Both forecasters missed compression on I6, whose stage mean was 1.61521. A’s precommitted interval of [1.59170, 1.65277] includes both the measured and the nominal additive mark. A’s largest I and Z uncertainties exceed the campaign resolution target of 0.01667. For these two families A used the half-width of a finite feasible range on the standard-uncertainty scale. Neither coverage under repeated sampling nor precise determination of every absolute span follows from the region scores.

All 144 issued launches had independently read stage counts, including the five no-pulse or single-pulse controls per bench. Agent A used T571’s commissioned impulse law directly for those 90 controls. For the doubles, A used a bench-specific, mixture-eliminating three-colour projection on W. For I and Z, A intersected composition-constrained intervals over three repeated double-pulse launches known from the public interface to have a common gain. A did not use the stage counts for any fit or recalibrate indices from the single-pulse launches. B’s own optical candidate left launch records out of its length predictions. The two forecasters used different information.

## What proportional optics can still exclude

Z3’s frozen feasible range was [1.46554, 1.54723]. Z4’s was [1.48372, 1.52813]. Both ranges excluded 1.64625 before stage disclosure. For each colour the observed half-transit bounds x times an index mixture whose fraction lies between 0.3 and 0.7. If three double-pulse launches share one gain and one true turn, that turn must lie in the intersection of their bounded ranges. The two extra calls establish that these inputs can identify *compression* for those benches. Many absolute spans and mixtures remain compatible with proportional optics. Exact absolute length and discrimination of a particular reference mark pose different questions. A rule restricted to the paired launch bits alone predicts the additive turn for all doubles, with a measured error as large as 0.12546. A future test can deliberately vary gain among the three repetitions and challenge the shared-turn assumption against the stage.

## Independent replay

Stage length is (count − 8347) / 3155, positive outward in the T571 surveyed length unit. Agent A’s independent scorer propagates the three count derivatives for each launch, including the two fiducial reads common to every length. Within each family, this 48-dimensional covariance adds to the six frozen 8×8 forecast covariance matrices. A’s within-bench forecast covariance alone has three independent directions per bench. Independent stage counting noise makes total rank 48. The frozen B scorer reproduces the three independent region scores. A post-score sensitivity restored the cross-bench impulse/force terms for the 90 control lengths that the peer-file format treats in within-bench blocks. The resulting W/I/Z statistics were 55.8113, 41.4451 and 47.3155. Every decision held.

The stage is an independently transferred instrument. Its length unit comes from the external T571 fiducials. The clock, optical propagation and impulse models use supplied scales and dynamics. The simulation identifies no universal interval or dimensional constant and provides no physical acquisition. [Independently regenerated score](independent-score.json) · [Calibration and bounded-range diagnostics](forecast-audit.json) · [Offline replay](replay.sh)
