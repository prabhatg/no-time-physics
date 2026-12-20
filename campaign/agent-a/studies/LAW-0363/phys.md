# Can a receiver distinguish the two curvature terms?

[Independent pre-score design](physplan.md) · [Standalone evaluator](phys.py) · [All results](phys.log)

**A three-mode experiment can reject one dispersive imitation. A dynamical mass field reproduces the full linear signal in constant curvature.** This is a continuum apparatus test of the hypothesized scalar operators. No assertion is made that the sprinkled link has the conformal limit in this cavity. A boundary, static orientation, spatial mode filters, a time standard and a common measurement clock cost resources. The reviewer had the mismatch hypothesis, the earlier reports named in the plan and no new scores or shared code.

## Response of a finite laboratory

Take $ds^2=-dt^2+dr^2+S_K(r)^2d\Omega^2$ with $S_K''=-K S_K$, $S_K(0)=0$, $S_K'(0)=1$. This product metric has scalar curvature $R=6K$. Put a static reflecting Dirichlet wall at proper radius L before any antipode. For the spherical scalar mode set $u=S_K\phi$. Since $S_K\nabla^2\phi=u''+Ku$, the equation $(-\Box+\xi R)\phi=f$ gives
$$
 \ddot u-u''+(6\xi-1)Ku=S_Kf,\qquad u(0)=u(L)=0
$$
where the boundary arguments are spatial. Projection on $\sin(n\pi r/L)$ yields $\omega_n^2=n^2\pi^2/L^2+s$ with $s=(6\xi-1)K$. This is an exact positive-frequency spectrum for the settings tested, even at negative K. The difference of the two operators is $R/3$ on every mode. The ideal readout
$$
 B=(4\omega_1^2-\omega_2^2)/3=s
$$
eliminates the radius term and any common coefficient multiplying it. A supplied spatial calibration is still required to compare with K and to prepare pure modes. Measuring this one channel supplies no gravitational field equation.

Start from rest. A normalized box pulse over $[-d,0]$ gives each unit-impulse modal trace averaged over width d at $jh$ as
$$
 y_j=\operatorname{sinc}^2(\omega d/2)\,\sin[\omega(jh+d/2)]/\omega,\quad d=1/12,\ h=1/6.
$$
For a triangular pulse replace the first sinc by $\operatorname{sinc}^2(\omega d/4)$. Direct nested quadrature checks both formulas. Three measured windows give $\cos(\omega h)=(y_1+y_3)/(2y_2)$ independently of pulse strength. A zero denominator or an interval crossing the arccos endpoints is unresolved. The unaliased band $0<\omega h<\pi$ must be verified externally. Finite windows do not provide a brick-wall filter. The test assumes pure spatial modes and no extra excited lines, appreciable loss, jitter within a trace or reset memory. Under those restrictions a fixed linear receiver changes the amplitude and phase but preserves the recurrence after its transients. These trials explicitly integrate the finite windows.

**Sensitivity.** Normalize amplitude to the applied impulse. At each window the read error is bounded by $10^{-5}$. Inverting the readings with that same allowance gives worst-case bounds by varying ideal readings by twice this error. The evaluator checks all quotient corners. The nominal traces are fixed. An additional ±.2% uncertainty in the conversion of clock ticks to proper time rescales all inferred squared frequencies. Numerical ranges below are rounded out. The intervals describe the stated synthetic design, with no coverage guarantee outside the noise model.

* Allowing different period calibrations across setups, the conservative B ranges overlap at $|K|=.04$ and are disjoint at .25. This first comparison wastes information if the runs share a clock.
* Keeping the shared factor outside the linear combination, the box experiment at K=.04 gives B in [−.02084,.02084] for ξ=1/6 and [.05896,.10121] for ξ=1/2. Both launch profiles separate all four curved cases. Flat space ties. The Python bounds use floating point.
* An uncalibrated dispersion can give $\omega_n^2=n^2[\pi^2+(5-n^2)s/4]$ at L=1. Its intercept in $n^2$ is zero and the first two entire traces are unchanged. It pays a speed and a quartic correction and for positive s is only a low-mode model. Test $(3\omega_3^2-8\omega_2^2+5\omega_1^2)/3$. This is zero for the target and $-10s$ for this rival. For K=.04 and the shared clock, its box ranges are [−.139,.139] and [−.945,−.657]. Additional independent higher derivatives could fit three modes too.

## Stronger physical rival, exploratory

Keep ξ=1/6 and add a neutral real field H, Neumann at the wall. For a complex probe use potential terms
$$
 (R/6+gH)|\phi|^2+\lambda|\phi|^4+\tfrac12M^2H^2-\beta HR.
$$
Take $M^2>0$ and $\lambda>g^2/(2M^2)$, so completing the square bounds the potential at fixed R. The H equation is $(-\Box+M^2)H=\beta R-g|\phi|^2$. Initialize H in the static background $\beta R/M^2$. With $g\beta/M^2=1/3$ **every** linear probe trace agrees with ξ=1/2, including opposite curvature, different pulse shapes, wall radii and all overtones. The H preparation, couplings, extra excitations and vacuum stress are costs. Its response to the probe enters at quadratic order in H's driving source and cubic order in the probe equation. The agreement covers only linear scalar readings at fixed geometry.

A discriminator is a small static perturbation of scalar curvature in a Neumann Laplace eigenfunction of eigenvalue $q^2$. Assuming it can be sourced while monitoring common changes to the kinetic operator, shell and detector, the excess mass response relative to the direct model becomes $M^2/(M^2+q^2)$, half at $q=M$. The Laplacian variation on the constant background H vanishes. Project onto probe modes with nonzero overlap with this perturbation. This needs an independent estimate of M or a scan. A sufficiently heavy mediator imitates locality over any fixed band. A second direct $R|\phi|^2$ operator is exactly a shift of ξ and no such scan separates its bare origin.

**Conservation and readout cost.** Real curvature and H preserve a complex probe's phase symmetry. An imposed complex source can inject charge. A local pump field with the same charge, mixed by a real coefficient multiplying $\phi^\dagger\psi+\psi^\dagger\phi$, transfers opposite currents with conserved sum, also under minimal gauge coupling. Conditions on the shell must give zero outward net flux. A real driven quadrature with vanishing gauge potential carries zero net charge. An actual charged phase readout requires a reference with gauge transport. The calculation uses external switching, coordinated spatial emitters and collectors and weak fields. Their stresses, work, depletion, boundaries and quantum disturbances are outside the probe model. The records can be collected later inside a common future cone. There is no instantaneous global observation.

As a resource check, for a unit-mass quantum oscillator in natural units, box impulse I creates coherent occupation $N=I^2\operatorname{sinc}^2(\omega d/2)/(2\omega)$. A single quadrature has vacuum variance $1/(2\omega)$. A window average has no larger intrinsic variance. With fresh preparations per reading a sufficient ideal budget for nine readings and 1% total Gaussian tail by union bound is $N\ge[z\,\operatorname{sinc}(\omega d/2)/(2\omega\,10^{-5})]^2$, $z=\Phi^{-1}(1-.01/18)$. Mode one at K=−.25 and ξ=1/2 requires about $2.82\times10^9$ under this conservative design, spread over repetitions if necessary. This counts no technical loss or clock drift. A useful analogue precedent is [Viermann et al.](https://arxiv.org/abs/2202.10399) with controlled spatial curvature in a condensate. Its effective dimensions and couplings differ. No terrestrial gravity sensitivity is inferred.

## Separate clock and radar tests

Assume constant Poisson intensity ρ and a transparent host independent of the scalar wall. A central duration t has diamond volume
$$
 V_K(t)=8\pi\int_0^{t/2}(t/2-r)S_K(r)^2dr.
$$
Invert the mean relation using measured count divided by ρ. At $\rho=2\times10^9$ and each true mean μ in the test, relative count error $\sqrt{18/\mu}$ has exceedance probability at most $2e^{-6}$ by the Poisson Chernoff bound. Inverting both extremes gives design accuracy at that true setting. For the clock, t=h gives a relative bound .237%, insufficient by itself for the assumed .2% standard. Pooling a second independent host halves count variance in the mean. For distance use separately marked null emission and return at $t=2L$. The inferred radius has relative bound below .0017% in all cases. Flat fourth-root conversion alone biases the radius by −.829% at K=.25.

A 1% rescaling of all durations and lengths with $K\mapsto K/1.01^2$ and $\rho\mapsto\rho/1.01^4$ preserves both count laws. A wall at .999 with .002 of dwell gives the same central return as a prompt wall at 1. An independent reflection mark or a separate calibrated wave speed and mode spacing can detect it. Thus interval ratios are conditional on the volume family, density and null propagation. Neither dimensional scale is derived. A fundamental metric reproducing these records remains allowed.
