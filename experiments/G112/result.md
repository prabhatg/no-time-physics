# G112 · Identical mean click times can conceal distinct one-pass flight times

An unmarked 24-tick passage and a 12-tick feedback passage both have **mean first-detection time 24 ticks** in the stationary, unlimited observation model. The first apparatus always clicked at 24 ticks. The second clicked at 12 ticks on half the launches, 24 ticks on a quarter, and 36 ticks on an eighth. Its exit probability came from two successive measured T47 A loops on one arm of a recombiner. A separately admitted direct pulse measured the different single-pass delays.

| Measurement | Long direct | Short loop with feedback |
|---|---:|---:|
| Direct reference stamp | 24 | 12 |
| First detection at tick 12 | 0 | 0.5 |
| First detection at tick 24 | 1 | 0.25 |
| No detection within 12 attempts | 0 | 1/4096 |
| Conditional mean of detections within that window | 24 | 23.964835 |
| Mean with remaining runs capped at their 13th attempt | 24 | 23.997070 |

Here both finite windows span twelve *attempts*. Their wall-clock lengths are different. The 24-tick unlimited mean is inferred from the stationary single-pass hazard verified over all twelve observed attempts. For SU(2), coherently adding one route matrix W and the bypass gives a bright-port effect proportional to the identity on the internal doublet. Hence the hazard p=(1+Tr W/2)/2 stays fixed even though each unobserved dark outcome changes the continuing state. For a perfectly dark four-loop word no launch clicked and the first-detection expectation is infinite. The finite capped mean in that case is only the chosen censoring bound. Mixed and polarized inputs agreed throughout. All 964 checks passed. A solver checks the unit-quaternion norm identity for the bright effect; the Lean witness gives the exact finite capped sum at p=1/2.

The model supplies equal arm durations, a common output-clock standard, a phase-stable recombiner, lossless zero-extra-delay feedback, and an independent direct reference route. Its distinction concerns the experimenter's inferred distance and arrival record. It gives no mechanism fixing the clock tick or physical edge length.

[First-detection bins](observations.csv) · [Means and missing mass](first_arrival_summary.csv) · [Checks](checks.csv) · [Figure](figure.svg)
