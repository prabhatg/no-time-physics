# How a material sources the field and reads it

[Comparison plan](protocol.md) · [Statistics](data.md) · [Instrument](signal.md)

## A conditional derivation and its limit

In four dimensions with signature −+++ take the Einstein action with integrand $[R-2(\partial\phi)^2-4V(\phi)]/(16\pi G_*)$ and one matter generating functional $S_m[\Psi,\exp(2d\phi)g]$. Units c=ℏ=1 here. T assumes that **all** matter matching, regulators, reference devices and confining stresses are defined by that one metric. Work locally around a constant background with A=1, asymptotically flat for exchange, weakly self-gravitating bodies, unscreened, linear response and negligible scalar mass over the whole experiment. The field is dimensionless. Relative scalar force strength for universal matter is $a=d^2$. The principle does not determine d, V, the state, or the four-dimensional metric.

Metric variation gives $\delta S_m=\int\sqrt{-g}\,d\, T^\mu_{\ \mu}\delta\phi$. With this signature $\nabla^2\delta\phi=4\pi G_*d\rho$ for cold matter. For positive source charge the exterior perturbation is negative. The renormalized trace includes beta-function gauge terms and anomalous mass dimensions. In canonical gauge normalization these involve $\beta(g)F^2/(2g)$ and $(1+\gamma_m)m\bar\psi\psi$ with overall stress/sign conventions fixed by the variation. Keeping only a gluon insertion while holding the quark masses fixed changes the generating functional. Changing frames also shifts matching terms. [Nitti and Piazza](https://arxiv.org/abs/1202.2105) explain why matter running preserves metricity. [Hui and Nicolis](https://arxiv.org/abs/1009.2520) discuss the self-interaction exceptions. Neither result selects this action.

A useful one-loop check is $\Lambda=\mu\exp[-8\pi^2/(b g^2(\mu))]$ with fixed dimensionless ultraviolet coupling at a co-moving matching scale. Then $\partial_\phi\log\Lambda=d$. At a heavy threshold M, continuity gives $\Lambda_l^{b_l}=M^{b_l-b_h}\Lambda_h^{b_h}$. Its logarithmic slope is again d if M and the high scale share d. Holding M fixed changes the answer. A gauge coupling at a fixed Einstein-frame momentum can run while a dimensionless laboratory comparison at co-scaled momentum stays invariant. Scalar and gravitational loops, environmental fields, explicit nonmetric counterterms and strong self-gravity are outside this argument.

For an isolated stationary state the integrated stress identity in the [physical audit](physical.md) gives $-\int T^\mu_{\ \mu}=E$. Equivalently the matter spectrum scales as $E_n(\phi)=A(\phi)E_n(0)$, with internal lengths relaxed and boundary conditions co-scaled. Feynman–Hellmann gives the static source $p_n=\partial_\phi E_n$. The passive energy gradient is $-p_n\nabla\phi$. The fractional sensitivity of a transition u→v is

$$
q_{uv}=\frac{p_v-p_u}{E_v-E_u}=d,\qquad p_u/E_u=d .
$$

This proves agreement for this soft limit. It does not establish a universal finite-frequency detector vertex. The clock measures a phase difference and a supported comparison across different field values can respond. Any two co-located transitions have zero **ratio** response in T. A term $c(\phi)N$ for a conserved species number N leaves all fixed-N transition differences unchanged while shifting the bulk charge. This is a genuine alternative in a low-energy Hamiltonian, with a rest mass or chemical-potential input. Equality on all connected gaps fixes the energy derivative only up to that constant in each sector. Pair production or a dynamical mass comparison probes it.

## Getting rid of the invisible rest energy

One further consequence can be tested without a universal mass vertex. Two identical point transitions at separation R, with diagonal static charges and weak exchange, have $U_{ij}=-G_*p_i p_j e^{-\mu_s R}/R$ (natural units). Subtract both single excitations from the double and add the ground pair. Then

$$
U_{vv}-U_{vu}-U_{uv}+U_{uu}
= -G_* (E_v-E_u)^2 q_{uv}^2 e^{-\mu_s R}/R .
$$

The spectator constant drops out exactly. In a positive scalar mixture each term has this sign for matched transitions. A conditional Ramsey frequency shift is this energy divided by h in cycles per second. It tests the **change** in active charge with excitation. Positive and negative offsets between species need separate probes. At 429 THz and 1 μm the mass defect is about $3.16\times10^{-36}$ kg. Even tensor-strength exchange gives only $6.3\times10^{-42}$ rad/s per pair, before multiplying by a. Off-diagonal resonant exchange, ordinary dispersion forces and preparation-field shifts must be excluded. A real source must take energy and momentum from a controller. A balanced excitation swap adds terms involving its other site. See the [conserved-source study](../LAW-0420/repair.md). No implementation or access to a noiseless vacuum channel is claimed.

## What changes when only one scale moves?

At low energy write $M_A=\Lambda_3 f_A(\hat m/\Lambda_3,\delta m/\Lambda_3,m_e/\Lambda_3,\alpha)$ with $\hat m=(m_u+m_d)/2$ and $\delta m=m_d-m_u$. Logarithmic derivatives give

$$
q_A=d_g+(d_{\hat m}-d_g)Q_{\hat m}+(d_{\delta m}-d_g)Q_{\delta m}+(d_{m_e}-d_g)Q_{m_e}+d_eQ_e .
$$

Here $d_e$ is the logarithmic fine-structure slope, distinct from electron mass. Use [Damour and Donoghue, equations 73–76](https://arxiv.org/pdf/1007.2792), with $n=(A-2Z)/A$, $C=Z(Z-1)A^{-4/3}$ and $F=A\,u/M_{\rm atom}$.

$$
Q/F=(.093-.036A^{-1/3}-.020n^2-.00014C,\ .0017n,\ .00055 Z/A,\ 10^{-4}[-1.4+8.2Z/A+7.7C]).
$$

The coefficients are supplied nuclear physics, with approximate surface and binding terms. T has slopes $(d,d,d,d,0)$, G has $(d,0,0,0,0)$ and E has $(0,0,0,0,d)$ in order $(g,\hat m,\delta m,m_e,e)$. G varies just the low-energy QCD scale. E varies just the low-energy electromagnetic coupling. They are renormalized directions. Their ultraviolet realization could require tuning. The anomaly does not choose among them.

|Unit-d response|T|G|E|
|---|---:|---:|---:|
|Ti-48|1|.917022|.00227512|
|Pt-195|1|.914192|.00427775|
|TA6V|1|.917132|.00224347|
|PtRh10|1|.914284|.00418757|
|Earth proxy|1|.918107|.00213775|
|Solar proxy|1|.944449|.00063813|
|ln α|0|0|1|
|ln proton/electron mass ratio|0|.95|.00068|
|ln average quark mass over QCD scale|0|−1|0|
|ln Yb⁺ E3/E2|0|0|−6.95|

For electron/proton reverse the mass-ratio sign. Use a 5% net explicit light mass contribution to the proton in G, with 3–7% stress test, and a leading .68 per mille electromagnetic mass fraction in E. The latter uses DD's Z=A=1 electromagnetic term. Neither is a precision nucleon calculation. Treat corresponding nuclear moment sensitivity separately when using hyperfine data. The Yb sensitivity comes from [Lange et al.](https://arxiv.org/pdf/2010.06620). The [full table](fit421.log) includes the four individual charges. The full trace cancellation holds for arbitrary values of those four entries.

## Relation to earlier work

* [0258](../LAW-0258/README.md) separates a cold pole from early stability and CP tests. This variation introduces no new CP phase or EDM prediction. [0262](../LAW-0262/README.md) through [0265](../LAW-0265/README.md) encounter threshold and portal choices. [0266](../LAW-0266/README.md) through [0271](../LAW-0271/README.md) test radiative, reheating and particle-count obstructions. [0272](../LAW-0272/README.md) and [0273](../LAW-0273/README.md) leave a coupling or a breaking problem. A universal soft vertex solves none of those selection problems.
* [0334](../LAW-0334/README.md) distinguishes a volume count and a gravitating unit field. Here a co-scaled field changes gravity while leaving a local ratio invariant. [0376](../LAW-0376/README.md) and [0380](../LAW-0380/README.md) warn about contact terms and unknown matter normalization. [0399](../LAW-0399/README.md) constrains a conditional curvature improvement, a different coupling. [0418](../LAW-0418/README.md) and [0419](../LAW-0419/README.md) leave common-memory and work rivals. [0420](../LAW-0420/README.md) supplies the instrument identity.
* [Damour and Polyakov](https://doi.org/10.1016/0550-3213(94)90143-0) propose attraction toward a least-coupling point. A cosmological relaxation mechanism needs its own potential, functions and history. No such attractor is fitted here. The scalar equivalence principle, DD sensitivities and spectral representation are established results. The additions to this project are the inverse experiment with a mass-normalization failure test, its isotope design scan, and the reciprocal-link check. No priority claim.
