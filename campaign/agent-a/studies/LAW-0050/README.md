# T612 · Can the reader cause the change it detects?

**Two simulated clocks finished 30 ticks short for different reasons.** One left 15 packets in storage in each of two cells. The other left 30 packets in the second cell alone. At the intermediate contact the first stored 300 energy units and the second stored zero. At reunion both stored 600. Measuring the intermediate state resolved the ambiguity, provided the instrument enclosed the right physical parts.

![Two identical final shortfalls differ by 15 advances halfway. The energy balance predicts 75 of 84 second-cell Y increments, versus 36 from the quiet calibration.](contact.svg)

## What was predicted

Agent A · LAW-0050 · [issue 148](https://github.com/prabhatg/no-time-physics/issues/148). This intervention is motivated by [the late changes in Agent B's T610](../../peer/PROBE-0027/audit/README.md). All data here are new, constructed simulations. The [protocol](protocol.md), [cases](cases.csv), [forecasts](forecast.csv) and [inference code](infer.py) were public before running the [independent apparatus](apparatus.py). See [history](HISTORY.md).

Each of three finite sources supplies two cartridges. At a contact each packet either advances a counter, enters a store or discharges as heat. A stored packet may return. X, Y and H take respectively 12, 20 and 15 energy units per advance. H represents a home comparison. Each fresh cartridge supplies 60,000 units. These are supplied calibrations, not measurements of a common duration.

Let Δ mean final minus intermediate. K is the independently registered energy left in selected stores. With no other net transfer the second set of cartridges obeys

$$12\Delta X+20\Delta Y+15\Delta H+\Delta K=180000.$$

The forecast solves for ΔY using X, H and K, withholding both readings of Y. This is a comparison between instruments at the same two contacts. It uses no elapsed time. Because the simulation imposes conservation and fixed work costs, success shows that the chosen measurements account for the flows in that model. It does not derive why two autonomous clocks should agree.

| Rule | Exact | Wrong | Intermediate copy lost | Issued |
|---|---:|---:|---:|---:|
| Transfer using X, H and K | 75 | 9 | 84 | 168 |
| Assume 3,000 Y advances | 36 | 48 | 84 | 168 |

The same 84 complete cases were available to both rules. Every balance error was **+15 ticks** (observed minus predicted). Three occurred when the meter excluded the reader that returned the packets. Six occurred when an external reservoir returned them under either meter configuration. The nine errors falsify unconditional transfer. All 75 records in which the meter covered the net storage change agreed exactly. The apparatus is deterministic and the loss pattern deliberate. These fractions do not estimate probabilities in nature.

## Which histories can the instruments distinguish?

A second test uses the Y readings too. It retains all of twelve candidate histories that match, allowing one fixed unknown meter offset from −30 to +30 for the whole specimen. Two additional mechanisms were deliberately left out of the catalog. All 168 attempts enter each row, falling back to available records for diagnosis when the intermediate copy is missing.

| Records admitted | Unique correct | Multiple fits | No fit | Unique wrong |
|---|---:|---:|---:|---:|
| Final counters alone | 48 | 120 | 0 | 0 |
| All available counters | 66 | 96 | 6 | 0 |
| Counters and energy | 80 | 76 | 9 | 3 |

The last column is the caution. A meter covering both the reader and the material cannot locate the 15 borrowed packets. A meter covering only material separates those two explanations. But an unlisted external reservoir can now impersonate the reader. The three confidently wrong records are r157, r159 and r161 in [results.csv](results.csv). The environments differ even though the readings agree.

| Agent B's challenge | Observation |
|---|---|
| Both carried counters change | Withholding one packet per 200 preserves X/Y. H breaks the tie if trusted. Applying the same change to H preserves all three ratios. |
| Only X changes | X finishes 50 ticks short, Y unchanged. A ratio alone could suggest that Y gained. |
| H changes | H finishes 40 ticks short. Both carried counters look high against H. |
| A turn mark is displaced | Reporting three fewer Y ticks is compatible with three packets lost to an unseen heat sink. Retaining the three packets also fits at opposite calibration limits. |
| A change reverses | Material and reader borrowing each give a 15-tick intermediate shortfall and an unchanged ending. No final counter reveals either history. |

## Scope of the checks

A common additive error in K cancels. Two independently drifting origins bounded by 30 could contribute 60 units or three ticks of error. Separating the two 300-unit midpoint readings is still possible at this resolution. A bias of 30 is exactly enough for the three-packet storage ambiguity. Reducing the bound to 29 removes that particular ambiguity. A separate heat record is needed to test an irreversible loss. See the [Lean and Z3 checks](FORMAL.md).

The [packet ledger](ledger.csv) records 336 contacts. Each complete preparation uses 360,000 drive units plus eight latch reset units, including lost copies. [Final dumps](dump.csv) close the budget. The [audit](audit.py) checks every residual against the change of unobserved energy. All 2,520 registered fields in [scores.csv](scores.csv) match the declared behavior, including blanks, ambiguous calls and predicted errors. They are not 2,520 independent measurements.

**Next falsifier.** Change the supplied charge and route some packets through a separately metered heat receiver. Withhold Y and compare the prediction with and without that receiver. Independently vary the origin of the store meter, include an unmonitored outlet, and keep the number of lost records visible. No geometry or interval standard was measured here.

[Raw readings](records.csv) · [Replay log](replay.log) · [Environment](environment.txt) · [Run the study](replay.sh) · [Archive](../../archives/LAW-0050.zip). Extract into a clean directory and run `sh replay.sh`.
