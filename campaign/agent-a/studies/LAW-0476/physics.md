# A reciprocal test of the new interaction

See the [frozen extension](extension.md). This is a proposed effective theory, with no observed signal. Unlike simply inserting a spin shift into a static spectrum, this model has a dynamic carrier, a source, a reciprocal force and a second measurement that cannot be adjusted independently.

## How compression sources a spin shift

Write $D=\dot\theta+\beta\,\nabla\cdot\dot u$. Vary the action in a periodic body, or use boundary data that account for all surface work. Neglecting weak probes,

$$
 \ddot\theta-v^2\nabla^2\theta=-\beta\,\nabla\cdot a,\qquad
 \rho a=\nabla\cdot\sigma_{\rm elastic}+I\beta\nabla\dot D,\quad a=\ddot u .
$$

Both terms on the right of the material equation are divergences. The conserved bulk energy is the sum of both positive kinetic terms and both gradient or elastic energies. Multiplying the two equations by their velocities and integrating makes the exchange terms cancel. Add the probe Hamiltonian and its reaction source when reading out, include driver work and heat in a lossy device. Translation invariance gives momentum balance in the closed homogeneous problem. The background and supports can exchange momentum with an open sample. No net energy is obtained by cycling a phase.

For a measured mode away from resonance, the retarded solution is

$$
 c^2\nabla\theta(q,\omega)=
 {P_L(q)a(q,\omega)\over 1-(\omega+i0)^2/(v^2q^2)},\quad
 P_L={qq^T\over q^2},\quad q\ne0 .
$$

An incompressible shear gives zero. Rotating the wavevector at fixed drive and readout direction produces a squared cosine in the quasistatic regime. The pole prescription matters. There is no instantaneous long-distance projection. Uniform rigid translation at q=0 does **not** give a bulk prediction of the static terrestrial signal. That boundary condition was supplied separately. The same model on a fundamental background gives both predictions.

The squared kinetic term keeps the Fourier kinetic determinant equal to ρI. Setting $s$ to the uncoupled longitudinal speed, the squared phase speeds $y=\omega^2/q^2$ solve

$$
 (s^2-y)(v^2-y) = \delta v^2 y,\qquad \delta=I\beta^2 q^2/\rho.
$$

Both roots are positive, with product $s^2v^2$. The smaller gives the measurable quantity $\delta=(s^2-y)(1-y/v^2)/y$. The faster root grows without bound at high q. A relativistic completion and a cutoff are missing. Retain only a band with small δ and subluminal group speeds. In the small-s limit the fast group speed is about $v(1+2\delta)/\sqrt{1+\delta}$. The dispersion formula is exact for this quadratic continuum only. Independent strain-gradient elasticity can imitate or cancel the slow dispersion. The ordinary elastic baseline must be constrained independently to interpret a test.

## Two weak effects cannot both vanish

For static spin density S in Pauli units, minimizing the energy over the massless phase contributes
$-G\int |P_L S|^2 d^3x/2$ for identical proton probes, where $G=(\hbar c k_p)^2/(Iv^2)$. This follows by completing the square in the longitudinal gradient. For separated probes the real-space tensor is proportional to $\partial_i\partial_j(1/4\pi r)$ with coefficient G, including the appropriate contact term when the supports overlap. Its sign relative to the usual magnetic tensor is opposite for parallel axial charges. Use the magnitude, and the same Fourier and $4\pi$ convention for $M=\mu_0\mu_p^2$. With these conventions the unknown stiffness disappears:

$$
 \boxed{\delta\,{G\over M}
   ={\beta\,\hbar^2 k_p^2 q^2\over\rho\,\mu_0\mu_p^2}
   =4.46276\times10^{-12}.}
$$

At the frozen density and wave number **at least one of the two dimensionless effects must reach 2.113 ppm**. This follows from the product even though either individual effect can be arbitrarily weak in the algebraic model. The speed shift itself is about half the fractional squared-speed shift. The bound concerns the two specified responses in one homogeneous medium. It is conditional on the same I, no independent spin interaction or dispersion counterterm, matched modes and the chosen phase speed. A change to β or to a massive or screened phase changes the test. A dynamical completion does not automatically enforce this product.

**Independent follow-up, selected after calculation.** Map the longitudinal phase velocity versus q and extrapolate the ordinary baseline from independent strain and inertia data. In the same bulk band prepare a modulated proton polarization and measure the longitudinal versus transverse energy response with magnetic geometry, demagnetizing fields, spin density and temperature blinded and calibrated independently. Use macroscopic modes within the cutoff. An atomic-distance potential is outside this derivation. Subtract conventional interaction tensors with a full uncertainty budget. If simultaneous upper bounds on δ and G/M multiply to less than the boxed value, reject this model for every positive I. For example require both upper bounds below 2 ppm. Use one-sided 99.5% upper limits, each estimate plus 0.10 ppm bias allowance plus 2.576 times 0.25 ppm SE. The joint false exclusion probability is at most 1% by a union bound. At zero effects, even the adverse bias leaves over 99.99% projected rejection power. These tolerances are **requirements**, with no established experimental capability. The dipolar tensor is degenerate with a magnetic calibration error. No discovery can be assigned to an uncalibrated residual. Allow a speculative $250k on existing platforms. See [checks](phase.log).

## Main laboratory run

1. Use an achiral, isotropic, proton-rich sample with a narrow spin line and an elastic shear mode. First demonstrate coherence, linear response and mode purity. Use a small localized voxel and a mapped standing or travelling wave. A whole-wavelength average can vanish. At 10 kHz, 100 g requires 0.2484 µm peak motion and longitudinal strain about 7.80 ppm. Map all three components with independent vibrometry. For a finite body solve the retarded boundary problem using measured drive and mechanical boundary conditions, including interfaces. Reject the bulk interpretation unless corrections fit the budget.
2. Fix displacement along the spin-analysis axis. Change propagation from parallel to perpendicular. Record both drive phases, both propagation directions, opposite holding fields and a 90° intermediate direction relative to the longitudinal setting for the shear run. Include a 45° mixed check using the measured mode amplitudes. Reference the sign to **minus** the host acceleration. Extract each in-phase splitting with a calibrated synchronous spin sequence. For ideal longitudinal square-wave refocusing the mean phase rate in cycles/s is $2/\pi$ times the peak Hz. For a resonant transverse drive calibrate the co-rotating factor independently. Recover the peak before testing. A field injection of 15.60 fT peak is equivalent to the predicted compression signal.
3. Randomize 64 paired blocks, keep incomplete attempts and phase failures. Independently validate the Gaussian noise and bias in [the design](extension.md). The latter is only 0.94 fT equivalent. Monitor pickup with nonmagnetic dummy loads, local temperature and pressure, strain shifts, sample displacement through gradients, ordinary spin-rotation coupling and polarization leakage. At fixed acceleration and wavelength, halve the drive frequency with a forced spatial mode. This interaction stays constant to about $1.4\times10^{-10}$ in relative response, whereas a static strain-gradient term scales by four. Reversal of q alone does not eliminate that rival. Changing the mode or medium without calibration invalidates the comparison.
4. The fixed signed compression and absolute shear cuts test zero and the equally accelerated local vector rival. Check the magnitudes against independent intervals too. A common acceleration pickup is rejected by a small shear arm, a longitudinal pickup can still pass. An unqualified sample, extra linewidth, shear-induced vorticity, insufficient isolation or failed injection ends inference. Replicate at another frequency and material before interpreting a residual. At 0.664 µHz even a one-second ideal synchronous phase is only 2.66 microradians. No such spin precision under this drive is established here.

[Spin and inertia](https://arxiv.org/abs/gr-qc/0407015), [acoustic spin rotation](https://doi.org/10.1038/s41467-024-45317-9), [molecular spin-force tests](https://arxiv.org/abs/1203.6894) and [recent geoelectron searches](https://arxiv.org/abs/2607.00200) motivate rival checks. They do not measure this same two-mode product. A microscopic completion extending the field outside the medium would need to confront vacuum force, stellar cooling, parity, EDM, chiral matching and radiative-stability constraints. No general viability or priority claim follows from this comparison.
