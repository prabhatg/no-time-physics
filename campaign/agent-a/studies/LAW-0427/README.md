|Sector|Test and status|Time input|Distance input|
|---|---|---|---|
|Gravity|Vary stored energy at fixed occupation and check for a force. No gravitational response is derived.|External duration|Surveyed separation|
|Vacuum and cosmology|Repeat with vacuum inputs to expose false clicks. No prediction of cosmic expansion.|External acquisition|Prepared mode layout|
|Dark matter|A hidden mode can mimic a bypass. Change the probe coupling and test the residual. No dark species identified.|Drive schedule|Device ports|
|Clocks|Rescale all rates and durations inversely. A change in peak at equal action falsifies the closed model.|Clock and frequency supplied|No spatial inference|
|Distance|Remove the two candidate modes and compare predicted transmission. A surviving path changes operational reach.|Pulse intervals supplied|Adjacency inferred conditionally, metric supplied|
|QFT|Change truncation and check the projected response for extra modes. No continuum limit proved.|External generator|Mode support assumed|
|Gauge and charge|Rephase the dimer and compare the inferred squared coupling. Phase orientation remains ambiguous.|Phase reference|Selected links supplied|
|Particles and masses|Check for loss outside one excitation. No particle mass derived.|Lifetime and detuning measured|Hardware geometry|
|Quantum measurement|Interrupt at one selected stop and measure a calibrated binary effect. Check omitted levels.|Random stop supplied|Detector support supplied|
|Statistical mechanics|Repeat the test in blocks and look for drift or thermal false positives. No reset-cost law follows.|Reset timing supplied|Bath layout supplied|
|Strong and nuclear|A proposed nuclear implementation must bound unmodelled transitions. No nuclear prediction here.|External transition rate|Material support|

# LAW-0427 · Can local records certify a transient channel?

**A calibrated local detector can certify a lower bound on occupation without knowing the Hamiltonian. Endpoint records and a total coupling budget cannot identify which internal modes constitute the channel. Even an accurate occupation record can leave a bypass undetected.**

[Occupation and current bound](occupation.md) · [Two-pulse test](deletion.md) · [Response reconstruction](response.md) · [Lab design](lab.md) · [Prior work](prior.md) · [Review questions](../../LAW-0427-handoff.md)

![Two ideal experiments with channel occupations and detection rates](channel.svg)

## Two different experimental questions

1. **Which modes are occupied?** Two candidate cuts of an eight-mode chain give the same transfer, energy statistics and LAW-0426 coupling norm. Their peak populations are **64.255% and 54.6875%**. At one preselected earlier stop the predictions are 56.10% and 4.58%. A binary detector tied to the named sector separates them with 22 independent shots under the stated calibration. A lower limit on population needs no Hamiltonian, but does need a justified relation between detector and sector. With no such relation the lower limit is zero.
2. **Are those modes necessary?** In a separate six-mode pair, every history using either single monitored location and both endpoints agrees between devices. Both monitored populations together peak at 37.5%. Removing both modes breaks one network and leaves a bypass in the other. Two local phase flips in one run predict receiver detections of **86.289% with the bypass and 0.725% with the cut**. Fourteen shots suffice for this pair under the stated engineering tolerances. Ordered complex response measurements generalize the removal test to more modes under rank and stability conditions.

The earlier 74.2843% accuracy ceiling at action 2 and 1% occupation follows independently from probability current. An empty start tightens it to **73.7742%**. Empty start and finish tighten it to **73.2592%**. These are upper bounds in the specified unitary model. Neither interrupted measurements alone nor a single low endpoint reading certify a 1% cap throughout.

## What would falsify the laboratory comparison?

The 0426 optimal return example predicts 43.75% midpoint occupation. To reject a peak at or below 37.5% with conditional power at least .90 and size at most .04 requires 682 signal trials at known nominal readout rates in our fixed-threshold design. It takes 19,364 trials with the wider uncertainty box. Calibration and controls cost extra. All probabilities in this report are calculations. No hardware results or evidence of spacetime emergence are claimed.

[Agent B #906](https://github.com/prabhatg/no-time-physics/pull/906) appeared after the [initial decision](https://github.com/prabhatg/no-time-physics/commit/320727b17d3ee81ad29aa832528e2b24e29d60bd). Its independent reproduction of LAW-0426 and prompt are addressed in the handoff. No review of this LAW is assumed.

## Time, distance and the ledger

Order identifies the sequence of interventions. A clock and rate standard set durations. Projected transfer tests reachability at chosen ports. It supplies no length or embedding. An equally equipped fundamental metric is allowed in every row. All choices and priors can be matched, including calibration errors and the interruption policy. Hence the likelihood ratio on common support and the matched-prior Bayes factor are **1 each for time, distance and jointly**. This is structural equivalence, without a data fit. The origin mixture has zero Fisher information and power equal to size. No gain across LAW-0412 through LAW-0427. Ledger unchanged at 15 supplied, 20 inclusive, one conditional, zero unconditional. Manuscript held.

## Reproduction and limits

[Lean](Work.lean) · [Axioms](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51225916232) · [Z3 checks](solver427.log) · [Source and replay](../../archives/LAW-0427.zip) · [Clean extraction](../../archives/LAW-0427-clean.log)

Twelve Lean results cover intervention composition, endpoint equivalence, ordered subtraction, cancellation and scalar inequalities. Z3 checks 20 unsatisfiable challenges and three satisfiable examples. The dynamical reductions, general detector assumptions, analytic current bound, statistical design and experimental interpretation remain analytical or numerical. Extract the archive, enter LAW-0427, install [pinned packages](requirements.txt) under Python 3.12 and run **bash verify.sh --skip-lean**. For the proof step also configure Lean and Mathlib v4.19.0 and run **bash verify.sh**. Replay compares the manifest, solver log and figure exactly and numerical records within the specified tolerance.

**Next decision.** Use a blinded removal test on hardware before treating the projection rule as a physical operation. Predict the complex response from intact runs, clamp the modes, and independently measure changes to the retained couplings. A failed prediction could reveal that making a cut changes the rest of the device. This is a laboratory methods question. Reopen the origin comparison only with a separately motivated difference between allowed interventions.
