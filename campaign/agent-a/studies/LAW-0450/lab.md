# What an experiment could settle

## 1. Test the recoil relation in a quantum simulator

**Question.** Does the conjugate field momentum act at the occupied site or through a neighborhood average? The two operators give identical static energy surfaces, static force at leading order, and uniform phase-pulse response. A finite wave vector distinguishes them. The test is feasible as an analogue on a platform that can control both a motional mode and an internal doublet. It does not observe a graviton.

Use a common frequency source. Represent the two ports by two internal states and a selected traveling mode by an oscillator. Prepare the bright state with mode vacuum. In a fixed total quasi-momentum sector, assign the excitation with $n$ mode quanta the compensating momentum $-nk$. Use the axial mode $k=2\arcsin(u/2)$ with $u=\sqrt3-1$. The following one-mode Hamiltonian is the simulation target in units of the exchange gap. A shaped number-dependent detuning supplies recoil. Without that detuning an ordinary sideband omits the moving particle.

$$
H_0=n u+1-\cos(n k)+|b\rangle\langle b|,\qquad
V=h\left[\frac{2}{u}(b+b^\dagger)|b\rangle\langle b|
+i F(b^\dagger-b)Y\right].
$$

Here $b$ without a ket denotes the oscillator annihilation operator. $h$ is a calibrated weak coupling, with $F=1$ or $1-u^2/12$. Relative signs depend on port phase. The factor $2/u$ comes from the unequal coordinate and momentum zero-point amplitudes and the bright projector. This is a single traveling-mode projection of the linearized interaction. An apparatus implementing only number-selective shifts must demonstrate that the assigned recoil energy goes to a physical storage mode before claiming mechanical work.

* Set both internal energies, free dispersion, phase and absolute gain with the exchange interaction off, the force quadrature and an independent uniform classical phase drive. The slope from uniform calibration and measured mode normalization fix $h$. Do not fit $h$ to the finite-wave splitting.
* Sweep mode frequency across the crossing and extract the avoided-crossing energy difference $\delta$. Record $Y_{\rm lab}=(\delta/2h)^2$ in each block. Read the upper and lower populations, emitted number and recoil tag independently. Confirm resonance with time-domain transfer near $\pi/(2hF)$ and reverse the pulse. Count failed cooling, detuning, postselection, missing and silent outcomes.
* A possible scale is $K/h_{\rm Planck}=100$ kHz and $h=10^{-4}$ in gap units, giving a 20 Hz nominal splitting and 25 ms transfer. The two cases differ by .89 Hz. Establish sub-hertz line control and verify the error budget experimentally. Reverse momentum, remove the off-diagonal drive, vary coupling, and deliberately drop the recoil detuning as controls. Record any external modulation work.

[Direct diagonalization](bond.py) including counter-rotating terms at 8 and 14 oscillator states gives normalized splits .99999995 and .95534176. Predicted dark-one-quantum probability exceeds .9999997 at the nominal transfer time in both cases. The timing of transfer and splitting distinguish them. The independent energy audit retains interaction energy and closes within $10^{-11}$ in gap units. These are simulations of the stated truncation.

**Decision.** Use 32 independent full-reset blocks. Prefer the site model above .95633898, the filtered model below it. With Gaussian block SD at most .05 and absolute common bias ≤.01, the nearest boundary is 3.808 standard errors away. Size ≤.000070 and power ≥.99793 allowing probability .002 that any block is invalid. An incomplete run is inconclusive. Count each preparation and do not resample lost records. These figures require qualification of noise and systematic bias independently of results. Fisher information for the biased mean is 12,800 at the design SD. For the two closest allowed point means the expected log Bayes factor is 29.0 in favor of the generating endpoint at equal prior odds. A sign-sensitive reference pulse is needed to distinguish opposite amplitudes. A larger filter family can fit a second harmonic too. Scan a second gap and arbitrary phase offsets.

Estimated incremental budget $5,000–25,000 on an existing programmable ion or cavity platform, excluding staffing. A $100–500 digital or classical mode demonstrator can check the avoided crossing and even reproduce beats. It cannot establish quantum spontaneous emission, a fundamental mass or gravity. Injecting either vertex in software only tests the computation. A discriminating analogue experiment needs a physical coupling independently calibrated at zero wave number and then left unchanged.

## 2. Compare two distances without reading elapsed seconds

Prepare symmetric and antisymmetric excitations on two pinned emitters. Measure the branching into an equal-frequency shell relative to independent preparations. Alternate the locations (5,0,0) and (3,4,0) with identical continuum lengths. Reverse the pair and remove one source. The [predicted contrast difference](waves.md) is +.02537, versus zero for an isotropic continuum. A paired Gaussian error below .00545 on the final difference gives .01 one-sided size and .99 power for the ideal points with negligible bias. Near-field detuning, directional pickup, cross-talk and incomplete collection are controls. Budget $1,000–10,000 in incremental electronics for a programmable array with calibrated geometry. This follow-up is exploratory. A fitted delay is unnecessary. The phase reference and spatial ports remain physical resources.

## 3. A real atomic measurement of three mass standards

The least expensive immediate physical test is a reanalysis of existing mass-defect and free-fall data. It already rejects the atomic extension. A new measurement can check the source of the ambiguity directly. A [December 2026 preprint](https://arxiv.org/abs/2612.16222) proposes dividing a sum of ground-state Bloch frequencies by the fractional shift of an atomic clock over the same vertical lattice interval. This estimates a rest frequency under universal response and matched traps. Add a recoil measurement on the same isotope. Let $\nu_B$ be the summed Bloch frequency over the interval, $z$ the fractional clock shift, and $R=h_{\rm Planck}/M_I$ from recoil. Define

$$
\mathcal R=\frac{R\nu_B}{c^2 z} .
$$

If $\nu_B=M_g c^2\Delta q/h_{\rm Planck}$ and $z=\Delta q$, $\mathcal R=M_g/M_I$. With a clock sensitivity $\xi$ the same observable gives $M_g/(\xi M_I)$, reintroducing degeneracy. Require independent systematics for trap matching, recoil wavefront, laser drift and common height. Compare two transitions and exchange the upper and lower ensembles. A conventional metric gives 1, the separate H13 composition rule gives .990731 for Sr. This is an exploratory closure test, conditional on ordinary optical propagation and identical response of the optical gap.

A .01/.99 one-sided test of these two points needs total Gaussian uncertainty ≤.00199 at negligible bias. The cited preliminary projection of about .20 for the rest-frequency measurement alone would need about a hundredfold improvement in uncertainty. A crossed Cs/Rb measurement in each of two laboratories, as in [0405](../LAW-0405/README.md), helps separate species and apparatus but cannot remove the inertial-standard cancellation. No credible near-term construction budget for the rest-frequency target. Do not build a new clock to test this excluded coefficient.
