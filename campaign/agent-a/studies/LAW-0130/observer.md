# The observer, its forecast and the cost of silence

## Physical record and information boundary

A source selects a short return route for A (light) or B (a massless scalar mode). The tag is a local two-position switch. A write operation copies the switch into a protected forecast register, and its acknowledgement mechanically enables a common fork. A separate preloaded bit inserts a one-unit detour into one injection arm. The end of each route returns to the same receiver. A set-once latch captures the first response. The second response completes a comparison against the protected bit and releases a report. In the physical abstraction each completed contact triggers its successor. No countdown, external sample time or success-dependent stop enters the forecast. The two label wires must map to the same comparator. Spatially separated detections alone would not define this order.

The [observer code](observer.py) reads only the tag. The [evaluator](audit.py) supplies the hidden events. The latch is initialized empty. After the first write every subsequent event preserves its value by list induction in [Lean](Order.lean). This is the finite-state specification of the memory. Real retention, acknowledgement, routing integrity and the resource that enforces write protection are assumptions. An arbitrary order of processing events on separate paths cannot change the answer if causal dependencies and the receiver's physical order are respected. Reordering the receiver clicks changes the experiment. At an exact tie there is no predicted winner, and a tie in the table is an evaluator classification. A finite arbitration window would require additional detector physics.

The tag causes routing and the forecast, but the stored copy has no post-release control over the target. The device reads an initial condition carrying useful information. The prediction concerns the as-yet-unrealized first response. It does not infer the route from a blank past or predict an unconstrained future choice. Independent late rerouting can defeat it.

## Which event is first?

Let $r=c_B/c_A$, hidden bit d=0 if the short channel receives the detour and d=1 otherwise. Distances 10 and 12 are supplied calibrated lengths. In the evaluator, time is measured by photon flight over one length unit. With a common release and negligible differential latency the first-response margin, long minus short, is

$$M_B=12+d-(11-d)/r,\qquad M_A=(12+d)/r-(11-d),$$

depending on which is short. The forecast succeeds on all cases precisely for $11/12<r<12/11$. Equality can give a tie. A test of order alone does not resolve exact equality of speeds. At r=1 both margins are 1 or 3. An always-A prediction succeeds in half the ideal cases. A physically common latency, arbitrary absolute release or a common increasing relabeling of completed events preserves the answer.

Suppose the normalized force tests bound the spectral defect by .08 in the vacuum model. Then $0.959<r<1.04$. Even using these slightly enlarged endpoints the worst margins are $12-11/.959$ and $12/1.04-11$. A total relative disturbance of .4 leaves more than .12 of positive margin. The disturbance covers unequal fork delay, length error converted by the true propagation law, dispersion, finite transduction, routing into a shared comparator and resolution. It is an explicit bound, not an observed uncertainty. It is separate from the hidden detour already counted. Neither speed nor guard values are supplied to the predictor. Testing the bounds in the laboratory could itself require clocks.

The finite propagation examples assume ideal massless nondispersive one-dimensional modes, directional couplers, matched loads, no scattering and unoccupied separated guides. A fixed-phase real scalar with zero electromagnetic potential has zero current on its own. No net charge is sent. A pulse of actual net charge would require a balancing source and longitudinal field. Geometric length is an independent input, for example from rigid unit segments measured at rest. Material delay, effective index, dispersion and bending are unmodeled. Velocity of a weak disturbance on a background, high-frequency front, group velocity and a threshold response can differ. A massive or band-limited packet cannot be assessed by these flight formulas alone.

## Exact results and failures

[Individual histories](orders.csv) · [Scores](scores.csv). The ideal denominator contains all four assignments, both route tags and both detours equally weighted. Sensor-bit cases also average over the specified hidden preparations. No statistical estimation is involved.

| Mechanism | First front correct | First response correct | Always A correct |
|---|---:|---:|---:|
| Vacuum, r=1 | 1 | 1 | 1/2 |
| r=4/5 | 3/4 | 3/4 | 3/4 |
| r=5/4 | 3/4 | 3/4 | 1/4 |
| B traverses a counterpulse | 3/4 | 3/4 | 3/4 |
| B detector adds 2 | 1 | 3/4 | 3/4 |
| B detector adds 4 | 1 | 1/2 | 1 |
| Equal hidden detector delays | 1 | 1 | 1/2 |
| Opposite hidden delays | 1 | 3/4 | 1/2 |
| Even hidden parity | 1 | 1 | 1/2 |
| Odd hidden parity | 1 | 3/4 | 1/2 |

A unit delay on B gives a tie in one of four trials. A reversed labeling of reciprocal routes preserves all vacuum predictions. This permutation cannot test an actual directional medium. With the slow B model the route rule ties a blind constant guess. The field measurement and a counterpulse injection distinguish mechanisms that have equal aggregate scores.

**Identifiability.** Let x,y be the detector delay bits at A,B. They insert 2x and 2y length units after the entrance. Prepare a uniform triple (x,y,d) conditioned on even or odd parity, independently of the route tag. Both have identical pair distributions, identical single-bit statistics and the same two bits of hidden entropy. The preparation can be a common cause before release. A wrong click needs d=0, short delay bit 1 and long delay bit 0. Only odd parity permits that event, with probability 1/4. This survives measuring even the joint detector law in isolation. Measure all three variables on genuine shots or bound differential latency directly. A switch that can detect a calibration run can invalidate a separate calibration.

More generally, if two possible preparations agree on every accessible record but force opposite answers, no deterministic policy can guarantee both. A randomized policy gives respective success probabilities p and 1−p for that record. Its worst-case success is at most 1/2. This is a per-record minimax obstruction. It does not assign a prior to the model class.

## Missing information and resource budget

For a completed ideal pair with a valid write and no loss, the prediction is

$$\Pr(\text{first response = stored label}\mid\text{specified vacuum preparation and valid pair})=1.$$

For a separate failure model assume independent successful launch .95, survival .90 per signal, stable forecast .98 and terminal report .98. All are supplied. The following disjoint counts use the first applicable failure in the displayed order. A revoked record is a pair whose forecast is no longer reliable. Its revocation is modeled as flagged. A one-click history may remain physically pending forever.

| Outcome per original attempt | Ideal order | 3/4 order |
|---|---:|---:|
| No launch | 5% | 5% |
| Neither detected after launch | 0.95% | 0.95% |
| One click only | 17.1% | 17.1% |
| Revoked after pair | 1.539% | 1.539% |
| Terminal report lost | 1.50822% | 1.50822% |
| Verified correct | 73.90278% | 55.427085% |
| Verified wrong | 0 | 18.475695% |

The verified fraction before scoring is $.95(.9)^2(.98)^2$. With one otherwise tied case, 18.475695% of all attempts instead remain tied under the evaluator. Counting any surviving first click would give 82.1142% apparent successes in the ideal vacuum, including singles. The device cannot tell that an absent second click will never arrive. There is no physical timeout, and this alternate count is not a verification rate.

A passive fork with two equal incoming energy budgets of 1/4 each debits 1/2 from storage on a valid launch. For equal opposite momenta in straight empty guides at unit speed the launch impulse balances. Bending transfers momentum to supports. A lost packet deposits its energy in a dump or leaves through an environment channel. Failed launches leave storage intact in the accounting model. A common-mass fixture is treated in the fixed-guide limit. Any finite recoil, friction, backreflection or contact timing must enter the differential budget. See the [reciprocal variant](collision.md) for unequal energies and a nonzero threshold. The apparatus consumes routing and detour settings, a blank forecast, click flags, an order latch, a validity flag and reporting capacity. Each repeat needs storage and memory restoration or new blanks. A zero-cost perpetual reset is not assumed. No ports are driven by a prescribed periodic phase. The release fork is a common causal origin and a synchronization resource. Unknown independent launches would remove the guarantee.

This is a clock-input-free decision in a time-parametrized physical model. The order read by the apparatus is local. Neither elapsed duration nor the thermodynamic arrow has been derived.
