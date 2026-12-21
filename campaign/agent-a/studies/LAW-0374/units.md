# Does an order select the couplings of a scale field?

## Conditional answer

For the laws of the **unmarked** order tested here the answer is no. Specify the causal relation, Poisson density relative to the generating metric, the same reference matter constants and vacuum solution. The order does not specify derivatives of those constants with respect to a new degree of freedom. A microscopic dynamics for marks, with extra constraints, might do so. We have no such derivation.

Let $\mu=\rho^{1/4}$, $g\to\Omega^2g$, $\mu\to k\mu$ with $k=\Omega^{-1}$. The causal order and $\rho\,dV_g$ are unchanged. The unit-independent metric $h=(\rho/\rho_*)^{1/2}g$ needs a reference normalization. If all quantities $X_i$ of integer mass weight $w_i$ transform by $k^{w_i}$ and the same function of their dimensionless ratios gives the observable, then for arbitrary F

$$
F\left(\left\{\frac{k^{w_i}X_i}{(k\mu)^{w_i}}\right\}\right)
= F\left(\left\{\frac{X_i}{\mu^{w_i}}\right\}\right).
$$

[Lean](Work.lean) proves this conditional statement for arbitrary index sets, the count measure algebra, phase, thermal ratio and the homogeneous scaling of $m_e=\mu(v/\mu)y_e/\sqrt2$ and $\Lambda_6=\mu\exp[-2\pi/(7\alpha_0)]$. The assumption that fails in the field model is fixed **dimensionless** UV data. For spatially varying k one must transform derivative terms, renormalization prescription, measure, initial state, clock and detector couplings consistently. The algebra alone does not prove quantum Weyl invariance. See [the frame calculation](rival.md). A physical universal scalar moves all matter masses relative to M. It changes gravitational observables even with no local clock contrast.

## Two extensions of the same order

Include $\tfrac12 M^2R_h-\tfrac12(\partial\phi)^2-V(\phi)$ plus a local matter Lagrangian with positive kinetic factors and $\sigma=d\phi/M$. Fix $\mu_h$ and M. Both candidates use $v/\mu_h\propto e^\sigma$ with constant Yukawas, or equivalently move the fermion masses directly in the low-energy model. These differ in weak and thermal physics. Tune V for the assumed solution. The strong gauge kinetic coefficient can be $1/g_s^2(0)$ or $e^{-\sigma}/g_s^2(0)$. Both are positive, agree at zero, and give identical unmarked vacuum orders at zero fields. More generally take exponent $-b\sigma$ and independent exponentials for the light average mass, splitting, electron mass and the EM kinetic term. Positive individual quark masses hold locally around the reference. A compensating high-scale EM slope can impose a specified low-energy derivative. These actions sample the same order on the same background and give different responses to a controlled perturbation. With no background fields the same scalar pulse also produces the same leading h in the two models after matching V. The proof concerns the accessible order law, without imposing equality of all possible matter experiments.

Using one-loop sharp matching and unit heavy threshold slopes,
$$
H=\partial_\sigma\log\Lambda_6=\frac{2\pi b}{7\alpha_0},\quad
L=\partial_\sigma\log\Lambda_3=(7H+2)/9.
$$
At a moving common cutoff add its log slope and scale all thresholds accordingly. A pure unit change gives L=1. At a fixed cutoff $\alpha_0=.02$ and b=1 give H=44.879895. This is a hypothetical high scale, separate from the [1 TeV running test](running.md). Amplification is established physics.

Using the [material conventions](force.md), write the Damour–Donoghue response as
$$
q_A=L+(s_{\hat m}-L)Q_{\hat m}^A+(s_{\delta m}-L)Q_{\delta m}^A+
 (s_e-L)Q_{m_e}^A+s_\alpha Q_e^A .
$$
Here $L$ multiplies the universal component, and the scalar coupling per $\phi/M$ includes d. Our five coefficients in this basis are $d(1-L,1-L,1-L,0,L)$. The zero costs low-energy matching. General independent slopes are free under the unmarked law. In particular a local gauge kinetic function permits a direct photon interaction. Even if suppressed in the UV, threshold running and the trace anomaly give a coupling proportional to the beta function in the trace. There is no deduction that only the anomaly is permitted. Holding the low charge fixed requires matching those contributions. Electric gauge symmetry survives.

|At leading order, long range|b=0|b=1|
|---|---:|---:|
|L|0.222222|35.128807|
|Earth q|0.285335|32.359418|
|Ti alloy minus Pt alloy η at d=10⁻⁶|−1.2653 × 10⁻¹⁵|+6.2967 × 10⁻¹²|
|Be minus Ti η at d=10⁻⁶|−3.1888 × 10⁻¹⁵|+1.5868 × 10⁻¹¹|
|MICROSCOPE ceiling on absolute d|2.43590 × 10⁻⁶|2.67568 × 10⁻⁸|
|Be–Ti ceiling on absolute d|1.00613 × 10⁻⁵|1.55317 × 10⁻⁷|

The calibrated endpoint prescriptions give intervals in units of $10^{-15}$ of [−7.508, 4.508] for MICROSCOPE (1.96 statistical errors plus a bounded systematic) and [−322.8, 382.8] for Be–Ti (1.96 errors). These are consistency screens, with no joint 95% claim. The predicted sign flip passes. At the same d the amplified example fails both. At $10^{-8}$ it survives both. Nuclear uncertainties, range, screening and independent photon couplings change these projections. [Arb](amplification.py) uses the material formulas directly. The [finite source calculation](bounds.md) includes a conditional Cassini calibration and short-range laboratory estimates.

## Feasibility with clocks and cosmology

[Z3](gates.py) uses exact rational versions of the printed coefficients, with $D=d^2$. It imposes both signed force intervals, the Cassini lower endpoint $-2u/(1+u)\ge-2.408\,10^{-5}$ for $u=2Dq_\odot q_E$, and the three [clock boxes](drift.md). The solar slope .26 is a proxy transformed in the second model using $q'=q+H(1-q)$. For b=0 use fixed low α and $C=-66899\,\dot\sigma/90000$ for the magnetic prescription, in $10^{-18}$/yr. Exact endpoints allow $\dot\sigma$ from −32.29 to 133.19 in those units. A free Cs magnetic response defeats the mass-only inference. For b=1 take the stationary slice. The example $d=10^{-6}$, $\dot\sigma=10$ in the chosen units and BBN and recombination displacements of $2\,10^{-6},10^{-6}$ respectively passes the first screen. This is algebraic feasibility. It does not construct an evolving potential realizing every epoch.

In the first model also require conservative kinematic caps $56.402|d|,17.154|d|$ at the two epochs with the [positive-energy FRW assumptions](cosmos.md). Intersect with slightly inward-rounded coordinate windows [−.02597,.07491] and [−.0011,.01715] for the specified BBN and recombination sensitivities. They are single-coordinate comparisons. Correlated abundance, binding and weak-sector projections are given separately. No combined cosmological likelihood is assumed. Arb and rational calculations check the arithmetic of the projections. ODE, quadrature and sampling checks use floating point.

## Measurement priorities

* An unscreened static source predicts the same potential response for differential free fall and clock slopes after correcting source geometry. Add Be–Ti to Ti–Pt and vary source composition to expose the [two blind directions](force.md). At fixed low α the vibrational versus optical comparison responds to a mass ratio, while two electronic lines can be insensitive. Use a second atomic species for the [withheld recoil test](clocks.md) and E3/E2 for electromagnetic leakage.
* A bound on d alone gives no rate or abundance. A nearly harmonic coherent mode with specified local density predicts oscillations. [Dark scalar test](cosmos.md) gives a conditional Yb/Cs amplitude $7.55\,10^{-17}$ at $10^{-20}$ eV for d=$10^{-6}$ and density 0.4 GeV/cm³. Sweep frequency and compare spatial coherence across stations. The radiative matching cost may destroy this solution.
* Entropy density scales as mass cubed. A dimensionless entropy per event in a thermal slab needs its thickness, e.g. $s/(\rho\Delta\tau)$, invariant if thickness scales inversely with mass. A four-density alone is insufficient. In the physical branch the same varying masses change the thermal trace, exchange energy with the scalar and can move the minimum. See [thermal and vacuum tests](vacuum.md). No arrow of time follows from this bookkeeping.
