# LAW-0088 · What information does an elapsed-time input supply?

Issue #251 after #249 and the mission revision #250. Synthetic mechanism test. Freeze this text, fixtures, records and predictions before direct propagation. No sealed or laboratory data. Preserve both ambiguities even when a richer rule succeeds.

## A. Is the internal two-state assumption dispensable?

Use the spatial triad of LAW-0087 with the same two sets of angles and gaps g=1,2. A balanced reference arm never touches the material. In the other arm each letter j contributes exp(−i g θⱼ Pⱼ). Use row order and adjoints for lowercase. Read F=(p₁−p₋₁)−i(pᵢ−p₋ᵢ) from plus probabilities p_z=(1+Re zF)/2 after local empty normalization. Internal signal starts maximally mixed. Extend it by one persistent local qubit M initially |0>. Compare P=(X⊗X,Y⊗X,Z⊗I) with (X⊗X,Y⊗X,Z⊗Z). No updates between contacts. Each P is a Hermitian involution with balanced spectrum. Both can be read as fixed contact unitaries or timed pulses with the stated integrated action. Neither uses route-specific switches.

Freeze every empty, single, AB AC BC ABC ABab, Aa Bb Cc and AA BB CC reading. Predict equality for the pure memory, mismatch on ABC for maximally mixed M, agreement on BAba and a split >0.02 on ACac and BCbc for both gaps and both fixtures. Predict ACac contrast 1−2 sin²(g θA) sin²(g θC) versus 1. Also withhold ACbacB. Forecast via Pauli products, evaluate independently by full two-arm matrices. Include a constant 1 baseline and wrong orientation (invert all three generators). Separately challenge the ABC value by changing the basis on a remote purifier. No additional material state selected by the forecaster from the paired calibration. Score the two competing hypotheses on each possible device.

## B. Does inserting a duration explain more than two phase records?

Use A then a local gap then a, fresh M=0. In the gap turn on H=ℏ h |1><1| for M only, h=1/2 or 9/2 in benchmark frequency units. Both arms see it. Independently prepared balanced qubits W,V see gaps ℏ and 3ℏ/2 in the same units over the same local window. Their signed phase means at fixed dimensionless duration t are exp(−it), exp(−3it/2). Timed benchmark supplies t, setup, gap ratios, common switch, standard quantum probability and no interaction among probes. A relational account takes only local outcome probabilities and known gap ratios, with no tick labels, durations or latent mixture law. It still assumes shared preparation classes and phase axes. No autonomous origin of these inputs is claimed.

Use the coupled preparation in A with gap-one first fixture. Predict F = 1−p+p E[x^n], x=exp(−it/2), p=sin²θA, n=1 or 9. Compare the following fixed rules for the n=1 target on every row.
* Ignore the gap and return 1.
* Use separately averaged V times conjugate W.
* Use E[V conjugate W] from four signed coincidence settings on independently measured witnesses on the same launch. Reconstruct the imaginary parts with minus signs. Supply no joint target observations.
* Timed evolution with the full externally assigned distribution. Also compare a timed rule restricted to the same coincidence records through its moment identity.
* Timed rival n=9. It fits the quarter-turn pilots t=kπ/2, k=0,1,2,3. Challenge at t=(2k+1)π/4, k=0..7. Expect rival error >0.02 on all eight. The phase ratios are hypotheses, not fitted measurements.

Add two fresh mixtures on t=2πk/3, k=0..5 with weights proportional to 3±2cos(πk/3). Predict indistinguishable separate W,V counts in expectation, held fringe separation >0.02 and exact recovery by coincidences only if the two records share the same launch. Break pairing by independently resampling each marginal as a negative control. For a challenge beyond the n=1 law test whether n=9 is identifiable from these ports in general. Use uniform x on ninth roots and the same ensemble rotated by π/9. Expect identical witness pairs but opposite ninth moments. Score both physical laws on all rows.

## Gates and scope

Exact ensemble equality tolerance 1e−10. Require complex error ≤0.01 per successful target, preserve all failures and port probabilities. Finite-count design separately uses N=2^24 independent ±1 pairs per setting. Accept a joint n=1 forecast when the distribution-free complex error radius from Hoeffding and a union over all 64 correlation means at 99% total coverage is ≤0.01. Simulate one multinomial draw per setting with NumPy default_rng seed 8801 in listed order, no selection, report every error. Conditional coverage excludes model error. Verify controls, normalization and precision by independent algebra. Record energy exchange and preparation entropy. No hidden trajectory data supplied to the record-only predictors. No geometry recovered. No claim about cosmological clocks.
