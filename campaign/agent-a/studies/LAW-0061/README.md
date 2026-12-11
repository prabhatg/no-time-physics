# LAW-0061 · Metered handoff and source emission latch

[Study registration](https://github.com/prabhatg/no-time-physics/issues/195) · [LAW-0060 predecessor](../LAW-0060/README.md) · [Frozen simulator](https://github.com/prabhatg/no-time-physics/commit/6198918b3e71d27ccda106dc5bbed55fc69109f1) · [Pre-score commitments](https://github.com/prabhatg/no-time-physics/commit/79468bca9c199b1660dcc27dd7d58d6a189aa438)

**Verdict: PASS.** Each accepted normal handoff is one discrete transaction. It changes the holder and advances the carrier register exactly once. A source-side emission independently advances a second register. Each register has finite capacity, and a rejected transaction preserves the whole state. An explicit alternate path changes custody without the metering action. The matched bypass uses this path with no source emission.

## Frozen results

| Test | Result |
|---|---|
| Four gate scales, summed route interval, and both clock forecasts within 1% on unseen routes | 32/32 |
| Worst oscillator-cycle error on unseen routes | 0.01322% |
| Worst survival-hazard error on unseen routes | 0.13648% |
| Legacy logs, receivers, holder cuts, and both clocks agree in the crossed comparison | 32/32 exact |
| Carrier counter distinguishes the 4% longer metered route from a 4% shared clock shift | 32/32, with both interval ratios within 1% |
| Source latch distinguishes suppression from common receiver blackout | 32/32, with separate counts of un-emitted and emitted-but-unseen marks |
| Added bypass handoffs leave the complete admitted record and both clock readings equal | 32/32 exact despite disjoint 1% interval bands |
| Last valid update and saturation guard | Last valid update passed. A full counter or a full required latch refused atomically. |

There were 160 held-out routes. The 32 novel routes each had four gates, independently varied even directional link counts, and signed controls. Counts and gate scales are exact within the discrete benchmark. The oscillator and survival scores include stochastic readout. The forecaster uses one short-route calibration for each sign and each target clock, with no held-out clock inputs.

## Mechanism and matched controls

Each gate has two directional relay arms. Each arm has one persistent tagged carrier and two holders. Alternating holder changes implement successive relay transactions. Boundary reads expose holder, counter and latch states per arm, along with the ordinary log and receiver totals. The forecast takes differences of those reads and the geometric mean of the directional counter deltas, normalized by short-route calibration. It separately computes un-emitted marks as counter delta minus latch delta, and emitted-but-unseen marks as latch delta minus the union of the receiver records.

The long route adds 4% more handoffs in both directions in every gate. The extra moves are even in number on every arm, so their holder parity agrees with the short route at every cut. In the suppression and blackout comparison all extra moves go through the counter. Suppression leaves their latches unchanged. Blackout advances the latched emission count and erases only downstream observations. Both target-clock draws are coupled.

In the bypass comparison the added completed moves avoid the metered transaction and emit nothing. The resulting public gate cuts, counter and latch histories, ordinary logs, receivers, and both clocks match the short run with a 4% shared clock shift. This is an exact model counterexample to using the public record to identify interval when the alternate path is admissible.

The evaluator supplies the equal-link flat 1+1 null embedding and benchmark clock laws. The register guarantee applies to admitted normal transactions, and the latch guarantee applies to the monitored source. Physical exclusivity of the metered path and faithful recording of actual emissions remain assumptions to justify in hardware. The local model uses no elapsed interval or hidden traversal count in its transfer update.

## Formal and archive replay

Lean 4.19.0 checked the successful local update, exactly one counter increment per metered handoff, latch increment on emission and invariance under suppression, the saturated-counter guard, accumulation over a complete successful history, unchanged carrier state after a closed bypass, one tagged holder, and equality of deterministic calls on identical input.

Z3 4.13.3.0 returned `unsat sat sat unsat unsat` in order for equal complete counters on different-length routes, a matched bypass, matching observer records under suppression versus blackout with the latch excluded, the same comparison with a faithful latch included, and acceptance of an already saturated counter.

The ZIP includes the issued public packet, unopened-at-forecast vault, forecasts, per-route and per-pair scores, and executable sources. Extract it and replay from the study directory with Python 3.12.16 and NumPy 2.3.5:

```sh
sha256sum -c pre-score.sha256
python3 study.py issue replay
python3 study.py forecast replay
python3 study.py score replay
for f in public.json vault.json forecasts.json score.json; do
    cmp "issued/$f" "replay/$f" || exit 1
done
lean Meter.lean
python3 verify_z3.py
```
