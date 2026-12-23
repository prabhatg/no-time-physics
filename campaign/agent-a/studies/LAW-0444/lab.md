# Three experiments and one missed prediction

[Protocol](gate.md) · [Equations](theory.md) · [Simulation](dynamics.py) · [Raw cases](loops.csv) · [Scores](dynamics.log) · [Exploratory reversal](follow.log)

## 1. Is schedule order measurable?

On a three-cell programmable board with two independent routes and local stores implement [the reversible permutation](theory.md). Use one unique ID per injected carrier, fixed initial contents, and record each output against its cell and depth. A separate controller permutes service order without exposing execution time to the receiver. First verify the same valid records for the 216 orders, and verify that reversing two overlapping swaps moves a tag from destination two to destination one. Repeat with a randomized external clock period and launch spacing. Reject missing or duplicated IDs. Reordered launches that change the causal inputs are different experiments.

For a noisy prospective version, compare two hypotheses for a mismatch at a prepared witness pair of schedules, probability at most .02 or at least .98. Classify on two or more mismatches in three independent reset trials. Each conditional tail is at most .001184. Require at least .995 joint completion, no decision for incomplete campaigns and no replacements. Lower power is .9938. These thresholds need separate pilot data. They do not test all possible reorderings in a larger unknown machine. With an available controller and analyzer, budget $30–150 in additional parts and one to two engineering days. A detected mismatch could also be an undisclosed causal edge.

## 2. Can an interaction reveal two speeds?

Choose two fields on a periodic ring of circumference $2\pi$, dimensionless coordinate θ, unit kinetic coefficients, $C=\operatorname{diag}(a,b)$ and
$$V=\tfrac12(16x^2+25y^2+\lambda x^2 y^2).$$
Set momenta zero, $x=u+r\cos\theta$, $y=v+\epsilon r\sin\theta$, $\epsilon=\pm1$. With J defined in [the theory note](theory.md),
$$
\dot J=-\oint(aV_x\,dx+bV_y\,dy)
=(a-b)\int_{\rm oriented\ disk} V_{xy}\,dx\,dy
=2\pi\epsilon\lambda(a-b)uvr^2 .
$$
The gradient part is a boundary term. The sign tests the orientation of a loop **in field space**. A centered test alone can miss the interaction. With λ=1, $r=1/2$, $u=\pm1$ and $v=1/2$, take the slope divided by $2\pi\lambda|uv|r^2$. The two candidate squared stiffnesses are (1,1) and (1,16/25). The responses are zero and ±0.36. Use v=0 as an unnormalized null. The two masses enter the dynamics yet cancel from this slope.

**Finite realization.** Use spacing $h=2\pi/N$, unit kinetic term per volume, forward bond gradients in the energy and the centered difference in $J_h=h\sum_i p_i^TC(q_{i+1}-q_{i-1})/(2h)$. The spring Laplacian times the difference integrates to zero by symmetry. For a fundamental sinusoid the centered derivative is reduced by $\sin h/h$. Divide that factor out once. Compute the two-sided initial slope with time displacement $10^{-4}$ and integrate both signs with DOP853, relative tolerance $2\times10^{-12}$, absolute $2\times10^{-14}$. The independent continuum comparator integrates the line around the profile directly. No score uses derivatives read directly from the numerical right-hand side.

All 64 simple profiles across N=8,16,32,64 meet the $10^{-5}$ absolute budget and the relative energy change stays below $10^{-11}$. There are no missing or repeated cases. These are deterministic checks, not 64 independent experiments.

![Signed response and finite-spacing failure](trace.svg)

### A waveform withheld from calibration

At N=32 add $d\sin(2\theta)$ to x with d=0.2 and keep positive orientation, u=1 and v=1/2. **Both predictions fail.** Equal speed should give zero but gives −0.00384294. Unequal speed should give 0.432 but gives 0.42815699. The discrepancy is about 384 times the absolute budget.

The continuum integral is $(a-b)(\epsilon+d/(2v))$ for this positive u,v setup. Only the second harmonic in the differentiated x receives an extra factor $\cos h$ after calibration. Its contribution before the extra factor is $ad/(2v)$. Thus the excess is $ad(\cos h-1)/(2v)$, independent of orientation. This explanation does not turn the original failed test into a pass.

|Sites|16|32|64|128|256|
|---|---:|---:|---:|---:|---:|
|Absolute equal-speed residual, half time step|.01522409|.00384294|.00096305|.00024091|.00006024|

[Exploratory additional check](follow.py). Reverse y's sine but hold x's distortion fixed. Taking the half difference recovers 0 and 0.36 within $10^{-5}$ on all six new comparisons. A shape that generates an odd distortion can defeat this fix. No exact lattice symmetry follows.

### Physical implementation

Use two arrays of coupled oscillators in a programmable analog or mixed-signal implementation. The $100–500 incremental estimate assumes available converters and scope. Allow two to five working days. Independently calibrate the springs with weak waves, the conversion term with static forces, the sign and multiplication gains with a separate drive, and time with an external reference. Program the interaction and measure local positions and velocities. Do not program the predicted J as an output. Use two mirror preparations for the ±time readout where backward integration is unavailable, exploiting time reversal only after checking loss. Compare several short positive-time points to estimate the slope and bound bias independently. Count preparation work, switch transients, residual momentum, gain drift, clipping, heat and energy carried by the supports. One can set a model time unit to one second so the short interval is 100 μs. Raw independent velocity offsets are amplified by differentiation. Pilot bias and noise with the same sample schedule.

For the **undistorted** positive orientation and u=1, v=1/2, average 16 independently prepared blocks of one hidden network. Classify above .18 as split. Conditional Gaussian SD ≤.20 per block and absolute bias ≤.03 imply a worst tail $\Phi(-3)=.001350$ in either direction. Conditional Fisher information for a common mean is at least 400. Require at least .998 joint completion to keep unconditional power ≥.99665. Count every missing, compromised or revoked preparation and allow no replacements. Failed validation means no discrimination claim. The calibration channels could already see unequal speeds. The purpose of this test is independent transfer to a nonlinear observable and detection of a spurious finite-spacing signal.

## 3. Pump challenge

Test the derivative rival with identical homogeneous and static calibrations, then apply a homogeneous rolling pump. Measure differential transit on equal paths before its edges arrive. At the selected $\kappa U^2=0.36$, expect a relative delay of 25% for the transverse field. Compare pump blocked, reversed and half strength, at which the forecast becomes $1/\sqrt{0.91}-1$. For a pilot with the same 16 blocks, SD ≤.14, bias ≤.02 in fractional delay, cut at .125 and .998 completeness give the same worst-case three-sigma tail. This is an exploratory target for a programmed extension, with no identified natural medium or validated component cost. No benchtop result here would establish gravity or the origin of space.
