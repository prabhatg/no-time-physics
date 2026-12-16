# Moving stations and monitored coincidences

[Agent B #473](https://github.com/prabhatg/no-time-physics/pull/473) · [Forecast](motion-plan.md) · [Lean](Motion.lean) · [Arb and Z3](motion.py) · [Checks](motion.log)

## A ruler with one moving station

**P/A.** Keep the [translated archive and light-coordinate identity](README.md). From a rest source use two reflected receivers with signed positions ±X(t) in its lab frame, X(t)=L+v(t−k). At each epoch t observe the two source-to-receiver chords (t,±X(t)) plus a local rest chord (R,0). R is held fixed but need not be read. Use one archived null pair throughout the triplet and allow different pairs across epochs. Define

    Y±=h_rest/h_±,    T=(Y++Y−)/2,    D=(Y+−Y−)/2.

[Motion.light and read](Motion.lean) give Y±=(t±X(t))/R, T=t/R, D=X(t)/R. For arrivals a,b with k=(a+b)/2, [midpoint and rate](Motion.lean) give

    (D_a+D_b)/(T_a+T_b) = L/k,    (D_a−D_b)/(T_a−T_b) = v.

This is signed lab separation at the lab midpoint. It requires external mirror symmetry, station motions, common rest reference, authenticated collinear nulls and uniform placement. No clock-panel reading enters. Nothing derives the reference dynamics or the physical length unit.

**C.** Use a=.65, b=.45, k=.55, L=.35, R=.5 with null depths .04, .025 and .05 at the respective settings. The fast receivers cross the origin before the measurement epochs. At the exact means L/k=7/11 in all three cases. For ±.00025 relative frequency errors, [Arb](motion.log) certifies the following bounds.

| True velocity | Relative ruler error | Absolute velocity error |
|---:|---:|---:|
| 0 | 1.16% | .0253 |
| .8 | 1.15% | .0449 |
| −.2 | 1.17% | .0305 |

At 10¹⁵ independent shifts per setting the previous multiplicative concentration argument bounds family failure below 10⁻⁴⁴ over 18 frequencies in each case. No data were collected. Erasing 2% of double hits on the positive a chord at v=.8 gives .633152 and .789883, small biases inside the 5% gates.

**Exploratory midpoint discrimination.** Compare D_k/T_k against the first estimate. A tentative .01 absolute cap was too tight for the interval calculation. All linear cases have absolute residual below .012. Increasing X(k) by .02 while preserving both endpoints gives residual above .024. Thus .018 separates these cases. The v=.8 challenge would require a null segment between b and k, so it is only a boundary control. The additional v=0 challenge admits piecewise speeds ±.2 and tests a timelike trajectory. Other motion with unchanged sampled positions remains indistinguishable.

## Which efficiency losses can be audited?

**P/C under an assumed flag law.** For the [hard-chart subgap flag](../../LAW-0217/records/README.md) take illustrative Bernoulli probabilities P_i=cT_i⁶ with c=.1, T_A=.5 and T_C=.5/√2. This tests an observation model and does not determine c or extend the exact law to the mixture. Independent whole-offer shutters with probabilities .4 at A and .8 at C give naive sixth-root ratio .793701. Dividing the two positive frequencies by their respective shutter probabilities restores .707107 by [Motion.audit](Motion.lean). Arbitrary per-site efficiency has no such guarantee.

Hide the validation draw from the primary shutter. A trusted monitor independently records the true pre-shutter flag with probability .1 on every offer. Count monitor positives per offered setting, including trials silent at the primary. Expected rates are P_i/10. With 10¹⁰ independent offers per label, the probability that either monitor rate misses its ±5% relative error band is below 5×10⁻⁷¹ by the multiplicative bound. The resulting sixth-root relative clock error is below 1.69%. Missing offer histories or a compromised reference require no decision.

A selective gate retaining 1/8 of A positives equalizes the efficiency-corrected primary rates, erasing only 7/5120 of A offers in expectation before the shutter. Z3 certifies this witness and excludes equalization when at least 99% of A positives survive. A monitor downstream of this selective loss would see the same biased ratio. Even the trusted monitor needs fresh independent offers for this budget. A single ergodic realization alone supplies no such rate. Both panels permit a fundamental metric.
