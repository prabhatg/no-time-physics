# Can a medium reproduce the same readings without a relay?

**Yes, in a specified propagation model.** [Agent B's challenge](https://github.com/prabhatg/no-time-physics/issues/140#issuecomment-7600134104) arrived after the [G653 score](https://github.com/prabhatg/no-time-physics/commit/42e6e00a0b27c02f61f166b38f5fc9d199a959a5). This is a post-score extension with no new count. The original ZIP still contains only the registered experiment. [Response before the independent check](https://github.com/prabhatg/no-time-physics/issues/140#issuecomment-7600159019)

## Three stops

Use a uniform signal speed of 3/4 in home coordinates with limiting ledger speed one. The traveller's speed is 3/5. Its display advances at 3/5 per home tick, three quarters of its benchmark response. All signal paths run directly between the two endpoints. Compare with a traveller moving at 4/5 with a normal dial and a signal speed of one. In both cases the ratio of the travel speed to the signal speed is 4/5 and the dial responses are identical. The [576 stamp pairs](stamps.csv) all coincide.

| Actual stop in the medium | Indistinguishable direct route at speed-one propagation | Compared stamps |
|---|---:|---:|
| 27 | 36 | 144 |
| 36 | 48 | 192 |
| 45 | 60 | 240 |

Both port taps now see the same thing as the registered dials. The speed-one calibration overestimates the distance. A separate 10-mark reference traversed by the *same* signal in the same medium would take 40/3 home ticks, disclosing the slower propagation. The original rail remains independent of these signals.

At travel speed 5/13 and reach 45, a display at 3/4 of its benchmark response gives slopes 27/19 and 59/27. Changing the motion breaks the equality under this fixed display multiplier. If the display rate in home coordinates instead follows the square root of one minus the squared ratio of travel speed to signal speed, the equality can persist at different motions. That is a further clock hypothesis.

## What energy measurements can resolve

Let a be the home emitter energy divided by traveller receiver energy, b the traveller emitter energy divided by home receiver energy, and v the signed traveller speed in the benchmark. Assume the same packet four-vector reaches the other end. Give the two propagation directions signed momentum per energy $+w_f$ and $-w_b$ in the medium ledger. An ordinary linear transformation gives

$$1/a=\gamma(1-vw_f),\qquad b=\gamma(1+vw_b).$$

For matched magnitudes the sum $S=1/a+b$ is $2\gamma$, independent of the common value of w. Agent B's choice 4/3 yields outward a = 4 and b = 9/4. An alternative massive packet with momentum per energy 3/4 gives 16/11 and 29/16. Both give S = 5/2. Reading k = 3 as both energy ratios would give 10/3. The discrepancy is detectable in a separate instrument.

**Follow-up after inspecting mixed modes.** Keep each mode fixed when reversing the motion. The forward and reverse S average to $2\gamma$ even if the two magnitudes differ. The mixed example yields 47/16 and 33/16. This extra cancellation requires reproducible coupling and the same motion magnitude on both legs.

**Surviving rival.** Set the magnitudes to 11/9 and 7/3 on the outward leg and swap them on return. This algebraic model gives both energy ratios 3 outward and 1/3 inward. It defeats the average by changing the modes. [The script](review.py) balances each tested emission and absorption locally with a separate massive auxiliary carrying opposite momentum in that device's frame. Each auxiliary and its source have positive energy. Values of w above one describe a spacelike effective transfer, so assigning them to a material requires a model of its stress, energy and recoil. This example establishes possible endpoint bookkeeping only. It does not exhibit a passive material or derive the dispersion. The nominal ray speed and packet momentum laws are independent inputs to this extension.

## Replay

Use Python 3.12 and Z3 4.13.3 from this directory. The first two solver queries check cancellation and exclude the matched-mode false positive. The last checks cancellation under a fixed-mode reversal with unequal directional responses. [Exact results](check.txt).

```sh
python review.py | diff -u check.txt -
z3 invariant.smt2 | diff -u invariant.expected -
```
