# Experimental decision and a replacement prediction

## The inherited water test stops at the first gate

The [pressure and spin audit](water.md) and the [independent shear and circuit audit](motion.md) use measured material parameters. No measured four-field residual or calibrated compression-induced spin signal is available. With signed laboratory precession, equal pressure histories and an unchanging detection transfer, a strictly linear magnetic shift proportional to the **signed** holding field cancels. Retain the complex response at each of +1, −1, +0.1 and −0.1 T and the actual pressure, phase and acceleration at the voxel. The table gives stress-test scales, not confidence limits.

|Rival|Raw scale in µHz at 1 T|After the stated cuts, µHz|What could separate it|
|---|---:|---:|---|
|Relative water/TSP chemical shift|159 isothermal, −27.9 adiabatic|.00438 or −.00077|Odd in B, pressure phasor and temperature response. The sample is a proxy.|
|Water bulk susceptibility|2673|.0735 at worst phase|Odd in B. Reverse propagation and monitor reflections.|
|1% spatial strain spread|26.73 bulk, 1.59 isothermal relative|Width even in B, centroid conversion unknown|Map voxel weight, linewidth and both quadratures.|
|Dissolved oxygen density|−2.844|−.000078|Odd in B. Repeat with measured oxygen content and degassed control.|
|Surface vorticity|Up to 3.30 × 10⁸ equivalent in a moving frame|.03295 at the imposed leakage|Field-independent kinematic scale. No established entrainment coefficient.|
|Passive pressure-driven loop|.66403|.66403|Even in B. Reverse the separate transduction flux and use an in-situ field sensor.|

The .0735 value exceeds the .04 systematic budget only with enough in-phase leakage. A perfect traveling wave gives quadrature pressure, so this is a vulnerability rather than an observation. The passive pickup instead uses a **pressure difference**, already in phase with acceleration. It reproduces both free-wave amplitudes and the ideal shear null. This example is deliberately tuned to challenge field cuts alone. It does not pass an independently verified 0.94 fT field bound. No such qualification is given. A water wall drives a viscous layer about 5.33 µm thick. A bulk shear run cannot be interpreted as equal local motion.

At 64 independent complete pairs the previous 0.33 µHz cuts have size ≤.001866 against either zero or equal .664 µHz responses and power ≥.99462 under the proposed point, conditional on the Gaussian and bias assumptions. The tuned conventional pickup with zero bias and independent errors would pass with probability about .99862. A nuisance with identical means and noise gives identical likelihoods at any sample size. There is no useful uniform false-positive guarantee against that class. These are prospective probabilities per completed qualified campaign. Report attempts, clipping, silences, revoked records and all missing blocks. No qualifying sample, no physics decision. The earlier $120k scenario is not a recommendation to spend.

**Stop decision.** No later empirical gate passed. There is no species-data exclusion, optimal q, or costed discovery run here. [The independent mathematical falsification](quantum.md) also removes the motivation to infer a required static spin coefficient from the old sound shift.

## New restricted hypothesis and the fourth-mode prediction

[Forecast](supplement.md) follows the failed gate. Test **one internal compression coordinate** b converting strain to the spin-coupled phase. This extra assumption is stronger than passivity. Ordinary spectators that do not talk to b or θ can change the actuator load, but cannot alter the normalized response at prescribed motion. In the auxiliary model set $K_b=\rho s^2$, include a Rayleigh force $-\eta_b\dot b$ and no direct phase damping. For a clamped spatial mode of the finite slab use $q_n=n\pi/L$ and a drive increasing as $\exp(\xi_n t)$ up to t=0 with $\xi_n=s q_n$. Use a physical clock. The history is supplied, with no dependence on subsequent readout choices.

Substitute $\omega=i\xi_n$ into the two internal equations. For the longitudinal sine displacement and cosine θ amplitudes,

$$
 {\theta\over b}=-{\beta\over V+1},\qquad
 {b\over e}=\left[1+{\eta_b s q_n\over K_b}+
 {I s^2 q_n^2\over K_b}\left(W+1+{\beta^2 V\over V+1}\right)\right]^{-1}.
$$

A displacement amplitude u gives $e=q_nu$ and acceleration $\xi_n^2u$. Define signed gap in cycles/s with the known axial minus sign removed, and divide by $k_p |a|/(\pi c)$ using the local peak motion and calibrated sign. Because the spatial gradient supplies another q, the normalized gain is $G_n=[V/(V+1)] b/e$ for the locked coupling. The inverse is

$$
 P_n=1/G_n=A+B n+C n^2,\qquad
 \boxed{P_4=P_1-3P_2+3P_3}.
$$

The common normalization cancels in the equality. A is positive and B,C are nonnegative. For phase-speed testing separately retain the absolute intercept $1+1/V$. The rounded synthetic normalization A=1 is the large-V illustration. No fitted elastic d-mode parameters enter. A failure excludes the joint assumptions, including the quadratic dispersion, Ohmic b friction, calibrated source law and readout. It cannot alone distinguish an absent phase from hidden modes or an instrument error.

### Protocol for a feasibility study

1. Use a longitudinal resonator with mapped ends and an optical readout to verify the mode profile, boundary reflections and volume strain. A control platform with programmable actuators can test the protocol without providing evidence for a spin interaction. A genuine spin test requires a separately qualified proton-bearing solid or another host with measured transfer. The numerical examples use a hypothetical 0.10 m, 2000 m/s slab. They are not a prescription for water. Use spatially distributed forcing to impose the **measured** shape. A boundary drive alone need not generate it.
2. At each n measure the motion near a common off-node position such as L/5, with local acceleration normalized to the same peak. Map finite-voxel averaging separately for each mode. Hold out mode 4 including all signal labels. Measure the full force at each n, so that an unmodeled pole cannot be hidden by a clamping command. Repeat with the spatial profile mirrored, opposite launch phase, reversed electric leads and optical isolation. Map real magnetic fields in the same voxel and independently bound pressure leakage using both field polarities and both magnitudes. Repeat with a mechanically identical dummy and a nonproton monitor. Require a second independent determination of any signed spin response.
3. Prepare independent coherent spin ensembles before the history. Subtract the static baseline with matched drive-off runs. For an ideal history from the remote past, the accumulated spin phase at zero is $2\pi\Delta\nu_n(0)/\xi_n$. Read both quadratures and retain absolute phase calibration, duty, reset and work delivered. Compare 16 and 32 growth times and vary quiet spacing. A truncated exponential excites transients. Measure settling with independent pilot runs and require convergence inside budget. Initial spin coherence and known field phase are resources. Changing the stop time without recalibration changes the observation.
4. For each mode form 64 independent inverse-gain estimates only after verifying the signal is separated from zero. Weak signals and uncertain denominators require a joint likelihood with calibration covariance. Do not invert individual noise-dominated gaps. Require SD ≤.003 per block and absolute bias ≤.0001 per mean. The coefficient vector of the residual is (−1,3,−3,1). Thus SE ≤.0016771 and bias ≤.0008. Reject for absolute residual above **.00512008334**. The [calculation](forecast.log) gives size ≤.010 and conditional power ≥.99877 for a departure .011. With covariance Σ replace the variance by $w^T\Sigma w$. Any failed calibration or incomplete series suspends inference. The positivity checks are model diagnostics outside that single cut.
5. At a dimensionless gain $1/(1+.03n+.02n^2)$ the readings are 1.05, 1.14, 1.27 and **1.44**. The frozen parallel response has a difference −.015674, but its fitted curvature is already negative. It is not a successful calibration-matched rival. At 100 g the fourth ideal phase is only $1.15\times10^{-11}$ rad. Even a unit-contrast, uncorrelated projection-noise estimate requires about $1.73\times10^{27}$ independent spin interrogations per fourth-mode block for the stipulated precision. This counts spin interrogations, not independent laboratory shots. A repeatable coherent accumulation scheme would require a new protocol and decoherence budget. No funded natural experiment is justified by this calculation.

### Can the fourth mode prove uniqueness?

No. For $x=n^2$, add to the gain a small multiple of

$$
 H(x)={6x\prod_{k=1}^4(x-k^2)\over\prod_{j=1}^6(x+j)} .
$$

It vanishes through mode four and at zero, then gives $240/11687$ at five. Its partial fractions are signed cross-couplings. For example add six independent internal fields with positive kinetic energy, gradient speed s and potential proportional to $(x_j-e)^2$ with squared gap $2j (s q_1)^2$. On the growing path $x_j/e=j/(j+n^2)$. Read their gradients with signed weights equal to the partial fraction residues divided by j and the common calibration. Keep all six elastic channels in both rivals. Change only their weak spin readout, counting the reciprocal spin force. An adequate positive local spin cost stabilizes linear gradient couplings. This matches the prescribed-motion calibration and the unloaded mechanical spectrum, not necessarily the noise or spin self-response. It spends six couplings. [Exact fractions and finite-history convolution](forecast.py) check the zeros and the fifth difference. A fifth mode detects this specific construction. More importantly, a conjugate spin-source measurement and a bound on unobserved spectral weight test the assumed channel count independently.
