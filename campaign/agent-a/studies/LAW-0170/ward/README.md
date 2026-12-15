# Can the raw count be the trace of a conserved source?

**REFUTED for an invariant stationary state.** In flat 3+1 spacetime an exactly white scalar trace cannot be completed to a conserved symmetric random stress with Poincaré-invariant covariance and finite variances on smooth test functions. The obstruction comes from a compact neighborhood of the light cone. It survives a high-frequency cutoff that leaves power there. A covariant theory can still have a preferred cosmological state.

## Positive spectrum test

**CONDITIONAL input.** Use signature −+++, c=ℏ=1 and the compensated count measure $\xi=dN/dV-M^4$ with point intensity $M^4$ in the sense of distributions. Its covariance is $M^4\delta^4(x-y)$. Demand that the **total** stress perturbation T have trace $\tau=-4\xi$, hence $S_\tau=16M^4$ with Fourier integration measure $d^4 k/(2\pi)^4$. This presupposes a compensating sector with zero trace. The decomposition is $T_{ab}=-\xi\eta_{ab}+U_{ab}$ with $U^a{}_a=0$ and $\partial^a U_{ab}=\partial_b\xi$. Neither a variable vacuum term alone nor this trace prescription follows from HT conjugacy. This test uses the positivity and conservation requirements of [Hu and Verdaguer §3, Eqs. 3.11–3.14](https://arxiv.org/pdf/0802.0658#page=10). Their quantum source need not be white.

**VERIFIED theorem.** Let the random tensor be second order as a tempered distribution, translation stationary, covariant in law under proper orthochronous Lorentz transformations and distributionally conserved. Positive covariance gives a positive semidefinite spectral matrix measure by applying [Bochner–Schwartz, Theorem 2](https://doi.org/10.1017/S0027763000005456) to each linear combination and polarizing. Each diagonal entry is locally finite. Work with the absolutely continuous part, which inherits the symmetry, conservation and positivity almost everywhere. Singular power cannot subtract from a diagonal measure. On future timelike momenta $k^a=(\omega,\mathbf q)$ write $q=|\mathbf q|,\ s=\omega^2-q^2>0$ and $P_{ab}=\eta_{ab}+k_a k_b/s$. The stress–trace cross spectrum must be
$$
S_{ab,\tau}=\tfrac13 P_{ab}S_\tau.
$$
In the momentum rest frame conservation kills the time row and column, rotations force the remaining block to be a scalar multiple of the identity, and contraction fixes that scalar. Equivalently the only invariant tensors there are built from η and k. The argument can be applied orbit by orbit after disintegrating over s. Positivity on the pair $(T_{00},\tau)$ requires
$$
S_{00,00}\ \ge\ |S_{00,\tau}|^2/S_\tau
= \frac{q^4}{9s^2} S_\tau .
$$
For constant positive trace power, integrate over $1\le q\le 2,\ \epsilon\le s\le1,\ \omega>0$ in any one wave-number unit. Since $d\omega=ds/(2\sqrt{q^2+s})$, the integral of $S_{00,00}/S_\tau$ against $d^4k$ is at least $14\pi(\epsilon^{-1}-1)/(27\sqrt5)$. The [checked lower bounds](audit.log) grow as 6.556, 72.12, 727.77 for decreasing cutoffs. A fixed smooth test equal to one on the closed shell thus has infinite variance, contradicting the premise. Correlated traceless terms cannot beat the bound. More generally the timelike trace power must satisfy $\int_{0^+}S_\tau(s)\,ds/s^2<\infty$ locally. A principal value prescription for the pole cannot preserve the positive bound.

**VERIFIED metric implication in linear Einstein theory.** Away from the pole, the stress component regressed on the trace is $P_{ab}\tau/3$. With $M^2G^{(1)}_{ab}=T_{ab}$ its conformal metric representative is $h_{ab}=\eta_{ab}\tau/(3 M^2 s)$, since $G^{(1)}_{ab}[\eta f]=(\eta_{ab}\Box-\partial_a\partial_b)f$. Its gauge-invariant tides are
$$
R^{(1)}_{0i0j}=\frac{\omega^2\delta_{ij}-q_i q_j}{6M^2 s}\tau.
$$
The transverse components retain the pole. Homogeneous gravitational waves at $s=0$ cannot cancel it on open timelike shells. This is a formal contradiction for the demanded spectrum, not a large numerical prediction for an instrument.

## Which changes suffice?

* **VERIFIED derivative escape.** For scalar white w take $T_{ab}=(\eta_{ab}\Box-\partial_a\partial_b)w/M^2$. Conservation is identical and the trace power vanishes as $s^2$. It changes the large-scale source. For a smooth normalized window of size L the trace rms scales as $L^{-4}$ if $S_w=M^4$, instead of $M^2/L^2$.
* **VERIFIED preferred-frame counterexample.** For nonzero q set $T_{00}=T_{0i}=0$, $T_{ij}=(\delta_{ij}-\hat q_i\hat q_j)\tau/2$. This bounded spatial projector is conserved with the same trace and yields $R^{(1)}_{0i0j}=\hat q_i\hat q_j\tau/(2M^2)$ off shell. It uses instantaneous spatial inversion and a distinguished frame. At exactly zero q, isotropic spatial stress $\delta_{ij}\tau/3$ is possible. Prescribing only homogeneous noise also changes the spatial spectrum. Neither alternative fixes independent traceless waves.
* **VERIFIED finite-time alternative.** For a preferred ideal radiation recipient with total energy perturbation ρ and isotropic pressure $(\rho+\tau)/3$, conservation yields $\ddot\rho+\omega_s^2\rho=-\omega_s^2\tau$ with $\omega_s=q/\sqrt3$. Starting at rest, the retarded kernel is $-\omega_s\sin(\omega_s t)$ for positive t. The equal-time density spectrum per spatial mode is $S_\tau\omega_s^2[t/2-\sin(2\omega_s t)/(4\omega_s)]$. At one and ten sound periods it is π and 10π in units of $S_\tau\omega_s$. Sending the initial time to the infinite past fails. This assumption must be retested with expansion and dissipation.

## Exploratory causal relaxation

**CONDITIONAL rival.** Pick a physical rest frame, $T^{00}=\rho,\ T^{0i}=j_i,\ T^{ij}=\delta_{ij}(\rho+\tau)/3+\pi_{ij}$ and impose total conservation. Take one trace-free shear relaxation rule with $r>0,\ 0<\gamma\le1$,
$$
(\partial_t+1/r)\pi_{ij}
=-\gamma\left[\tfrac12(\partial_i j_j+\partial_j j_i)-\delta_{ij}\nabla\cdot\mathbf j/3\right].
$$
This adds a response time and dimensionless transport coefficient without rescaling the count. The noise drives only longitudinal modes from quiescent data. Write $Y=3\hat q_i\hat q_j\pi_{ij}/2$, $U=\dot\rho$. Then
$$
\dot U=-q^2(\rho+\tau+2Y)/3,\qquad
\dot Y=\gamma U-Y/r .
$$
The characteristic polynomial is $(3z^2+q^2)(z+1/r)+2\gamma q^2z$. It is strictly stable at q>0 by the cubic Routh–Hurwitz criterion and the longitudinal front speed is $\sqrt{(1+2\gamma)/3}\le1$. Unforced transverse modes propagate at $\sqrt{\gamma/2}$ and pure shear components relax. A thermodynamic reservoir for this constitutive rule is **UNRESOLVED**.

**VERIFIED conditional bound.** Set the uniform energy mode to zero. For each q>0 the [Lyapunov identity](audit.py) gives the unique stationary density spectrum
$$
S_\rho(q)=\frac{S_\tau}{\gamma}\left(\frac1{4r}+\frac{r q^2}{12}\right)
\ge \frac{S_\tau q}{2\sqrt3}.
$$
In a bare linear Einstein calculation, average $G^{(1)}_{00}=\rho/M^2$ with the spatial Fourier window $e^{-q^2L^2/2}$. Integrating over $d^3q/(2\pi)^3$ and using $S_\tau=16M^4$ gives
$$
L^4\,{\rm Var}(G^{(1)}_{00,L})=
\frac{L/(2r)+r/(4L)}{\gamma\pi^{3/2}}
\ge \frac1{\sqrt2\,\pi^{3/2}}.
$$
Even at optimal $r=\sqrt2 L,\gamma=1$, the dimensionless rms is at least .35635. From $G^{(1)}_{00}=2\nabla^2\Psi$ the scalar spatial potential filtered by $(qL)^2e^{-q^2L^2/2}$ has rms at least .17817. There is no parametric weak-field limit in this stationary closure. This is an equal-time warning. It assumes white power throughout the relevant modes, infinitely long preparation, negligible metric feedback and a flat background. It is neither a bound after temporal averaging nor a theorem about finite-age FRW, general quantum matter or all conserved sources.

**VERIFIED replay.** Run bash replay.sh with SymPy 1.14, python-flint .9 and z3-solver 4.15.4. Nine Z3 exclusions test cleared implications. Symbolic algebra verifies trace, divergence, tidal response and the stationary covariance. The positivity, symmetry, integration and scope arguments are analytic. [Design](protocol.md) and [extension](extension.md) were separately hashed.
