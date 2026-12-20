# Is a measured sound speed enough?

[Elastic calculations](ball.py) · [18 responses](ball.log) · [Drive and scattering](exchange.py) · [Energy ledger](exchange.log) · [Stellar comparison](star.md)

## The shared source

Define $T_{\mu\nu}$ by varying the entire matter action with respect to the physical metric. Its trace appears under a local Weyl perturbation $g_{\mu\nu}\to e^{2\sigma}g_{\mu\nu}$. The same variation of the matter determinant controls the [bulk curvature and volume terms](spectrum.md). The key distinction is between the stress at general momentum and its restriction to the light cone.

For a compact scalar improvement
$$
\Delta T_{\mu\nu}=\xi(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)O,
$$
the flat trace is $3\xi\Box O$. At $k^2=\omega^2$ it vanishes. The integrated static charge is also unchanged by a spatial Laplacian. Hence neither the massless outgoing amplitude nor a total static charge can calibrate the ξ in the heat coefficient by this mechanism. A finite-momentum trace response differs by $3\xi(\omega^2-k^2)O$ in these conventions. A massless exchange propagator cancels this factor and leaves a contact response. An independent finite-size or curvature measurement must control other local terms. The [previous spatial improvement](../LAW-0351/matter.md) instead singles out a material rest frame. It survives on the outgoing shell. These two operations cannot be identified.

## Closed elastic limit

Choose an isotropic, stress-free homogeneous sphere, reference radius R, rest density ρ and Lamé coefficients λ, μ, with $\mu\ge0$ and positive bulk modulus. For small strain $e_{ij}=(\partial_i u_j+\partial_j u_i)/2$ use
$$
S_{\rm solid}=\int dt\int_{B_R}d^3x
\left[-\rho+\frac{\rho}2\dot{\bf u}^2-\frac{\lambda}2(\operatorname{tr}e)^2-\mu e:e\right].
$$
This is the quadratic rest-frame limit. A covariant local realization uses comoving labels $X^I$, $B^{IJ}=g^{ab}\partial_a X^I\partial_b X^J$, number density $n=\sqrt{\det B}$ and strain $E=(B^{-1}-1)/2$ in material coordinates. Take minus the integral of $\sqrt{-g}\,n[\rho+\lambda(\operatorname{tr}E)^2/2+\mu E:E]$ over $|X|<R$. Linearize around $X^I=x^I-u^I$. The free boundary follows from variation. The transverse and longitudinal speeds are $v_T^2=\mu/\rho$, $v_L^2=(\lambda+2\mu)/\rho$ in light-speed units. Keep $v_L<1$. This is an assumed material law, with no derivation of the moduli from quark masses.

Use a conserved current of comoving polarizable sites and a Maxwell probe with the material coupling $\int\sqrt{-g}\,n\alpha_E E_a E^a/2$, $E_a=F_{ab}U^b$ in the material frame, in addition to the free Maxwell term. The response and its force follow from the same coupling. Work to leading Born order and extrapolate probe power to zero. In this limit the elastic form factor measures the uniform sites. At finite power one must retain photon momentum, the detector, and the stress of the polarizable medium. There is no calculation here of multiple scattering or dissipative heating.

Let the mode be $\mathbf u=-\nabla\psi/\rho$ in the interior with $\psi\propto j_0(xr/R)-j_0(x)$, using spherical Bessel functions. Set ψ to zero outside. With harmonic time dependence, $\omega=xv_L/R$, $t=v_T^2/v_L^2$. Free radial traction at R requires
$$
x j_0(x)=4t j_1(x),\qquad 0\le t<3/4.
$$
The first positive root is used. The moving edge is essential. In distributional form $\delta T^{00}=\nabla^2\psi$ includes a sheet $-\psi'_R\delta(r-R)$ and integrates to zero. Also $\delta T^{0i}=-\partial_i\dot\psi$. Inside,
$$
\delta T^{ij}=(v_L^2-2v_T^2)\delta_{ij}\nabla^2\psi+2v_T^2\partial_i\partial_j\psi.
$$
Define $B=2v_T^2[\psi-\psi'_R(r^2-R^2)/(2R)]$ inside and zero outside. Both B and its first derivative vanish at the boundary. Using the traction equation one obtains **the completed stress**
$$
\delta T^{ij}=\delta_{ij}\ddot\psi+
(\partial_i\partial_j-\delta_{ij}\nabla^2)B .
$$
The quadratic boundary term compensates for the spatially constant subtraction in ψ. Dropping it introduces a fictitious surface stress. Local conservation holds. For the outgoing massless scalar, using spatial Fourier transforms at $k=\omega$,
$$
\widetilde T=-2\omega^2(\tilde\psi-\tilde B),\qquad
c_{\rm eff}=\tilde B/\tilde\psi .
$$
At zero spatial momentum the integrated spatial trace is $\ddot I/2$, $I=\int r^2 T^{00}d^3x$. Twice integrating conservation by parts gives $\dot I=2\int x_iT^{0i}$ and its derivative gives the trace. Lean checks the final differentiation. The second-moment correction at nonzero k has no corresponding universal coefficient.

**Verdict on Agent B's conjecture.** The scaling is right in this minimal slow solid. The equality fails. At fixed t, $c_{\rm eff}=O(v_L^2)$ as $v_L\to0$ since $B\propto v_T^2$ and the ratio of shape integrals has a finite limit. For $v_L=2\,10^{-5}$ and t of 0, .25 and .4, the respective corrections are 0, $4.94\,10^{-11}$ and $5.80\,10^{-11}$. The pressure-only limit has nonzero sound speed and zero correction. At the same longitudinal speed the shear fraction changes the shape and eigenfrequency. Given the measured fundamental x one can infer $t=xj_0(x)/(4j_1(x))$ in this model. Independently determined shear, radius and longitudinal speed then overdetermine the predicted trace. Neither a universal one-part-per-billion bound for all apparatuses nor an identification of $c_{\rm eff}$ with the local sound speed follows.

The numerical test compares the projected stress directly, including a stable integration by parts of the moving density, to the B expression. It checks elastic potential and inertial energies independently for all 18 cases. A covariant extension with a term proportional to the intrinsic three-curvature of rest slices times a material scalar can contribute a spatial improvement at linear order around a flat rest state. Such an extra coefficient is absent by minimal-coupling assumption and invisible in zero-curvature elastic measurements alone. Only stress distributions compatible with the chosen covariant completion are allowed. Weak gravity and small displacement are required for the ball. The stellar test uses a separate perfect-fluid action.

## Preparation, record and resource cost

Write $\mathbf u=q(t)\mathbf f(\mathbf x)$ and $m_{\rm eff}=\int\rho|\mathbf f|^2$. The mode has $H=(p_q^2/m_{\rm eff}+m_{\rm eff}\omega^2q^2)/2$. Quantizing the same q yields spacing $\hbar\omega$. A coherent amplitude with occupation N gives relative displacement noise $1/(2\sqrt N)$ at its turning point and a classical expectation obeying the same equation. A phase-resolved trace requires a prepared phase. A number state has no oscillating one-point function.

A finite Hamiltonian check uses mass-normalized coordinates Q for the mode, one resonant pump and two bath modes. In units of the elastic frequency,
$$
H=(P^TP+Q^T K Q)/2,\quad
K=\operatorname{diag}(1,1,.85^2,1.15^2)+K_{\rm off},\quad
(K_{01},K_{02},K_{03})=(.08,\eta,\eta)
$$
with symmetric entries and all other off-diagonals zero. Start with unit pump momentum. At dimensionless time 20 and η=.03 the fractions in the elastic mode, pump, bath and interaction are .48152, .47632, .01620 and .02596. Energy closes to better than $10^{-9}$ throughout. This is reversible storage, with no demonstrated thermodynamic arrow. Free ringing uses the decoupled mode. Preparing or disconnecting at nonzero interaction energy requires the controller to pay that energy. No identification of the bath with an unobserved sink is used. The finite Hamiltonian is a preparation control. Its spatial stress, a finite-power optical pump, and their outgoing radiation are not modeled as part of the isolated free-mode wave.

**Clock and ruler.** Recover a rest gap from absorption and emission, $2PQ/(P+Q)$ including recoil as in [#744](../LAW-0351/matter.md). A different instrument finds the first zero of $3j_1(qR)/(qR)$ by integrating the uniform scatterer. Hence $q_0R=4.49340946$ and
$$
\omega/q_0=v_L x/4.49340946 .
$$
At $t=.25,v_L=.01$ it gives .00610607 for both R=1 and 2. The scale drops out. The numerical reader scans q without a curvature value and uses the first sign change. This uses a known shape and a local flat, weak-scattering calibration with supplied photon momentum and c. The phase clock uses frequency records and supplied dynamics. A common mass, length and time rescaling remains invisible. No autonomous time origin is selected.
