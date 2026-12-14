# From a compact metric to the evolving fields

## Reduction and scales

Use 4πG₄=c=ℏ=1, mostly plus signature and z periodic with length 2πR. G₄=G₅/(2πR). The five-dimensional Einstein action has two independent massless complex fields with kinetic term −|∂Ψ|²/2 per field. Normalize the modes by the square root of the coordinate circumference. Keep a metric independent of z and one mode exp(inz/R) for each separate field. Its quadratic stress is independent of z. Multiple harmonics of a single coherent field would in general source additional metric modes.

$$
ds_5^2=e^{-2\chi/\sqrt3}ds_4^2+
 e^{4\chi/\sqrt3}(dz-2A_\mu dx^\mu)^2.
$$

The horizontal derivative is ∂μ+2Aμ∂z. The determinant contributes exp(−2χ/√3), canceling the horizontal inverse metric factor. The vertical inverse factor adds exp(−4χ/√3). Thus the vertical gradient becomes a local squared mass (n/R)² exp(−2√3χ). In the Einstein term let u=χ/√3 and remove the overall conformal factor first. The fiber in the rescaled metric has radius factor exp(3u) and connection −2A. Its curvature contributes −exp(6u)F² and −2 exp(−3u)□ exp(3u). The five-dimensional conformal transformation adds 8(□u+3(∂u)²)−12(∂u)². After dropping a divergence the combined scalar coefficient is −6(∂u)². The resulting four-dimensional action density divided by √−g is

$$
\mathcal L=\frac{\mathcal R}{4}-\frac12(\partial\chi)^2-V(\chi)
-\frac{Z}{4}F^2-\frac12\sum_j\left[|D\psi_j|^2+\mu_j^2 U |\psi_j|^2\right],
\quad D=\partial+iq_j A.
$$

With μⱼ=|nⱼ|/R, qⱼ=2nⱼ/R, U=exp(−2sχ), Z=exp(2bχ), the original reduction fixes s=b=√3 and V=0. Other slopes and potentials are deformations. This is a standard geometry, with a convention-dependent field sign. See [dimensional reduction and forces, section 4](https://arxiv.org/abs/1906.02206), [Kaluza–Klein black holes](https://arxiv.org/abs/hep-th/9203083) and [charged scalar evolution](https://arxiv.org/abs/1407.7885). The test scalar waves are classical. Quantization of z momentum here is Fourier periodicity. No derivation of the value of ℏ is intended.

## An exterior solution that checks all three interactions

Let H=1+k/u in isotropic radius u with k positive. The five-dimensional metric is flat space plus (H−1)(dt−dz)². It solves the exterior vacuum equations since H is harmonic away from the center. Completing the square in dz gives

$$
N=H^{-1/4},\quad r=uH^{1/4},\quad
\chi=\sqrt3\log(H)/4,\quad A_t=(1-H^{-1})/2.
$$

The static energy per unit vacuum mass is N√U ±2Aₜ. For aligned compact momentum this equals 1 for all radii. Reversing the momentum gives 2/H−1. For k/u small, N contributes −k/(4u), √U contributes −3k/(4u), and the electric contribution is ±k/u. This yields Coulomb/Newton ratio 4 and scalar/Newton ratio 3, with net cancellation for equal signs. This is a test-body statement. It does not require cancellation for finite dispersing waves. [Independent numerical derivatives](audit.py) checked Q=−k/2, the radial mass and lapse constraints, and the static radius equation with the conventions below. At 3,201 points over u in [.7,20] the largest sampled residual outside five edge cells was 6.71×10⁻⁶. The exact exterior has a singular inner limit and is separate from the regular evolution.

## Self-consistent evolution

In areal radius with zero shift and radial gauge take

$$
ds_4^2=-f e^{-2\delta}dt^2+f^{-1}dr^2+r^2d\Omega^2,
\quad f=1-2m/r,\quad d=e^{-\delta},\quad v=fd,\quad N=d\sqrt f.
$$

Primes are radial derivatives. Define Πⱼ=Dₜψⱼ/v, Y=∂ₜχ/v, Q=r²ZAₜ′/d, K=Y²+χ′²+Σ(|Π|²+|ψ′|²), W=Σμ²U|ψ|². The radial Maxwell and Einstein constraints are

$$
Q'=r^2\sum_j q_j\operatorname{Im}(\psi_j^*\Pi_j),\quad
A_t'=dQ/(r^2 Z),\quad
\delta'=-rK,\quad
m'=\tfrac12[r^2(fK+W+2V)+Q^2/(r^2Z)].
$$

The chosen sign makes Q a signed displacement flux. Its sign relative to a positive-frequency source depends on D. Matter evolution uses

$$
D_t\psi_j=v\Pi_j,\quad
D_t\Pi_j=r^{-2}(r^2v\psi_j')'-d\mu_j^2U\psi_j,
$$

$$
\dot\chi=vY,\qquad
\dot Y=r^{-2}(r^2v\chi')'+d[sW+b Q^2/(r^4Z)-V'(\chi)].
$$

Use V′ here for the derivative with respect to χ. Unlike the earlier shell extension, radius energy, field energy, gravitational binding and wave energy are included in the same constraint. Independent balance checks at r=4 integrate

$$
\dot m=r^2vf\left[Y\chi'+\sum_j\operatorname{Re}(\Pi_j^*\psi_j')\right],
\qquad
\dot Q=r^2v\sum_j q_j\operatorname{Im}(\psi_j^*\psi_j').
$$

Regularity sets m(0)=Q(0)=0 with even fields. The outer boundary at 48 fixes d=1 and Aₜ=0 and holds matter at zero. The mass at 48 excludes the exterior electromagnetic tail. It is a finite-radius mass, with no identification of this coordinate lapse with infinity. The last compact initial support ends at 21, beyond which the freely propagating matter cannot arrive at 48 by time 24. The initial constraints and the field-sourced radius response extend outside the packets. No dependence on physics beyond the chosen finite boundary has been inferred.

[Integrator](evolve.cpp) uses fourth-order Runge–Kutta with radial constraints recomputed at each stage. For each step integrate Q outward by the trapezoid rule, then the linear mass constraint by a local implicit trapezoid. Integrate δ and Aₜ inward. The flux differences use midpoint coefficients and the regular center limit 6v(ψ₁−ψ₀)/Δr². The observed ratios of consecutive maximum changes across the five mixed-unit readings were 3.92 to 4.00 in all nonvacuum cases, consistent with second-order spatial error. These comparisons sample resolution sensitivity. A rigorous continuum bound remains open. Fine mass and charge drifts were below 3.75×10⁻⁶ and 5.50×10⁻⁸, and shell residuals below 6.11×10⁻⁶ and 2.29×10⁻⁶. Peak compaction was .14642. No horizon or boundary removal was attempted.

At one tenth the initial opposite-sign amplitudes, the echo and two phase shifts multiplied by 100 were −.39858, −1.28542 and −2.59665. The corresponding full-amplitude responses were −.45145, −1.21099 and −2.46516. Quadratic scaling is an approximation in the weak regime. Sign reversal changes the total electric energy and the gap source via evolution.

## Clocks, light and quantum information

A radial light ray travels at dr/dt=±v. The echo reflects at the prescribed radius 8. Integrate N at the center until its return. The prediction uses a folded coordinate and midpoint steps. The evaluator integrates dt/dℓ=1/v along the folded path with a two-dimensional spline and adaptive DOP853. Areal radius is supplied. Independent material distance calibration remains open.

Two ideal test sectors on the supported r=4 worldline have ω²=p²+μ²U. The prediction uses 1/Z for U, a differential electric response at fixed fields, even when Q vanishes. This would require a separately calibrated weak electric probe. It is read directly from simulation coefficients. It is not an independently observed local charge measurement. The two canonical quadratures obey dq/dt=Npₒ and dpₒ/dt=−Nω²q, where pₒ is conjugate oscillator momentum. The parameters p are imposed spatial momenta. Opposite charges remove a common scalar-potential phase from neutral pair observables. We neglect gradients, electric acceleration, guide work and detector stress.

The reported phase is ∫Nω dt less 24 times the vacuum frequency. It need not equal the rotation angle of the full canonical transfer matrix. For the latter, use instantaneous initial and final normalized quadratures. With normalized transfer entries a,b,c,d, the occupation of each partner from the initial vacuum is ((a−d)²+(b+c)²)/4. The per-partner reduced entropy is (1+n)log(1+n)−n log n. This is a two-mode squeezing interpretation of the complex oscillator. No bath temperature or irreversible entropy production was inferred. The predictor transports a complex positive-frequency mode through exact constant-frequency segments. The evaluator integrates the real canonical matrix with independent interpolation. Determinants departed from one by less than 8×10⁻¹⁴. The largest entropy was .0002431 nats. An equivalent classical Gaussian calculation of second moments is possible. The numerical agreement supplies no new proof of quantum mechanics.

For the registered opposite-sign configuration, a lapse-only rule misses the phases by .575 and .971 rad. In the strong case the errors reach 1.013 and 1.698 rad. Comparing two probes under a common lapse distinguishes a gap change from pure metric redshift in this instrument model. The scalar response is postulated by the action. No dimensional transmutation or atomic spectroscopy was computed.
