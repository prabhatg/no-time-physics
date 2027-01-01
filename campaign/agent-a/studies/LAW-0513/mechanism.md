# From counted exchanges to a Hubble prediction

[Protocol](gate.md) · [Independent estimator audit](review.md) · [Count code](counts.py) · [Checks](counts.log) · [Scoring](forecast.md)

The conjecture is that the six senses of a three-axis exchange have **one common multiplicity** in transport, in the gravitating matter budget and in the angular distribution of radiation. Fix one visible matter sector. Assign equal late-time mass density to the six sectors, with the other five cold and electromagnetically silent. For optical radiation assign six independent, equally weighted complex amplitudes to the output in one direction. There is no continuous Hubble offset or chosen radiation strength. The sector and radiation identifications are postulates. In particular, six momentum directions of a single particle do not imply six different gravitating species. The calculations below test whether making that identification works.

## 1. A clock, address and inertia in count units

This is an exploratory realization of the kinematics in the protocol. The cosmological coefficients were frozen before choosing this particular unitary. Consider an oriented incidence network with three commuting generators of translation and their inverses. It supplies topology, signs and the ability to identify the same vertex on a return. Each scattering maps six incident amplitudes to six outgoing amplitudes. The output at a port is the input at the next incidence in that direction. One can sum amplitudes of histories with the same endpoint and the same number N of interactions. A Fourier label conjugate to N is a phase per event. It need not be supplied in seconds. Operations on disjoint links within a layer commute. A comparison at the same N does impose a grading. A coherent counter recording only N can preserve interference between equal-length paths, but it cannot also distinguish all intermediate paths. Different lengths require a counter reference or a rule for their coherent sum.

For a classical record of one oriented path let $n_{i\pm}$ be its directional counts. Its address is $X_i=n_{i+}-n_{i-}$, and $N=\sum_{i,\pm}n_{i\pm}$. The shortest word to the address has length $\sum_i|X_i|$. A round-trip contact count can define a radar range after subtracting turnaround delays. Internal turns can add two events at fixed address. Reordering a list of counts can preserve both endpoints while changing the contact record. A star and an atomic transition have no reason yet to count the same N. No thermodynamic arrow follows from the reversible map.

Along one axis choosing equal null increments gives $T=n_++n_-$, $X=n_+-n_-$, and

$$
T^2-X^2=4n_+n_- .
$$

Independent rescalings $n_+\mapsto r n_+$, $n_-\mapsto n_-/r$ preserve the product where defined. On positive continuous counts any continuous invariant of this rescaling depends only on the product, since the action is transitive at fixed product. Positive homogeneity of degree one and rest calibration then give the unique $2\sqrt{n_+n_-}$. Even this uses a symmetry and a calibration. Integer counts admit only some rescalings. This is a candidate interval on one ray pair, with speed one in step units. It is different from the isotropic long-wave cone below. A connected graph without edge labels need not even pick out those pairs.

**Coherent dispersion.** In six-dimensional port space let P project onto the uniform vector s, R exchange opposite ports, $B=(I-R)/2$ project onto odd combinations and $A=I-P-B$. With dimensionless phase angle θ define

$$
C=e^{-i\theta}P+e^{i\theta}B-A,\qquad
U(k)=e^{-iK}C,\qquad
K=\operatorname{diag}(k_x,k_y,k_z,-k_x,-k_y,-k_z).
$$

The three projectors are orthogonal, so each event preserves probability. The phase accumulated per event can be compared to a reference by interfering branches with different turn phases. For $\theta=0$ the linearized positive-unit-eigenvalue subspace is P+B. K maps s to an odd vector of norm $|k|/\sqrt3$, and its projection has only that off-diagonal block and its adjoint. Hence two branches have linear phases $\pm |k|/\sqrt3$ and two have no linear term. The graph's maximal one-link speed and the linear wave speed are different. The two long-wave branches have no demonstrated Maxwell polarizations.

For $0<\theta<\pi/2$ the eigenvalue $\lambda=e^{-i\theta}$ at k=0 is simple. For $\mu=e^{i\theta}$, $v=s^\dagger K^2s=|k|^2/3$ and $s^\dagger Ks=0$. The quadratic eigenvalue correction is

$$
-\lambda v/2-\lambda\mu v/(\lambda-\mu)=-i\lambda v\cot\theta/2 .
$$

The first term is the direct quadratic shift and the second comes from the odd subspace. Inversion removes odd powers at this isolated eigenvalue. Thus the phase and inverse curvature give

$$
\epsilon=\theta+|k|^2\cot\theta/6+O(|k|^4),\quad
m_{\rm count}=3\tan\theta,\quad
\frac{E_0}{m_{\rm inertial} c_{\rm wave}^2}=\frac{\theta}{\tan\theta}.
$$

One way to measure curvature is to compare phase at opposite small translation eigenphases and zero, divided by their squared phase separation and event count. A step pitch ℓ, duration τ and phase-action conversion ℏ would give $m_{\rm inertial}=3\hbar\tau\tan\theta/\ell^2$, $E_0=\hbar\theta/\tau$ and $c_{\rm wave}=\ell/(\sqrt3\tau)$. The zero of quasienergy needs a reference and is defined modulo a full turn. At θ=.2 the ratio is .98663, tending to one only as θ tends to zero with the curvature limit taken first. The code diagonalizes the six-by-six unitary along two directions and three decreasing momenta. A second coin at θ=.5 has the same counts and a ratio .91524. Affixing the same time τ to every event gives a conventional timed walk with identical records. This demonstrates a relative inertia, with neither an electron nor a universal mass law. Compare [multi-dimensional quantum walk dispersion](https://doi.org/10.1088/1367-2630/15/7/073041) and [Dirac walks](https://pmc.ncbi.nlm.nih.gov/articles/PMC4868993/).

## 2. Absolute expansion and apparent distances

Gravity is imported through the flat Friedmann constraint. Assign one component the independently inferred baryon mass density $\omega_b=\Omega_b h^2$ in critical-density units for 100 km/s/Mpc, where $h=H_*/100$ in those units. The six equal populations have $\omega_m=6\omega_b$. Supply $\Omega_m$ from a relative distance fit leaving the sound horizon times h free. Then

$$
H_* =100\sqrt{6\omega_b/\Omega_m}\ {\rm km\,s^{-1}\,Mpc^{-1}}.
$$

The rate is absolute **conditional on** the BBN density standard, G, photon temperature, nuclear reaction rates and cosmological assumptions. These supply an external clock and length conversion. The construction has no independently generated vacuum density or evolution equation for the order. Sector equality requires new initial conditions. Relabeling a single cold fluid into five components costs no new observable at linear order.

**Optical transfer.** Write $G_s=\sum_{i=1}^6|z_i|^2/6$ with unit-variance independent circular complex Gaussians fixed for the source and observation direction. Then $G_s$ is gamma with rate and shape 6. This is the statistics of ideal incoherently combined speckle powers, a familiar optical model, see [Goodman](https://doi.org/10.1364/JOSA.66.001145). A stellar emitter normally has enormous additional mode averaging. The conjecture specifically requires disorder shared across emission times and optical passbands to avoid it. Achromaticity is crucial to the test. No ordinary optical coherence of an entire star is inferred.

The mean gain is one. To enforce exact total power and zero net radiative momentum, choose J equal-solid-angle pairs, copy intensity to the opposite direction and divide by the sample mean over pairs. The marginal is J times a beta variate with shapes 6 and $6(J-1)$. Its mean log loss is $\psi(6J)-\psi(6)-\ln J$, with log variance $\psi_1(6)-\psi_1(6J)$. The gamma law is the large-J limit. A normalized output vector can be the first column of a unitary for one populated input. Neither that embedding nor the graph symmetry fixes the random distribution or supplies a broadband mixing mechanism. The angular pattern is set at the source or in shared initial conditions so no remote detector must signal backwards.

For k independent unit-mean exponential powers averaged together write $b_k=-\mathbb E\ln G=\ln k-\psi(k)$. Since $m_{\rm app}$ shifts by $-2.5\log_{10}G$, a calibrated source in a **near** region is dimmer on average in magnitudes. Standardizing its luminosity accordingly makes an averaged distant candle seem closer. A geometric anchor fixes the near distance. If the same offsets cancel in every intermediate host, the far modulus shifts by $(2.5/\ln10)(b_{\rm far}-b_{\rm near})$. Thus the geometric central reading of the Hubble rate is

$$
H_{\log}/H_*=\exp[(b_{\rm near}-b_{\rm far})/2] .
$$

Averaging fluxes at fixed true distance first instead predicts unity. This is a difference in the order of measurement and averaging. It needs neither mean photon loss nor a change of units. [Kaiser and Peacock](https://arxiv.org/abs/1503.08506) discuss the distinction between flux conservation and distance biases for lensing. Their lensing mechanism differs from the proposed decrease of fluctuations with distance.

The large-distance limit assumes many equally weighted incoherent angular samples. A concrete stress in the protocol increases the block count by one per completed equality length. Such smoothing needs additional incoming directions, extended apertures or coupling to other beams. Free propagation of one ray cannot do this. In fact if $G_f$ is a positive forward gain with $\mathbb E[G_f\mid G_a]=G_a$, conditional Jensen gives $\mathbb E\ln G_f\le\mathbb E\ln G_a$ and **the opposite sign or zero**. A deterministic copy of the same pattern also gives zero. The desired sign requires breaking that conditional-mean law. Mixing with a reservoir of independently prepared beams is one way to break it. Preserving images and delays under that mixing is a further unproved premise.

## 3. What was actually unified?

The three uses of six share a label count. One cannot infer the matter occupancy or optical density matrix from the unitary. Changing either while holding the unitary fixed is an explicit independence test. The interval, dispersion and optical average are dimensionless. They can be studied without a laboratory clock in the equations for one directed path, yet the observer still needs a phase preparation, a reference, a rule for which events to compare and records. Changing ℓ and τ together leaves count data and the wave speed fixed while changing the inferred mass. Neither angle, spatial dimension, an absolute age, a microscopic event frequency nor nonlinear gravitational response has been derived.
