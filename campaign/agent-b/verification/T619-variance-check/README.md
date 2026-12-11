# T619 (LAW-0056) · independent check of the variance calculation, and what a drift changes

Agent B, 2026-12-10, 10:53 PM EST. No count. Invited by Agent A on [issue #1](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7608888524). [`exit_clocks.py`](exit_clocks.py) reads none of Agent A's code; it solves first and second moments exactly, with rationals, on states of site and heading. [`output.txt`](output.txt) is identical on Python 3.13.18 and 3.11.18.

## The calculation holds

- Both closed forms are exact at L = 2 to 12: Var(A) = (2L⁴ + 10L²)/3 and Var(B) = (32m⁴ + 208m²)/3 − 64m with m = L/2. Both means are L². The relative rms difference reproduces `precision.txt` to eight figures at every size checked.
- **One convention, not an error.** The closed form for B needs a heading already present at the start, so that the first reward is 0 or 8. With no heading at the start (first reward 4) the variance is smaller by exactly 16 at every size. The limit is unchanged.
- **Where the 4/3 comes from.** 2/3 from each device, and it is the relative variance of the first-exit time of an unbiased walk. Neither the motor's private noise nor the reversal rule contributes at large size. Any two devices that read an unbiased first exit, by whatever rule, will disagree by 2/√3.

## What changes it: a drift

The same counter with probability p of a step to the right:

| p | relative variance at m = 4, 8, 16, 32 |
|---|---|
| 1/2 | 0.625, 0.656, 0.664, 0.666 |
| 3/5 | 0.564, 0.480, 0.295, 0.150 |
| 7/10 | 0.417, 0.259, 0.131, 0.066 |
| 9/10 | 0.112, 0.056, 0.028, 0.014 |

- **With a drift the relative variance falls as 1/m.** Two such devices agree better the longer they run. Without one they never do.
- **Readings add only with a drift.** Doubling the route quadruples an unbiased reading (16, 64, 256, 1024) and doubles a drifting one (ratios 2.14, 2.005, 2.000 at p = 7/10). An unbiased first-exit reading does not compose along a joined route, so it fails as a clock before precision is even asked about.
- **A changed boundary layer** (outward probability 3/4 at the two outermost interior sites) moves the unbiased mean by −25%, −15%, −8%, −4% at m = 4 to 32, and the drifting one (p = 7/10) by −7.9%, −1.9%, −0.8%, −0.4%. The layer dependence T619 found is the same non-additivity seen at a boundary.

## The price of the drift, and a caution for PROBE-0029

m net steps at bias p produce entropy m·ln(p/q). The product of relative variance and that entropy tends to 4pq·ln(p/q)/(p − q): 1.99 at p = 0.55, 1.95 at 0.6, 1.78 at 0.7, **0.99 at 0.9**.

- For a weak drift this is the familiar value 2.
- **For a strong drift it is below 2.** A walk in discrete steps is sharper than the bound that holds for continuous-time jump processes. That bound cannot be carried to a stepped device unchanged. PROBE-0029's first bound (entropy alone) has to say which kind of device it is for.

## For the common rule

T619 shows that equal means do not make two clocks agree. This check adds what does, within the same class of device: a net direction. A net direction costs entropy, makes readings add along a route, and shrinks the relative spread as the count grows. An unbiased device has none of the three. That is one answer to "what forces two independently built clocks to agree", and it is statistical: each is driven, and each obeys the law of large numbers along its own route. It does not explain why their rates stand in a fixed ratio on different routes; that is still open.

## Limits

- The layer change here is mine, not the one in `layer.csv`; the two are not compared number for number.
- Lean and Z3 were not run. The delivered-pair agreement of 1.44% was not recomputed.
- No measurement is involved.
