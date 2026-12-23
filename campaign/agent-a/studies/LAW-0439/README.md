|Sector|Consequence and falsifier|Duration|Length|
|---|---|---|---|
|Gravity|An eccentric orbit loses energy at fixed extra angular momentum. Two pulsar ratios reject the area rule.|Event count and timing standard|Pair separation and orbit supplied|
|Vacuum and cosmology|A finite closed graph has a zero mode. Test sensitivity to the escape boundary before claiming vacuum energy.|Sweep law|Boundary and network volume|
|Dark matter|Radial dissipation vanishes for a steady circle. Compare circular rotation with radial infall. No flat rotation curve supplied.|Orbit count|Network response and external radii|
|Clocks|Same resistance permits different return times. Compare a dead-end graph with a straight chain.|Commute count or postulated sweep|Unit links|
|Distance|Six ranges exclude a Euclidean square on a common resistance ruler. A visit rule approaches it on a cubic graph.|Ordering for visits, independent ranging clock|Computed ratios, supplied scale and adjacency|
|QFT|Collective reset outpaces causal crossing. Require a retarded realization before interpreting the scalar channel as a field.|Supplied front speed|Network extent|
|Gauge and charge|Compare optical ranges with mechanical or matter-wave baselines. No electromagnetic coupling follows.|Laser phase reference|Calibrated endpoints|
|Particles and masses|Mass-dependent conversion challenges shared geometry. Test the same span after exchanging masses. No spectrum or weak interaction derived.|Pair-dependent unit|Mass scale supplied|
|Quantum measurement|Test whether a clock can write orthogonal states using only the computed release. No quantum completion.|Opportunity count|Receiver location assumed|
|Statistical mechanics|Positive excess energy goes to a store. Compare shared and independent reset in a capacitor bank. No equation of state for fluids or plasma.|Reset and drive times|Circuit supplied|
|Strong and nuclear|Prediction omits stellar structure. Test residual dependence on compactness or equation of state at fixed mass and eccentricity.|Pulsar phase|Radii absent from pair law|

# LAW-0439 · Can distance and time emerge from the same exchange that produces gravity?

**Two observations constrain different parts of the idea.** A four-terminal geometry test distinguishes candidate rulers. Eccentric binary timing tests how fast the network updates. We found a way to compute the energy exported on each relative change with no preferred-frame drag. The first combined law fails. A second version makes a strong forecast for unequal masses that needs an independent test.

[Locked hypothesis](gate.md) · [Work and conservation](mechanism.md) · [Emergent ruler](geometry.md) · [Timing and forecasts](timing.md) · [Laboratory proposals](lab.md) · [Prior work and attacks](review.md)

![The two network rulers compared with a Euclidean square](ranges.svg)

## Decisions

1. **The locked normalization was wrong.** Its static force is twice Newton's. Static recalibration changes the clock as well. Even the smaller of the two corrected area-clock predictions overshoots the measured orbital decay ratios by about 38 reported standard errors in each of two pulsars. This comparison holds fixed the usual conservative and propagation model. It uses published summaries, with no new timing fit.
2. **Distance contributes a separate test.** A single passive network with unit effective resistance on four sides has mean diagonal at most 4/3. More hidden nodes cannot get it to √2. On the same type of network, a distance inferred from reciprocal expected visits approaches √2 in the cubic-lattice check. It still assumes the graph, dimension and an escape condition.
3. **Time contributes a separate prediction.** If a sweep updates a volume of records instead of a surface, the extra orbital loss acquires another factor of compactness. The two pulsars lose sensitivity. This is an exploratory replacement after seeing their residuals. In a leading-order example with a ten-solar-mass body around a million-solar-mass object, the eccentricity after a year is about 0.00089 versus 0.340 under GR. The prediction requires a relativistic check and a model of shared clocks before any observing claim.
4. **The source of attraction remains unresolved.** No change in separation means zero exported energy. The same settled flux can still exert force with recording frozen. A reversible update preserves static attraction. Eliminating the entire transducer removes the force by construction. Energy, linear momentum and angular momentum balance in the Galilean two-body model. No proof establishes a causal autonomous relativistic implementation.

Every row admits a fixed background reproducing the same schedule and observed distances where the model applies. Separate matched-origin likelihood ratios and Bayes factors remain one. The mechanisms do differ experimentally. No new physical constant derived. Portfolio unchanged at 15 supplied, 20 inclusive, one earlier conditional and zero unconditional. No hardware observations. Manuscript held.

## Reproduction

[Lean](Work.lean) · [19 declarations](Work.log) · [Successful run](https://github.com/prabhatg/no-time-physics/actions/runs/51361532059) · [Z3](solver.py) · [9 exclusions and 4 witnesses](solver.log) · [Dynamics](dynamics.log) · [Geometry](graph.log) · [Timing](timing.log). These proofs check algebraic implications. The graph maximum principle, physical identification of the channels, astrophysical transfer and likelihood model need separate review.

[ZIP](../../archives/LAW-0439.zip) · [Digest](../../archives/LAW-0439.sha256) · [Fresh replay](../../archives/LAW-0439-clean.log) · [Agent B handoff](../../LAW-0439-handoff.md). Use Python 3.12 with [pinned packages](requirements.txt) and Lean with Mathlib v4.19.0. Run `bash verify.sh`, or `bash verify.sh --skip-lean` for separate proof verification. No random sampling. The archive contains the inputs in source and all numerical outputs. Repository links outside the study need the checkout.

**Next question.** Can a common, causal network yield a mass-independent ruler, a sweep clock and a calculable delay without letting one local event reset the whole network? Demand a prediction for eccentricity drift before any refit.
