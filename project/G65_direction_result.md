# G65 supplement · Read the direction of the clock disagreement
Private. The original G65 finite-clock comparison was complete at the start. Replaying its archive reproduced all 261 primary checks, the fitted latency counterexample, held-out gravity predictions and original manifest. This supplement uses the same apparatus. Its new observable is available from the two integer counts already recorded on each launch.

**Among disagreements, memory 1 records the higher count with probability 50% for matched response rates and 72.74% for the slower-memory model that imitated the gravity signal.** The models agree on both counts in more than 99.9% of launches. Ties dominate a raw agreement score. The imbalance among the remaining launches measures an otherwise easily missed difference in memory response without measuring elapsed time on individual trials.

## Clock, flags and the held-out gravity comparison

G65 uses two, four or eight independently decaying energy stores, each releasing .05 model energy per tick, with a per-store rate of .075. An absorption sends opposite flag quanta along equal routes to the memories, which record the same clock at the ends of their own exponential waits. For a four-store clock, source link .25 and short flag path, an equal-rate model (200,200) with a guide-sensitive probe predicted a differential of −2.34345×10⁻⁵. A model with no extra guide coupling and memory rates (122.40843,200) reproduced that differential on calibration. With those responses frozen, increasing the source link to .40 gave −3.62657×10⁻⁶ and −2.51444×10⁻⁵ respectively. All four values are model predictions. The time parameter, Markov decay, common launch, flag paths and speed, probe gains and weak potential remain supplied. Clock and flag energy and recoil were separately accounted for, but their stress has yet to enter the gravitational field calculation.

## A bound independent of the optical arrival distribution

Let u and v be the response rates of memories 1 and 2. When the first memory latches, let k stores remain charged. The clock's next-tick rate is h=kα. In an exponential race the first memory's identity is independent of the time of first response and of the clock state there. Conditional on k, memory 1 can record a larger count only if memory 2 latches first and another clock tick occurs before memory 1 latches. Thus

    P(C1>C2 | k) = v/(u+v) · h/(u+h)
    P(C2>C1 | k) = u/(u+v) · h/(v+h).

At k=0 both probabilities vanish. For h>0 their ratio is R(h)=v(v+h)/[u(u+h)]. When u<v this exceeds one and decreases with h. The full odds are a weighted average of R(h), weighted by the probability of the opposite-direction outcome and the distribution of k. For a clock with any chance of disagreement this confines the overall ratio to [R(Nα),R(α)]. Equal rates give equal directional probabilities on every preparation. This conclusion does not require fitting the source's capture-time distribution.

For four stores at the G65 fitted rates, the analytic bounds on the slower memory's share of disagreements are 72.7299% to 72.7440%. The independent spectral calculation gives 72.7386% at link .25 and path 2. Under equal rates the probabilities per launch of a larger count in ports 1 and 2 are each .000256839. The unequal-rate case gives .000520348 and .000195019 respectively. This provides a clock-only control of the specific latency explanation for the probe signal.

## A prospective counting experiment

Retain both labeled counts on every independent launch, discard ties for the sign statistic, and stop at **80 discordant pairs**. Reject equal exponential response rates on the two-sided test if port 1 has the higher count on **28 or fewer, or 52 or more** of those pairs. Under a fair sign the exact binomial rejection probability is .009683. For the fitted rate asymmetry the rejection probability is .95065 on the short calibration path. Because disagreements are rare, collecting 80 requires **111,831 launches on average** under that alternative, or **155,740** under matched rates. These are expected stopping times. No launches were physically performed. The stopping criterion uses only whether a pair disagreed, with no dependence on which port won. A fixed budget of 80 total launches has very different sensitivity.

Unequal flag flight times or loss that preferentially censors one sign invalidate this calibration. In a one-store example with equal memory rates and one extra route delay, a surviving-charge probability of 1/2 across the extra flight gives different marginal tick probabilities despite identical local response laws. A rate claim requires independently matched paths, a shared monotone clock, independent exponential latches and preserved port labels. A free response law may depend on source preparation. The diagnostic constrains these memory models; it does not establish a new force.

## Independent calculations and formal boundaries

The supplement exponentiates the optical generator by a spectral expansion. It integrates the first-capture density against exp(−s t) analytically for each s. It then averages the finite-store binomial survival law through the common flight and the first memory wait. After the first latch it enumerates competing next-tick and remaining-memory rates until that memory latches. This gives both count labels without the parent program's clock-transition resolvents. All **1,840 cells in 48 archived joint distributions** were checked. Maximum absolute discrepancy was 6.70×10⁻¹⁴. The supplementary numerical runner passed 200 decisions.

Lean checked ten statements covering the directional race algebra, order of the rates, equal and depleted clocks, label exchange, mixture bounds, store energy, and the squared relativistic flag recoil identity. Z3 returned eight unsatisfiable negations and three satisfiable examples, including the path-delay and selective-loss alternatives. The directional formulas rely on the exponential race law supplied to the model. Comparisons to the original optical simulation, binomial power and the weak gravitational response sit outside the proof kernels. No random seeds were used.

G66 remains the open physical test. Put the finite clock, flag reservoir, emitted energy, transport and receiver recoil into the competing gravitational source budgets. Use a clock-only control and reversed flag momentum to test whether the guide differential survives.
