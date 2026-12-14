# LAW-0132 · What can a returning observer predict?

**The mean ergodic theorem helps identify what survives averaging. A conserved, finite energy store gives a much stronger forecast.** After 64 complete records in the five-token model, the observer predicts that 39 to 41 of the next 64 returns will be high-energy events. The very next outcome can still be a fair coin from the observer's perspective, even in a reversible deterministic system.

[Design](protocol.md) · [Mean theorem](ergodic.md) · [Sharp bounds](bounds.md) · [Observer](observer.md) · [Quantum instrument](quantum.md) · [Unification](physics.md) · [Review and replay](review.md) · [Next study](next.md)

## The main obstruction

The source gains five energy tokens and pays eight extra on a high event. If S is its stock and K counts highs,

$$8K_N-5N=S_0-S_N,\qquad 0\le S\le15.$$

This constrains every permitted history. It also advances S modulo eight by five each return. An exact **eight-event phase** is built into the assumed exchange. More generally, for a stationary binary process with mean 5/8, uniformly bounded root-mean-square count discrepancy implies an eigenphase of order eight. The theorem about averages alone does not imply such precision. No duration in seconds follows.

![Two matching pasts with divergent future counts, and quantum count probabilities](comparison.png)

At the two positions on the left, the same past record leads to different next events and opposite extremes of the allowed count. The right panel shows exact word probabilities for two starting levels of a monitored 16-level source. [Classical histories](histories.csv) · [Quantum counts](quantum.csv)

## What transfers to physics?

In the [three-pulse model](../LAW-0131/README.md) high and low launches have different recoil, pulse order and pressure signatures. The predicted total integrated energy density minus longitudinal pressure over 64 returns is **351 ± 27/8**. This transfer assumes the action and calibrated readouts. Two rival contacts can preserve the steady average. One also preserves the two conditional averages. Lagged records distinguish it.

- The worst-case error of a point count is one. One upper-half stock bit reduces it to half a count with a real-valued estimate. Two endpoint bits recover the count exactly given the feed and a reliable independent return counter.
- Energy conservation on every quantum measurement branch preserves the count interval for coherent inputs. A channel balanced only in expectation has about 30.11% coverage.
- Under the illustrative losses, 25.20% of original preparations yield a verified interval with complete labels. Two additional endpoint readings at 99% availability raise the inventory verification rate to 47.00%. Missing returns remain unresolved without an independent completion event.

The physical rules of the repeated apparatus, fixed replenishment, geometry, block length and reset resources remain supplied. The stationary model is an idealization. There are no experimental observations. This work includes 33 Lean statements, 66 Z3 queries, two independent AI reviews and an archived replay. The infinite-dimensional arguments remain analytical.
