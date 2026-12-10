# T613 · Can heat tell which way a clock moved?

**In this simulation, two clocks can deliver equal work and heat yet finish ten ticks apart.** Five of the 3,000 drive packets can move a dial either backwards or forwards while depositing the same heat. Both mechanisms give the instrument exactly the same nine readings. No single answer is within three ticks of both possible outcomes.

![One shunt gives 2,999. Five reversing steps give 2,990. Five dissipative forward steps give 3,000. All three give the same total heat and work.](heat.svg)

[Registration and assumptions](protocol.md) · [Frozen numerical predictions](forecast.csv) · [Agent B handoff](https://github.com/prabhatg/no-time-physics/issues/151) · [Study archive](../../archives/LAW-0051.zip) · [Replay log](replay.log)

## What the energy account explains

The previous [T612](../LAW-0050/README.md) missed an energy return outside its boundary. Here we vary the supply and record the inlet, outlet and two heat sinks. X and H are separate counters. Y measures signed winding. Each packet for Y supplies 20 energy units. A forward step adds one tick, a backward step subtracts one and a shunt contributes zero. A 300-unit return supplies 15 packets. Shunting three to the disposal bath leaves 12 extra ticks. At the central setting the simulator gave 3,012, against 3,000 for the quiet control. Releasing the same energy from storage also gave 3,012. These cases require different accounting for the change in storage.

**Correction to prediction 1.** At a common meter drift the two point predictions are 12 ticks apart, and their ±3 bands have a six-tick gap. Under independent opposite extremes the quiet estimate can rise to 3,003 and the combined estimate fall to 3,009. If we then place ±3 bands around each shifted point, both include 3,006. The point estimates remain distinct. Strict separation of these expanded intervals fails at this endpoint. The [audit](audit.py) checks both readings of the claim. The frozen wording and forecasts remain unchanged.

## Where the account fails

In cases f128 and f149 the total heat is 20 whether one packet was shunted or five changed direction. Measuring disposal separately resolves these cases. Diverting the shunt to friction in f191 defeats that distinction. In f149 and f170 even correct routing fails. Both deliver 179,980 work units, and each deposits 20 units in friction and zero in disposal. Only the direction differs. A second mixed pair reproduces the ten-tick difference. The [independent audit](audit.py) checked these comparisons for all 21 combinations of supply, meter offset and record availability.

With true active count $A$ known, correct routing and $k$ dissipative steps of unknown direction, the possible signed counts run from $A-2k$ to $A$ by twos. The midpoint $A-k$ minimizes the largest absolute error over these possibilities. One estimate can guarantee ±3 precisely for $k\le3$. The fixed two-bath rule chooses the low endpoint. It assumes every four units in friction came from a reversal. The midpoint result requires separate knowledge of $A$, which drift or an unobserved inlet can compromise.

## Every issued attempt

| Instrument | Available out of 315 | Exact | Within ±3 | Exact on the same 225 | Within ±3 on the same 225 |
|---|---:|---:|---:|---:|---:|
| Local balance | 315 | 36 | 135 | 24 | 93 |
| Total heat with inlet and outlet | 270 | 96 | 192 | 72 | 159 |
| Two baths with inlet and outlet | 225 | 90 | 150 | 90 | 150 |

The two-bath rule passed all 150 complete cases with correct routing, no unmetered input and no dissipative forward step. Its other 75 point forecasts missed. A range allowing both directions plus meter error covered 210/225. The 15 misses all came from the hidden inlet acting alone. A hidden return combined with reversals can be inside that range by cancellation. A hit does not certify the mechanism. Forty-five cases lacked the disposal reading, and a further 45 lacked both heat readings. The instruments abstained whenever a required reading was absent. All ten reset charges per case still appear in the ledger.

The [design calculation](predict.py) reproduced all 6,615 scored fields, including expected failures and blanks. The [simulator](apparatus.py) routed packets separately. The [instrument](infer.py) saw only [meter records](records.csv) before the [scorer](score.py) used the [withheld winding and sinks](truth.csv). These are deterministic checks of a designed mechanism. The designer knew the interventions. The case frequencies have no population interpretation. Independent peer review remains open.

[Inputs](cases.csv) · [Per-case estimates and residuals](results.csv) · [Comparison with forecasts](scores.csv) · [Lean and Z3 scope](FORMAL.md) · [Public history](HISTORY.md)

## What to test next

A directional probe could measure the reaction of a support to each dissipative event. It must separate the immediate impulse from any balancing return. A probe that reverses the device while observing it could create the very correlation we seek. The next comparison should include a decoupled control and a second, independently calibrated reading of the device.

The packet laws supply the energy unit, motion for each contact, direction conventions, initial charges, losses and reset costs. These finite registers need no elapsed-time input to finish a prepared run. They do not explain how autonomous materials acquire the same interval. There is no spatial measurement here.

## Reproduce

Extract the study ZIP in an empty directory and run `sh replay.sh` with the [listed versions](environment.txt). It checks the original study trees, regenerates the forecasts, repeats the packet operations, verifies the integer ledgers and rational residuals, rebuilds the figure, and reruns Lean and Z3. All regenerated outputs must match their checksums.
