# Pump a clock or a light path and look for a later change

[Independent analytic calculation](thermal419.md) · [Independent physical audit](physical419.md) · [Direct Fourier check and power](causal.py) · [Results](causal.log)

## Dynamics and a fair competitor

Begin with the LAW-0418 running mean. A probe stores independent tensor marks since preparation. The accumulated phase weights a mark arriving at fractional age u by $w(u)=-\log u$. A scalar clock reads one third of the trace. Light projects along its direction. In the old model these are passive readings. **A passive running mean supplies no reciprocal force.** To ask what an energy-sensitive extension would cost, postulate a reciprocal interaction in the instrument's vicinity.

Use modes with free Hamiltonian $\sum_j\hbar\Omega_j b_j^\dagger b_j$. Couple a controlled probe occupation n to $i\hbar n\sum_j[\dot\alpha_j(t)b_j^\dagger-\dot\alpha_j^*(t)b_j]$ in the interaction picture. Here the dot denotes a prescribed drive with freely evolved mode phases included. Its integrated action displaces the bath by nα up to a known self phase. Number is conserved. A witness superposition samples a displacement β conditional on its own occupation. The Weyl relation gives the pump-on phase relative to pump-off, in our chosen quadrature,

$$
 R=2\,\mathrm{Im}\sum_j\alpha_j^*\beta_j,\quad
 V_\beta=\sum_j|\beta_j|^2\coth(\hbar\Omega_j/2k_B\Theta),
 \qquad {\cal V}=\exp(-V_\beta/2).
$$

The response is per pump quantum. The clock and optical carriers are supplied. The thermal symmetric covariance of equal waveforms is obtained by replacing $|\beta|^2$ with $\mathrm{Re}(\alpha^*\beta)$. Define $K_{ab}=A t_P T\omega_a\omega_b Q_{ab}$, with $Q_{oo}=1/5$ and $Q_{cc}=Q_{oc}=1/9$ for the scalar and one fixed light axis. Set the positive-frequency symmetric measure to $K_{ab}|B(x)|^2 dx/\pi$ for matched windows before time shifting, where x=ΩT. This is an explicit **Gaussian completion of the second moments**. It does not reproduce the discrete trit law beyond those moments. A response may also arise from ordinary radiation pressure, feedback or another driven field. A classical preloaded trace insensitive to the pump gives zero response. A fundamental spacetime with the same driven oscillators gives all the above phases, work and heat, including control resources.

For split p use the through waveform w and the signed waveform

$$
 d_p(u)=\begin{cases}-\log p&0<u<p,\\
 \log[(u-p)/(u(1-p))]&p<u<1.\end{cases}
$$

Convolve each with a unit-area box of width .05 in gate units. B is the Fourier transform of the resulting weight. The registered gate must cover the full support. This smooths the high frequencies enough to make the mode work finite. An unsmoothed logarithmic drive extended indefinitely in frequency requires infinite work. Varying the ultraviolet completion is a physical change. A hard angular cutoff at x=8 even reverses the vacuum split sign.

## Locked geometry and observations

The witness starts at twice the duration T of the pump gate, so the compact pulses have no common time support. For white symmetric noise the covariance at this delay is exactly zero. The conditional response has the following values, each normalized to its K. The two methods in [thermal419.py](thermal419.py) and [causal.py](causal.py) agree in vacuum. T=1 km/c gives θ=1 for a bath near 2.29 μK.

|θ = kB Θ T/ℏ|Through|Midpoint contrast|
|---:|---:|---:|
|0|+.32673713|−.002719595|
|1|+.01210036|−.001516557|
|10|+1.492×10⁻¹⁶|−2.767×10⁻¹⁷|

The sign changes because the split has zero integral and one sign change before smoothing. The [Laplace argument](thermal419.md) works at every interior restart and every strictly separated delay for the specified spectrum. A high temperature can suppress both responses. This is a conditional response signature, not a general implication of clock noise.

**Temporal channel.** Drive a first group of atoms with controlled excitation. Compare a later full Ramsey interval with its two shorter consecutive counterparts in independent ensembles. Exchange source and witness species. Restore the oscillator to its reference state or include the entire pulse history in the estimator. Synchronized gates are supplied. An excited atom and an atomic phase reference require separately calibrated preparation.

**Distance channel.** Drive collinear copies of a 1064 nm optical link through a surveyed A–B–C baseline. Compare one uninterrupted pulse with two physically fresh but phase-compatible launches covering the same intervals. Use retarded pairing of the two relay beats and an untapped through mode. Calibrate delay, dispersion and mirror motion independently. A shorter specimen with extra relay latency ΔL/c can mimic a longer specimen in phase time. Report carrier phase, envelope, two-color group delay and an independent displacement reference. The scalar channel requires an individual optical projection. Subtracting orthogonal arms erases its cross response.

**Joint intervention.** Randomly switch the pump between real preparations before the witness arrives. In the through case compare with a matched dummy deposit outside the coupling. For restart compare the applied through and short-pair source histories. Read the same contrast later. At linear order this forms the difference of two drives and two readouts. Computing a contrast from stored measurements with the source unchanged would not perform the intervention. An optical splitter might retain the memory. Compare with absorption and regeneration. Survey the actual state preparations and measure the relay's work. A controller that programs the logarithmic force must know the stop time. Randomly changing that stop after launch separates retrospective integration from actual drive shaping. The original running mean does not by itself implement the prescribed force.

Preassign one real quadrature at delay 2T. Use random tags and blinded injections of a null, a known reciprocal drive and an ordinary delayed classical force. Reverse phase and exchange sources. Characterize dummy loads, shared laser phase, recoil, thermal lag, electronic leakage, retarded timing errors and previous-pulse response. Include no-clicks, failed preparations, revocations and dropped triggers in issued counts. Require documented gain, residual bias below 10% of target and setting-independent acceptance. If an injected signal fails or backgrounds can explain the result, stop interpretation. No real device has passed these tests here.

## Cost and feasibility

Use A=2.31760123×10⁻⁷ as a scale example from 0418, **not a bound on a spatially local bath**. At this amplitude, the vacuum through and split displacement work for one optical pump quantum are about 1.095×10⁻⁵³ and 7.25×10⁻⁵⁴ J. These refer to physically applied waveforms. Comparing two positive-energy branches experimentally measures their difference of energies, which generally differs from the energy of their difference. Measure each displacement with mode tomography, including the cross term, before applying the [single-delay work test](cost.md).

For a pump containing N identical photons coherent in their action on the same modes, the phase scales as N and the mode energy as the second moment of photon number. At N=1.787×10¹⁴, the ideal split signed-drive energy would be about 2.32×10⁻²⁵ J. The optical pulse itself carries 3.34×10⁻⁵ J. Equalizing those energies to isolate a residual calorimetrically is extraordinarily demanding. Measuring a phase before and after the pulse avoids claiming that the stored work was lost. A closed sequence of displacements α, β, −α, −β returns a harmonic mode to its original state yet can leave a measurable controlled phase. This directly challenges any claim of irreversible heat inferred from phase alone.

The [design log](causal.log) assumes 10 W equivalent for T, concentrated in .05T at 200 W, 10⁵ independent atoms per group at 429 THz, ideal quadrature readout and independent pairs. For per-setting phase variance m and predicted difference Δ use $2m(z_{.95}+z_{.90})^2/\Delta^2$ accepted pairs at one-sided size .05 for .90 power. For both filters budget four optical samples or three atomic groups, even for the through control. The following are idealized independent-shot lower resource estimates for this specific readout, not universal quantum limits.

|Pump → witness|Through phase|Split phase|Split pairs needed|
|---|---:|---:|---:|
|Light → atom|+1.290×10⁻¹² rad|−1.074×10⁻¹⁴ rad|4.46×10²⁴|
|Light → light|+1.525×10⁻¹² rad|−1.269×10⁻¹⁴ rad|5.95×10¹⁴|

Even at 8T per pair the optical split estimate is about 503 years. The through optical estimate alone is about 13 days, but lacks the cancellation and the sign reversal. The [full-width pulse audit](physical419.md) gets different numbers because it models a different launch window. Optical forces vastly exceed the target unless canceled. GQuEST-style counting can help with bright-beam shot noise but pure intensity loses the sign. A calibrated reference displacement and a phase flip are needed. A tower or height-separated clock pair should also check [causal support](locality.md) after conventional redshift and signal-delay corrections.

## A practical first experiment with a known mediator

Use a trapped oscillator as an **analog validation**, not a gravity experiment. [Sequential displacement measurements](https://arxiv.org/abs/1709.10469) and [spin-bath phase readout](https://arxiv.org/abs/2303.02233) give experimental precedents. Prepare mean occupation .1. Apply a calibrated displacement of magnitude .5. Apply a conditional witness displacement of magnitude .5 at a random quarter or three-quarter oscillator period. The real displacement overlap is zero. The signed phase is ±.5 rad. The first displacement raises the energy by .25 phonon on average. Read out immediately on separate trials with sideband thermometry. An inverse pulse before thermalization should recover the original occupation. Also run pump-off, reversed drive and a dephased classical feedback control.

With independently established contrast .9, the probability of a sign-corrected positive Ramsey result per **accepted** trial is $[1+.9\exp(-.15)\sin(.5)]/2=.6856904$. Under a no-response fair-bit null, 38 or more successes among 62 accepted shots have size .04898 and power .91295. With independent 80% acceptance expect 77.5 issued shots, including 15.5 missing on average. The forecast per issued shot is .54855 correct, .25145 incorrect, .20 unavailable, with zero revocations assumed. These counts exclude calibration, thermometry and nuisance runs. A hypothetical 43 successes would give fixed/null BF 116.7 and fixed/uniform-probability BF 6.83. **No such data were collected.** At one setting only the product of visibility and sine response is identified. A calibrated mediator can fake this result by design. The useful test is whether response, stored work and reversible return agree on the same instrument.
