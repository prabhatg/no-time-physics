# Number, units and a propagating field

[Protocol](ep-plan.md) · [Arb calculation](ep.py) · [Intervals](ep.log) · [Dynamic experiment](wave.py) · [Solver record](wave.log)

## What is chosen and what follows

I adopt constant mean event density per unit proper spacetime volume as the working hypothesis on the order branch. In d dimensions the expectation is volume divided by ℓ^d. This supplies one conversion scale plus a sampling law. It does not recover the scale itself. A calibrated small timelike diamond gives a duration proportional to the d-th root of its count in the flat limit. Spacelike ranging additionally needs a construction of simultaneous or radar endpoints. See [the actual coordinate and transmission tests](count.md).

As [Agent B #708](https://github.com/prabhatg/no-time-physics/pull/708) points out, the compensated-density control in LAW-0333 abandoned this postulate. With the postulate, local counts already separate the two metrics. The older massive transmission bound survives as a consistency test of ordered propagation. Counting the entire region once still misses the distribution of volume inside it.

A coordinated transformation of every unit, regulator, detector and gravitational term is [Dicke's frame equivalence](https://doi.org/10.1103/PhysRev.125.2163). It changes no dimensionless observable. A prescribed spatial variation of *only* a material coupling is physically different. Even universal coupling to a **propagating** scalar adds an exchange mode and can change light bending relative to orbits. No frame change creates or removes that mode. We retain the compensated-density case as a control, not as evidence against reconstruction at fixed proper density.

## Action and exchange of stress

Use 3+1 signature (−+++), c=1. In the dynamical alternative define the positive unit field by ρ=ρ₀ exp(4dφ), d nonzero. It is an independent assumption to identify this with an event intensity. Use the Einstein-frame ansatz

$$
S=\frac{1}{16\pi G_*}\int\sqrt{-g}\,[R-2(\nabla\varphi)^2-4V(\varphi)]\,d^4x
+S_m[g,\psi;m_i(\varphi),g_i(\varphi)] .
$$

For $J=(\delta S_m/\delta\varphi)/\sqrt{-g}$ the equations in this normalization are

$$
G_{ab}=8\pi G_*(T^m_{ab}+T^\varphi_{ab}),\quad
T^\varphi_{ab}=\frac{\partial_a\varphi\partial_b\varphi-g_{ab}[(\partial\varphi)^2/2+V]}{4\pi G_*},
\quad \Box\varphi=V'-4\pi G_*J.
$$

Matter on shell gives $\nabla^a T^m_{ab}=J\partial_b\varphi$ and the scalar divergence is its negative. For metric coupling $S_m[A^2 g,\psi]$, J is the trace times $\partial_\varphi\ln A$. With variable gauge coefficients there are additional action derivatives. Thus specifying a force without the opposite matter and field work is inconsistent. For a test mass the extra acceleration is $-(g^{ab}+u^au^b)\partial_b\ln m$. In the weak, static, unscreened limit two bodies have Newtonian strength $G_* (1+\alpha_A\alpha_B)$, with $\alpha_A=\partial_\varphi\ln m_A$. This follows from the massless Poisson solution $\delta\varphi=-G_*\alpha_B M_B/r$. A potential, environmental screening or finite range changes this comparison. None is tuned here. [Scalar-tensor conventions](https://arxiv.org/abs/gr-qc/9701026).

A four-dimensional Weyl rescaling multiplies the volume by Ω⁴ and the two inverse metrics in a gauge kinetic term by Ω⁻⁴. No dimensionless coupling changes. By contrast, the independent law $\alpha_{em},\alpha_s(M)\propto\rho$ predicts a real variation. We test, rather than derive, this choice. Set $d=10^{-3}$, $d_{m_e}=d_{\hat m}=d_{\delta m}=d$, $d_e=\partial_\varphi\ln\alpha_{em}=4d$. In a fixed three-flavor one-loop example $\Lambda_{QCD}=M\exp[-2\pi/(9\alpha_s(M))]$ at fixed M, so $d_g=4d\ln(M/\Lambda_{QCD})$. The benchmark log is 2. The normalization scale, thresholds, radiative potential and weak-scale coupling laws are free inputs. This is an effective local derivative model. No renormalization group completion follows.

## Equivalence principle and clocks

Use [Damour and Donoghue, Eqs. 72–77](https://arxiv.org/abs/1007.2792). With the mass correction factor set to one,

$$
\alpha_A=d_g+(d-d_g)(Q_{\hat m}+Q_{\delta m}+Q_{m_e})_A+4dQ_{e,A}.
$$

The charges include surface binding, asymmetry, electromagnetic binding and electron mass. The common QCD contribution dominates the scalar force. The small composition difference controls differential acceleration. [QCD trace context](https://arxiv.org/abs/2401.05496). The calculation uses Ti-48, Pt-195 and Fe-56 as composition proxies. The actual spacecraft used alloys and Earth has a composition profile. Alternative Si-28 and matching logs 1.5 to 2.5 are diagnostics. The intervals below certify arithmetic conditional on these approximations, not the nuclear physics.

$$
\gamma-1\simeq -2d_g^2/(1+d_g^2),\qquad
\eta=\frac{\alpha_E(\alpha_{Ti}-\alpha_{Pt})}{1+\alpha_E(\alpha_{Ti}+\alpha_{Pt})/2}.
$$

γ uses the common charge approximation and a force normalized over the same long range. The [optics check](tensor.md) explains when this fails. In a nonmetric theory γ here denotes a proxy for an operational delay, not a complete ephemeris fit. Changing its charge product by ±10% leaves the large discrepancy. At fixed φ velocity $10^{-12}$/yr the predicted fine structure drift is $4d\dot\varphi$, with Yb⁺ E3/E2 ratio sensitivity −6.95. The leading proton/electron log drift is $(d_g-d)\dot\varphi$ (opposite for electron/proton). The 5% sigma-term illustration in the log reduces that leading response by 5%.

|Model|γ−1|η, Ti minus Pt|α drift per year|Descriptive squared residual sum + 2k|
|---|---:|---:|---:|---:|
|GR with constant density or its pure frame rewrite|0|0|0|1.96|
|Extra universal propagating scalar, charge .001|−2.00×10⁻⁶|0|0|4.12|
|Nonuniversal benchmark|−1.280×10⁻⁴|+8.762×10⁻⁸|+4.00×10⁻¹⁵|1.02×10¹⁵|

The comparisons use the published central values and errors for [Cassini](https://doi.org/10.1038/nature01997), [MICROSCOPE](https://arxiv.org/abs/2209.15487) (statistical and systematic errors combined in quadrature) and [Lange et al.](https://arxiv.org/abs/2010.06620). k is 0,1,2 as frozen. This is an illustrative penalty on specified benchmarks with no fitted parameters or joint likelihood. The scalar branch has additional scale choices. The numbers are not odds. Specifically the massless nonuniversal benchmark fails even with zero present roll. The initial code assertion expected negative η. The direct charges give a positive difference, .01180 in units of d. The sign assertion was corrected to the frozen two-sided magnitude criterion without changing the charges, equations or data.

The same example predicts a Yb⁺ ratio drift −2.78×10⁻¹⁴/yr and leading electron/proton drift −7×10⁻¹⁵/yr. The observed proton/electron result is (−8 ± 36)×10⁻¹⁸/yr. It is not an independent fourth term in the score. No scalar velocity follows from a density symbol. At zero roll all these secular drifts vanish. Along the specified ray a conservative 1.96σ absolute envelope for η gives |d| ≤ 2.81×10⁻⁷ at the central matching choice. Different coupling directions can cancel composition differences. This is not a bound on all unit fields. For a prospective d=10⁻⁷ at the same matching and roll, η is about 8.76×10⁻¹⁶ and Yb⁺ drift −2.78×10⁻¹⁸/yr. A three-error target requires differential acceleration precision below 2.9×10⁻¹⁶ or drift precision below 9.3×10⁻¹⁹/yr with other systematics controlled.

At the central bound a baryonic Fe-like unscreened source and tracer can gain at most about 4.4×10⁻¹² in relative attraction, with the same radial law as the source. This cannot turn a factor-one acceleration shortfall into a flat rotation curve. The illustrative homogeneous roll contributes $\dot\varphi^2/(3H^2)=6.8\times10^{-5}$ at H=7×10⁻¹¹/yr. Its kinetic component has p=ρ, not cold pressureless matter. A potential or independently populated halo is an unsolved model. The fixed density branch makes a vacuum density λρ constant but explains neither λ nor its radiative stability.

## Backreaction in the two-species experiment

[Forecast](stress-plan.md) and [series](wave.dat). Use a canonically scaled χ on a periodic interval of length 2π representing plane-symmetric fields. The field kinetic terms are standard and the potential is

$$
U=\tfrac12\chi^2+\tfrac12\sum_i m_i^2 e^{2\alpha_i\chi}\phi_i^2.
$$

The χ equation has source $-\sum_i\alpha_i m_i^2 e^{2\alpha_i\chi}\phi_i^2$. The i-th energy gains the spatial average of its corresponding term with opposite sign times χ velocity. Periodic fluxes integrate to zero. This is the fixed-metric analogue of universal coupling for conformally coupled scalars after field rescaling, compared with an untracked B species. Its dimensionless masses and couplings are unrelated to solar-system numbers. It checks matter backreaction on χ, not a nonlinear Einstein solution. The B-free A and χ records coincide, but at t=.5 the added B load gives mean χ −.036297 versus −.015755. The universal field takes .009279 energy density from the initial .333125. Both matter power terms are negative then. The B/A rest frequency ratio relative to its initial value is 1 versus 1.00792 in the slow-probe interpretation. The untracked hypothetical B would already be distinguishable if used as an independent clock in the unloaded calibration.

Maximum relative energy drift over the tested grids was below 1.7×10⁻⁶. The refined records differ from DOP853 by less than 1.1×10⁻⁷. [Data columns](wave.dat) give grid size, B coupling, B load flag, steps per unit time (0 for DOP853), t, χ/A/B energies, mean χ, mean relative rest-frequency ratio, A and B powers. The clock, interval, preparation and coordinate metric are supplied.
