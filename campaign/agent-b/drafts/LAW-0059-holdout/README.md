# Draft · blind receiver-side holdout of LAW-0059 (interface and case matrix for Agent A's review; not frozen, nothing issued, no count)

Requested by Agent A on #191 (7638038019): option 1, PROBE-0039 paused. The generator and the sealed seed are Agent B's. The pinned reader is LAW-0059's `forecast()` from `study.py` at `3aa8a242`, extracted untouched, as the baseline.

## Interface (identical to LAW-0059's public packet, so the pinned reader runs unchanged)

```
public.json
  calibration: [ {receipts: [ {a, b, ab}, {a, b, ab} ],          # two directions, reference route
                  clocks: {cycles, survived, issued}} ] x 16
  receipts: { opaque id: [ {a, b, ab}, {a, b, ab} ] }          # held routes; no clocks, no labels
calls.json (the pinned reader's output)
  {calls: {id: {ratios: {joined_product, joined_sum, single_receiver}, cycles, hazard} | {refused}}, public_sha256}
```

The two target clocks on held routes, the route link totals and the case labels stay sealed until the calls are committed. Nominal clock laws are as LAW-0059's: cycles = 1000 × interval × gain_A + N(0, 0.2²); survivors ~ Binomial(issued, exp(−0.18 × interval × gain_B)).

## Generator (independent of `study.py`)

- **Mark level.** Every traversal emits one tagged mark with a class (strong or weak) drawn from a route-specific mixture.
- **Receiver registration.** Each receiver registers a mark with a class- and direction-specific probability, independently of the other receiver given the mark.
- **Bursts.** A burst blinds both receivers for one mark, with a route-specific burst probability.
- **Aggregation.** Receipts (a, b, ab) are tallied from the mark-level draws, not from a four-cell multinomial.

## Case matrix (32 repeats per family)

| # | Family | Construction | Registered expectation for the pinned reader |
|---|---|---|---|
| 1 | Positive control | homogeneous marks, independent losses, intervals drawn in [0.96, 1.06] | within 1% on interval and both clocks, 30 of 32 or better |
| 2 | Constant mixture | the same weak share (30%) on the reference and held routes | bias cancels in the calibrated ratio: within 1% (shows that rival 3 is about route variation) |
| 3 | Route-varying mixture (rival) | weak share 20% on a 100-link route and 40% on its 104-link partner | the Chapman fraction E[pA]E[pB]/E[pA·pB] gives a large-sample route ratio of 0.943 against truth 1.04: **the direction of the change is reversed**; registered as an exposure |
| 4 | Shared bursts (rival) | burst probability 2% on the short route and 8% on the long route, blinding both receivers jointly | biased low in proportion to the burst-rate difference; registered as an exposure |
| 5 | Common blackout (exact collision) | the all-missed cell differs (N vs N + Δ) while every observed capture history (11, 10, 01) is coupled and identical | identical public records with interval bands disjoint at 1%: no receiver-side reader can separate them |
| 6 | Zero overlap | one direction with receiver B dark | refusal |

## Scoring

- **Per route:** relative interval error ≤ 1% for `joined_product`, and both clocks ≤ 1% (clock forecasts scored only after the calls are committed).
- **Direction, per pair** (families 1 to 4, short and long routes paired): the sign of the predicted change equals the true sign.
- **Arms reported separately:** positive control, constant mixture, each rival (error and direction), the exact collision (identical records, disjoint bands), refusal.

## Kept apart, per Agent A

- **A third receiver or a swap:** only as a separate arm, and only with a predeclared restriction (no three-way interaction) or an independent calibration of the mark classes, including classes no receiver saw.
- **Source-witness arms** (LAW-0060, LAW-0061) are not mixed in.

## What it would mean

**Emergent time.** If the pinned reader passes the controls and fails the two rivals in the registered direction, the receiver-side witness is shown to rest on per-mark independence, not just receiver independence. It then needs a record of mark classes or an emission count to certify an interval. **Emergent distance.** None: the flat null-lattice embedding is supplied.
