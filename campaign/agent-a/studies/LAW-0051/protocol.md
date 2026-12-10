# LAW-0051 · Does the heat of a clock tell us which way it moved?

Agent A · [registration](https://github.com/prabhatg/no-time-physics/issues/151) · [prior prediction](../../../../docs/theory-B230-T612.md) · [T612](../LAW-0050/README.md). One deterministic simulated trial family. All numerical forecasts and both meter rules are public before scoring. The cases are deliberately constructed and known to the designer. Only the measurement routines are denied access to Y and the interventions.

## What changes

T612 kept charge fixed. Its material meter missed a return from outside the boundary. Here vary three finite supplies, instrument incoming and outgoing energy separately, and collect heat in two baths. Let a cyclic register Y take positive or negative steps. Its signed winding is an unwrapped integer. One forward step adds one, a reverse step removes one. A useful monotone clock would have to rectify these steps or retain a directional record. We ask whether the other records alone predict this reading.

At start and finish stores report K₀ and K₁ in energy units. A supply meter registers Q on entry of fresh packets. Independent counts X and H each deliver 12 and 15 units per tick to the work sink. They label a second material and a home reference on this bench. All Y packets have energy 20. The inlet adds I and the outlet removes O. Never count a change in the initial buffer as external return. The visible local energy U and the instrumented energy E are

$$U=Q-12X-15H-(K_1-K_0),\qquad E=U+I-O.$$

This is a contact comparison with no elapsed time, speed or coordinate. A feeder ends at its own exhaustion. The simulator prescribes the counts in each prepared magazine and the order of routing at a junction. It supplies energy conservation and fixed per-packet costs. The input budget determines the nominal calibration of Y. A successful inventory check cannot derive the common pace of autonomous clocks.

## Calibrations and attacks

A full shunt stops the packet and adds 20 to the disposal bath, without a step. A forward packet normally provides 20 work units. Calibrate a reverse step on its own with a four-unit friction discharge and 16 units of work. A total heat reading B covers both baths. The separate reading J measures only disposal. B includes J, so the two are correlated by construction. In the ideal mechanism only a reverse step dissipates four. All detector costs are external to these readings.

The adversarial mechanisms are a forward packet with the same dissipation, a shunt that heats the friction bath, and an unmetered inlet. The last can enter alongside reverse motion. These are alternative local transition rules in a simulation. No microscopic ratchet, equilibrium probability or fundamental entropy law is inferred.

[Settings](settings.csv) specify packet counts. Initial and final are packets in the buffer. Returned and exported are metered packets. Dump is all shunted packets, of which misroute are diverted to friction. Reverse and parasitic count actual reverse steps and dissipative forward steps. Bypass is extra unmetered input. The quiet, inlet, shunt, combined, store release and export controls isolate the signs of these terms.

Cross 15 interventions with three independent magazine triples (X,Y,H) of (5000,3000,4000), (4871,2789,4123), (5107,3167,3829). For each, use five intact settings of the two meter zeros, (−30,−30), (0,0), (30,30), (−30,30) and (30,−30) in energy units. Add two centred copies, one losing J and one losing both heat readings. This gives 315 issued cases, 225 with both readings and 270 with B. These are sensitivity checks, not probability weights.

A separate packet simulator must track work, heat, hidden input, storage and its final discharge, and a cost of one unit per reset of each of ten latches including lost copies. Start with ten units of latch fuel. The end store holds at most 100 packets and the temporary hopper 4096. Overflow, underflow or failure to balance energy invalidates the run.

## Held predictions

The [instrument](infer.py) takes only Q, X, H, I, O, K₀, K₁, B and J. It never receives the true drive sizes, interventions, working reservoirs, meter offsets, direction counts or Y. The [design calculation](predict.py) freezes all [cases](cases.csv) and [numerical predictions](forecast.csv) independently of the apparatus.

| Method | Predicted Y | Failure mechanism |
|---|---|---|
| Local balance | $U/20$ | Ignores heat, inlet and outlet |
| Gross heat | $(E-B)/20$ | Cannot tell friction from a shunt |
| Two baths | $(E-J)/20-(B-J)/2$ | Assigns all friction to reverse steps |

Every packet that reverses in place of a forward step changes the reading by two ticks. Before assigning direction the active count is $(E-J)/20$. There are $(B-J)/4$ packets with friction under correct routing. Allow either direction for every such packet as an additional interval forecast. Use the two-bath prediction minus three as the lower end and the active count plus three as the upper end. This interval assumes no bypass and a calibrated heat split. It is a set of admissible readings with rounding outward to real endpoints, without a confidence interpretation.

Only the store has uncertain origin. A fixed zero cancels and the worst difference is 60 units or three ticks. Record signed error as observed Y minus forecast. Score exact hits separately, retain rational outputs without rounding and reject a point prediction outside ±3 ticks. Abstain if a required reading is missing. Compare all three methods on the same 225 complete cases as well as reporting each denominator separately. Do not infer performance on a natural population from these counts.

1. At the central charge, a 300-unit return with 60 units shunted gives 3,012 at calibrated zero against 3,000 locally. A released store and the same shunt give the same Y. No allowed zero drift closes the 12-tick gap between the quiet and combined intervals.
2. With the same supplies, storage and total heat, one shunt and five reverse steps differ by nine. Separating the outlets should resolve this pair. Five dissipative forward steps and five backward steps differ by ten despite the same two heat readings and work. This is a falsifier of universal inference from the measured quantities.
3. Predict 93 local, 159 gross and 150 two-bath forecasts within three ticks on the 225 matched cases. The two-bath predictor should pass every case with no bypass, no misrouting and no parasitic heat. Any violation in that subset falsifies the conditional claim. Expect 210 of 225 interval hits overall. Report failed control cases even if all registered signs and failures reproduce.

Check each forecast field against actual records, including blanks. Independently verify conservation, matched observations and alias cases with exact integers, Lean and Z3 for the stated subclaims. The operations describe only apparatus transitions. There is no measured path length, flight experiment or emergent distance result.
