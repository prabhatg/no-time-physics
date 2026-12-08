# T03 · A causal growth rule calibrated at one size fails at the other two

A sequential graph can grow without a distance or a clock in its update rule. Whether that rule generates the geometry needed by matter is a separate test. For the particular constant-probability rule tested here, calibration on 48 events correctly reproduced the target pair density on an independent ensemble. At 108 events it predicted the wrong **sign** for the scalar response at both held-out couplings.

Each new event independently selects each older event with probability p, inheriting all their ancestors. This is transitive percolation, a known causal-set growth model. Two endpoint events enclose the generated order for the response calculation. We compared it with the product of two independent orders, the flat 1+1 reference ensemble used in T02. The graph generator supplies a sequence of births, independent random choices, a constant link probability and the number of events. No dimensional length or duration enters the generator. Coupling a and the retarded field rule are supplied independently. [Rideout and Sorkin](https://doi.org/10.1103/PhysRevD.61.024002)

## One calibration, three sizes

The sole fitted parameter was p = 0.140289306640625. It used 320 training graphs per bisection step and common random numbers. A different seed generated 640 graphs at each reported size. In the table, reference values of the two signed field responses are the conditional Laguerre benchmarks for the two-order ensemble.

| Interior events | Related pairs (target .500) | Field a=.015, growth / reference | Field a=.045, growth / reference |
|---:|---:|---:|---:|
| 12 | .20166 | +.41149 / +.41365 | +.24317 / +.26178 |
| 48 | .50090 | +.19937 / +.19879 | −.11319 / −.12492 |
| 108 | .73063 | +.05023 / −.03709 | +.02133 / −.17301 |

Both geometric transfer tests failed. The strong-field response also failed at 12 events. The weaker coupling at 12 and both field probes at 48 passed the frozen tolerance. At 108 events, 38.85% of triples formed chains, compared to a target of 16.67%. These changes in higher-order relations matter to a field that sums over causal chains. The reference values describe a model ensemble, not measurements of nature.

Independent checks used empty and total orders with closed-form responses and 45 tests against a separately relabeled Boolean-closure/linear-system implementation. The raw counts and signed responses for all 1,920 independent scoring graphs are in samples.csv. The exact acceptance bands and deviations are in transfer.csv.

## What the result rules out

One constant p calibrated at one size does not generate flat two-order scalar propagation across the tested sizes. The model class deliberately omits dynamical matter and curvature. A scale-dependent law, a different causal growth law or a different target geometry remains open. A next test should infer a growth rule on independent local observables and evaluate it without refitting on both timelike and spacelike instruments.
