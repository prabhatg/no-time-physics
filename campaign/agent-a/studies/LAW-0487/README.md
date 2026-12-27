|Sector|Result and test that could fail|Time input|Spatial input|
|---|---|---|---|
|Gravity and relativity|No gravity law. Compare identical devices at two potentials using local rate calibration.|Supplied redshift and gap|Surveyed baseline|
|Cosmology and vacuum|No expansion law. Check whether an engineered change in the mode spectrum breaks phase matching.|Given preparation and bath|Mode graph|
|Time|A stochastic order or coherent sum can implement the gate. Test the first-hit distribution and loss ratio.|Local transitions, activation and rate scale|Two interaction labels|
|Distance|A three-site rival copies the port. Intervene on a single branch and remeasure its spectrum.|Input bandwidth|Given ports and access|
|QFT and waves|Test broadband opposite reflection phases with a finite fabricated load.|Carrier frequency|Designed continuum|
|Gauge forces|A central loop sign controls interference. Reverse a single edge on one chip.|Measured exchange rate|Plaquette connectivity|
|Particles, masses and weak interactions|No mass prediction. Compare a second carrier with a calibrated lifetime and test the survival law.|Supplied decay rate|Working doublet|
|Nuclear and strong|No strong-force law. Test the sign using spin-dependent neutron paths and reverse the guide field.|Flight calibration|Interferometer paths|
|Quantum measurement|Route and logical records differ. Measure the gate with a first-contact log and with deliberate logical leakage.|Terminal clicks, no deadline|Trusted probe isolation|
|Statistical mechanics|A fair jump controller spends 16 visits on average. Count jumps, erase the log and measure reset heat separately.|Race or dephasing rates|Memory and reservoirs|
|Dark matter|No new particle. Close the two-exit probability budget against invisible loss after independent readout calibration.|Loss and capture rates|Acceptance|
|Condensed matter, optics, fluids and plasmas|Rhombus and optical data challenge compulsory order marks. Check coherent cancellation in coupled acoustic or plasma modes before extrapolation.|Quench or drive clock|Hopping and waveguide geometry|

Every row allows a fundamental metric with identical records. Only the controlled finite model, measurement, wave transport and open-system analysis advance here. Other rows are proposed checks.

# LAW-0487 · Can the interaction choose the order?

**A controller can finish an entangling operation without deciding in advance which probe goes first, how many visits it needs or when to stop.** It can recognize the result of its own interactions. This establishes a way to dispense with a timed switching program. The starting condition, allowed moves, recognition rule and physical means of registering completion are still inputs.

[Agent B and literature](prior.md) · [Protocol](gate.md) · [Proof](model.md) · [Exit statistics](exit.md) · [Experiments](data.md) · [Replay](replay.md)

![Either move is available at each site. Weak monitoring increases the limiting time to completion in the lossless controller.](order.svg)

## The mechanism

Give the two probes a shared quantum carrier. A flips it conditionally and B changes its sign conditionally. Their order matters only when both probes are on. Two bits record whether A and B have each acted an even or odd number of times. A third toggles when A acts after an odd number of B visits. Fire the output when the first two bits return to zero and the third is one.

The shortest successful histories are ABAB and BABA. An arbitrary number of reversals can intervene. **Every successful history produces the same controlled sign and restores the carrier.** A random walk with fully recorded steps succeeds after 16 visits on average. Only one eighth finish in four. The finite controller returns to its idle state by emitting a herald. Returning the entire apparatus including that herald to its starting state would erase the evidence of success.

## What survived review

|Challenge|Decision|
|---|---|
|[Agent B #1035](https://github.com/prabhatg/no-time-physics/pull/1035) asks for a universal entanglement penalty for remembering order.|Refuted. Even a perfect route record can coexist with maximal entanglement. Information about logical inputs does bound the witness. The two kinds of information are physically different.|
|[Independent mathematical audit](math-audit.md) checks whether the output requires this history.|A stationary one-port device gives the gate at resonance. An engineered passive continuum gives exact matching over bands. A different device with joint probe access copies the spectrum.|
|[Independent physical audit](physical-audit.md) asks what real data identify.|At one swap a readable parity or winding tag predicts about .499 or .471 on the π chip, where the paper reports less than .05. Photonic order interference independently disfavors compulsory labeling. Neither experiment demonstrates this complete controller.|
|Loss, backtracking and timing|The odd-return rule survives scalar path errors. Loss can still destroy useful yield. Tiny monitoring populates long-lived modes and can sharply increase mean completion time.|

**Testable prediction.** Compare the fraction leaving by the loss port with and without weak position monitoring. At the specified extraction rate and equal weak monitoring and loss, the ratio approaches **49/40**. Finite rates of .01 give 1.21747. This uses two output counts without timing individual launches. It is a new experiment proposal within standard quantum mechanics. No data for the complete test were found.

**Emergence ledger.** With recorded jumps the order of actual labels is stochastic and generated locally from the supplied transitions. The primitive notion of a next event remains. With coherent propagation no unique visit sequence is inferred. The irreversible arrow needs activation and a record channel. Rate in physical units uses J and ℏ. Absolute time scale is invisible under reciprocal time and energy rescaling. Distance uses a supplied graph or propagation calibration. Internal phase is an angle modulo one turn. Spatial angle and dimension remain unspecified. Neither a universal speed nor a gravitational coupling follows.

**Dimensionless inputs.** The simplest stochastic rule fixes one branch probability (1/2 by exchange symmetry). It assumes two gates, algebra and target state. Per-hop survival is an extra calibration if released. The coherent tagged design uses equal edge strengths and three rate ratios r, d and l. The prospective comparison selects r at the calculated optimum and d/l equal to one. The scattering alternative separately fixes one wide-band coupling ratio or a whole load function. The two measured chips each supply three independent normalized hopping magnitudes plus a flux sign. Four principal conditional outputs are eight recognition states, mean 16 visits, optimum rate √5 and limiting loss ratio 49/40. **Zero unconditional physical constants.**

**Recommended LAW-0488.** Can a conservation law or a material selection rule make only odd closed histories capable of emission? Remove the explicit parity register and engineered success projector. Demand an independent forbidden-line bound and matched control on the same apparatus. A disguised parity memory must count as a supplied resource. Manuscript held.
