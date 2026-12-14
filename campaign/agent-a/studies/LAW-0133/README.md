# LAW-0133 · Can a finite observer predict the next exchange?

**Yes, conditionally.** Two finite reservoirs can drive a forecast without a fresh energy supply or a clock reading at each exchange. A large gain leaves too little room for another gain. The sign of the next current then follows from a stored bit. What makes the prediction reliable is a limit on transfer size and a guarantee about what can happen between contacts.

[Design lock](protocol.md) · [Dynamics and observer](theory.md) · [Fluctuation bounds](noise.md) · [Physical predictions](physics.md) · [Adversarial review and replay](review.md) · [Next test](next.md)

## The result that survived

[LAW-0132](../LAW-0132/README.md) imposed five incoming tokens each return. Here seven tokens circulate between the two stores. The forward collision transfers either 4–6 units of stock into A (low) or 2–4 units out (high). Once the observer sees a low, another low cannot fit. Three consecutive highs also force a low. These implications hold for arbitrary allowed branch sequences. Travel times can vary. Preparing the carrier, a direction, the return mechanism, a branch distribution and reliable records are separate physical resources.

Under the specified stationary independent branch law at ε=1/2, the following policies use only prior signs.

| Decision | Fraction answered | Accuracy on answers |
|---|---:|---:|
| Always high | 100% | 62.5% |
| Opposite of last | 100% | 75% |
| Predict low only following two highs | 100% | 84.375% |
| Answer only when forced by the sign history | 39.0625% | 100% |

The last row is optimal for certainty in the ideal independent model. If an unseen contact swaps the reservoirs during flight, every individual launch looks the same, but high after low falls from certainty to 12.5%. Even one missed contact reduces this forecast to the baseline 62.5%. Inspect both ends of the flight.

![Coverage and accuracy by history length, and exact count distributions under three calibrationally identical processes](comparison.png)

The left panel uses the independent model. The right shows probabilities of selected counts out of 64. All three processes match every consecutive eight-contact calibration, including the stocks. The probability of exactly 40 highs varies from about 38% to 79%. [Full integer weights](support64.csv) · [Longer horizons](laws.csv)

## What this changes for unification

A single predicted exchange now has a signed energy transfer, a pulse order, a launcher reaction and a stress prediction. The [field analysis](physics.md) adds a way to test a whole class of gauge couplings by predicting pressure from magnetic response. The switching rule and action are still independently chosen. A material derivation linking them is the largest gap.

The old 39–41 count interval has only **95.13%** coverage under the new independent model. This is an exact probability for a random stationary starting section before censoring. A finite record cannot determine the long-run count variance even among mixing rivals. With a known microscopic transition graph, one cycle can instead give a quantitative lower bound on that variance per contact.

No time reading enters the policy. The mechanical realization uses a time-parametrized flight and physical event ordering. A finite reversible tape supplies a finite horizon of apparent randomness. A paid observer eventually exhausts its initial work. We have neither an eternally operating, self-resetting observer nor evidence that time is dispensable in fundamental physics.

This study contains analytical derivations, exact enumeration, 38 Lean statements, 71 Z3 queries and two independent internal AI reviews. No laboratory or astronomical measurements were used.
