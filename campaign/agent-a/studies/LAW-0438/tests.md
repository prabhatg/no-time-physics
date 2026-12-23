# From moving copper to moving planets

[Constants, equations and numerical checks](mechanism.py) · [Output](mechanism.log) · [Moving bodies](test.py) · [Output](test.log) · [Lab decision](lab.md)

## The old heating conflict changes form

The [0437 copper and germanium comparison](../LAW-0437/data.md) used white noise through angular wave number $K=5\times10^{11}$ per meter. Reuse that band solely for comparison. The H spectrum has no such cutoff. For weak coupling and an upward internal angular frequency $\Omega$ in matter moving at V, the energy deposited in the reservoir per exchanged quantum is $\hbar\omega=\hbar(kV\mu-\Omega)$, with $\mu$ the angle cosine. Positive frequencies can extract translational work, even when the incident reservoir is cold. Negative frequencies require bath emission. Use the unsymmetrized spectrum, divided by $f\hbar\chi_N$,

$$
R(x)=\frac{2\operatorname{Im}H(x,y)}{f(1-e^{-2x/f})}.
$$

A bound for an isotropic ground-state absorber follows without fitting a phonon spectrum. Put $B=kV\tau$. At fixed k and transition the angular average integrates R over an interval of length $2B$ ending at or below B. On the entire negative axis the integral is at most $\pi/2$ by $e^z-1\ge z$ and the full dispersion sum. On $0<x<B$, $|h|\le1$ and $1/(1-e^{-z})\le 1+1/z$ bound the integral by $(\pi/4+1/f)/(1-2V^2/c^2)^2$. The resulting upper bound is $A/(2B)$ with $A=3.35506$. The negative-frequency part includes scalar resonances.

For nonrelativistic masses with position-dependent interactions, the energy-weighted density sum from the double commutator is $\sum_n(E_n-E_0)|\langle n|\tilde\rho(k)|0\rangle|^2=M\hbar^2 k^2/2$ after angular averaging. Each term is nonnegative. The white reference has radial weight $k^2dk$ after multiplying by $\chi_N$ and the mode measure. Hence

$$
\frac{P_{\rm band}}{M}\le\frac{f\hbar G K^3}{3\pi}
\frac{3A}{4KV\tau}
=0.000907\ {\rm pW/kg}\quad\text{(rounded up)}.
$$

At the reference speed this replaces 93.46 pW/kg in that band. It is an upper bound under ground-state, isotropic transition strength per frequency or full orientation averaging, equilibrium, weak coupling and no nonlinear amplification. A cold crystal can have occupied phonons and an anisotropic structure factor. The estimate neither certifies its total heat nor integrates arbitrarily high k. A temporal response alone does not settle the ultraviolet problem. At 1 MeV the largest wind transfer in the band is 121.71 eV. The minimum thermal exponent for direct excitation is $4.26\times10^9$ and $|\omega|>10cK$, far from the wave pole. The old white photon yield does not carry over. Higher k, electromagnetic matrix elements, backgrounds and multistep transfer require separate calculations. No detector likelihood follows from these bounds.

## A new energy loss

For a rigid translating profile the source samples $\omega=\mathbf k\cdot\mathbf V$. The force along motion is negative by passivity. To first order write $\mathbf a=-D\mathbf V$ with

$$
D_{ij}=\frac{4\pi G\tau}{M}\int\frac{d^3k}{(2\pi)^3}|\tilde\rho|^2\,\frac{k_i k_j}{k^2},
\qquad \mathrm{tr}\,D=\frac{4\pi G\tau}{M}\int \rho^2\,d^3x .
$$

The trace follows by Parseval. It is shape independent for a uniform solid with voids. A single torsion channel need not measure the trace. For a spherical uniform body $D=\gamma I$, $\gamma=4\pi G\tau\rho/3$. Cross traces vanish for disjoint densities. The continuous solid approximation has to hold where the spectrum contributes. In a dense body the coherent mechanical power exported per kg is about $2.41\times10^{-7}$ W at the reference speed. This is work lost to the medium. Counting it as crystal heat would give the wrong calorimeter reading.

**Finite speed.** In the near zone the memory weights are half instantaneous and half a delay with density $t e^{-t/\tau}/\tau^2$. The retarded force on the body is attraction to earlier shifted copies. Corrections from the full wave term to the dissipative integrand are bounded in relative magnitude by $(1-2V^2/c^2)^{-2}-1<6.2\times10^{-6}$. For inner radius a and outer radius b let $C(s)$ be the density autocorrelation at displacement s. The force magnitude from a shifted copy is $4\pi G s^{-2}\int_0^s C(z)z^2 dz$ by spherical symmetry. Before any surface crossing,

$$
C(s)/\rho^2=4\pi(b^3-a^3)/3-\pi(a^2+b^2)s+n\pi s^3/12,
$$

where n is one for solid and two for hollow. Integrating with the above weight, writing $\ell=V\tau$, gives acceleration magnitude

$$
\gamma V\left[1-\frac{27\ell(a^2+b^2)}{16(b^3-a^3)}
+\frac{15n\ell^3}{8(b^3-a^3)}\right].
$$

The omitted polynomial tail starts beyond 2,600 lag lengths for the specified hollow sphere, even farther for the solid. The code separately integrates exact ball intersections to 60 lag lengths. It agrees to $10^{-11}$ in the factor. The finite-speed formulas assume smooth macroscopic material densities. The model supplies no microscopic form factor for an arbitrary real crystal.

## Retrospective astronomical test

Under universal continuation to smooth spherical planets, $\gamma\ge4\pi G\tau\bar\rho/3$ at linear order by Cauchy–Schwarz. For steady translation even retaining only $0\le kR\le\pi$ gives at least one third the uniform benchmark up to small propagation corrections. Indeed $|\tilde\rho|\ge M\sin(kR)/(kR)$ there by positivity and monotonicity of sinc. This integrates to $M^2/(4\pi R^3)$ in the Parseval measure. The remaining modes oppose steady motion. A bound on steady drag alone does not bound the velocity derivative for arbitrary dispersive models.

For Earth take the uniform smooth benchmark. In an isolated Kepler pair the constant wind difference averages to zero work over a closed orbit. The relative orbital velocity term has coefficient $(M_\odot\gamma_E+M_E\gamma_\odot)/(M_\odot+M_E)$, closely approximated by $\gamma_E$. Use $\langle v^2\rangle=GM_\odot/a$ and energy $-GM_\odot/(2a)$. Then $\dot a/a\simeq-2\gamma_E$. The Sun's retarded cross tide scale $2GM_\odot\tau/a^3$ is about $1.11\times10^{-25}$ per second. Uniform Earth density 5514 kg/m³ yields $\gamma_E=2.16\times10^{-18}$ per second, or **−20.4 m/year** in semimajor axis. This is a secular orbital element, distinct from the changing instantaneous Earth–Sun distance.

[Pitjeva & Pitjev, table 4 and Eq. 9](https://arxiv.org/pdf/1108.0246) report small positive inner-planet trends and a fitted solar gravitational parameter fractional change of $(-5.04\pm4.14)\times10^{-14}$ per year (3σ). The latter is a different estimator and cannot be used as a Gaussian error on drag. Their table's printed time unit is not needed for this sign comparison. The predicted shrinkage is in severe conflict on this continuation. Reject the unscreened benchmark as a viable universal law. A calibrated exclusion would require refitting ephemerides including the Sun, Moon, source structure, the even preferred-frame terms, other forces and correlated nuisance parameters. A compensating interaction would have to be specified independently. The scalar is already inadequate as a general relativistic completion.

## How far the exclusion travels

Any normalized nonnegative delay kernel with mean τ and third moment $m_3$ has $\operatorname{Im}h/\omega\ge\tau-\omega^2m_3/6$ since $\sin z\ge z-z^3/6$ for positive z. Thus short positive memories share the long-wavelength problem. The slope does **not** fix the bandwidth. A causal passive counterexample is

$$
h_b=1-w+w/(1-i\omega b)^2,\qquad w=\tau/(2b),\quad b>\tau/2 .
$$

It has the same zero-frequency force and dephasing at every nonzero k. A local completion replaces $|p-q|^2$ by $\alpha|p-q|^2$ with $\alpha=w/(1-w)$, sets the wave kinetic coefficient to $1+\alpha$ and uses $D_q=1-2i\omega b/(1+\alpha)-(\omega b)^2/(1+\alpha)$ in $D_q q=p$ with correspondingly rescaled positive inertia and line impedance. Choose $b=0.1\,{\rm m}/V$. Isolated 1 and 2 cm solid spheres retain just 0.000941 and 0.005134 of the linear drag. The code evaluates the full overlap including the exterior point-mass tail for this rival. Cross torques must be recalculated at that length. Its normalized loss $\operatorname{Im}h_b/(\omega\tau)$ equals 1/4 at 589 kHz, where H's near-zone value is almost one. This extra scale defeats inference from the lab calibration. The example still fails at planetary scales. No rescue was fitted.
