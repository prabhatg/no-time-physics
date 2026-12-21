# Which equilibrium transfers need subtraction constants?

[Pre-evaluation ledger](subplan.md) · [Exact and Arb calculations](sub.py) · [Scores](sub.log) · [Clamped apparatus rivals](qft.md)

**A spectrum determines a dispersive part. To turn it into a response one must specify the source, the measured quantity and the ultraviolet condition.** Even a response reconstructed exactly in measurement units need not determine the interaction that calibrated those units.

## Count at fixed conventions

Work in 3+1, $c=\hbar=1$, with $z=(\omega+i0)^2-|\mathbf k|^2$ in a Lorentz-invariant vacuum. For a reciprocal oscillator use $z=(\omega+i0)^2$. In a medium the two arguments need not combine. These counts refer to the specified kernels, not arbitrary frequency-dependent instruments. Take a positive discontinuity convention $\rho(s)=\operatorname{Im}R(s+i0)/\pi$. Assume analyticity off the positive real cut and poles, Hermitian analyticity, and enough decay of $R(z)/z^N$ on the large circle. For a threshold above zero write

$$
 R(z)=\sum_{j=0}^{N-1}c_j z^j+z^N\int_{s_0}^{\infty}\frac{d\Sigma(s)}{s^N(s-z)},\qquad
 d\Sigma=\rho(s)ds+\text{pole weights}.
$$

For a massless cut subtract at a spacelike point $z_*<0$ instead, replacing the powers of z and s by powers of $z-z_*$ and $s-z_*$. Isolate zero-mass poles before extrapolating. Positivity holds for a physical operator measured against itself or a positive matrix of conjugate observables. An off-diagonal entry, inverse kernel or gauge-fixed propagator does not in general have a positive scalar measure. A tail like $s^p$ requires $N>p$ for ultraviolet convergence. Logarithms at equality and allowed local terms can change the count. A zero-frequency experiment at fixed $\mathbf k$ probes $z=-|\mathbf k|^2$. A zero-momentum expansion at $z=0$ is different.

|Kernel, with stated asymptotic law|N|Does the spontaneous spectrum fix its static value?|
|---|---:|---|
|Matter stress projection entering the inverse metric kernel, $z^2\log(-z)$|3|No. The Einstein term is a slope. The background equation also needs a vacuum one-point term.|
|Canonical physical scalar exchange decaying at infinity, including both probe normalizations|0|Yes for a finite static limit. No absolute matter charges from the field's autocorrelation alone.|
|Illustrative perturbative scalar self-energy growing as $z\log(-z)$|2|No. Mass and kinetic matching remain.|
|Reciprocal clock readout with a constant direct term and a decaying commutator response|1|No. With the direct term independently excluded, N=0 and the retarded part is fixed.|
|Dimensionless photon vacuum polarization after factoring the transverse tensor, one-loop logarithm|1|No. Fix charge at a reference scale. The forbidden photon mass is a separate constraint.|
|Connected QCD trace correlator with four-derivative contact terms allowed|3|No. At fixed order three are needed. For the specified running tail two suffice for convergence if the quadratic contact is fixed separately.|

## What the constants mean

**Gravity.** Contract the metric twice with transverse traceless test polarizations at fixed direction, leaving the full dimension-four power of momentum in the projection. E.g. for a conformal matter sector with nonzero stress two-point coefficient the large-s tail scales as $s^2$. In a local derivative expansion through four derivatives the scalar coefficient of the inverse gravitational response contains a constant, a term proportional to $z/G$ and a quadratic curvature term. Tensor normalizations and signs depend on the action convention. The constant cannot be varied at fixed flat solution without enforcing the tadpole equation. An additive volume term shifts vacuum stress without changing the connected fluctuations at fixed metric. A finite Einstein term changes the slope without changing the absorptive matter spectrum. Flat-space Ward identities alone leave that option. In a toy gapped spectrum $\rho=s^2$ above 1 the triply subtracted remainder at −1 is $-\log 2$ for every value of the slope. This is not the graviton propagator itself. If a fully normalized dynamical massless pole can be measured, its residue can carry the coupling. That requires dynamical geometry data and known vertices. The [0324 contact](../LAW-0324/README.md), [0352 improvement](../LAW-0352/README.md) and [0364 census](../LAW-0364/README.md) obstructions persist. Compare [Martín and Verdaguer](https://arxiv.org/abs/gr-qc/0001098) and [Hu and Verdaguer](https://arxiv.org/abs/0802.0658).

**Scalar force.** With $R_{ij}=g_i g_j/(m^2-z)$, a fully normalized source–target spectrum contains its residue. At zero frequency its Fourier transform gives $g_i g_j e^{-mr}/(4\pi r)$, with potential sign fixed by the interaction. The zero-four-momentum value $g_i g_j/m^2$ is not a dimensionless fifth-force strength. For a massless mediator this limit diverges. Measuring the canonically normalized field alone gives the propagator but leaves both vertices free. Adding a polynomial gives spatial contacts, which drop out at strictly separated, nonoverlapping probes. By contrast a self-energy inserted in the inverse propagator changes the pole itself. A fermion loop with dimensionless Yukawa coupling has the leading powers of z and its logarithm quoted above by dimensional counting and the two-body cut. [0375](../LAW-0375/cut.md) shows how more than one spectral component can appear.

**Clocks and masses.** Write a readout as $Y=Y_0+b f$ to linear order in the applied scalar control f, with a separate dynamical response of $Y_0$ to $-fB$. For a bounded finite system the latter decays at high frequency. The independent b survives. In a doublet with Hamiltonian $H(f)=\Delta(1+b f)\sigma_z/2$ all zero-source clock transition spectra at the same Δ coincide for arbitrary b. Its logarithmic slope is b by direct differentiation. Measuring correlations of the normalized source operator $-\partial_f H$ as well would add information about b. In the worked pole-plus-contact control $R(z)=2/(4-z)+c$ the choices c=0 and 1 give DC values 1/2 and 3/2 but both give $R(-1)-R(0)=-1/10$. Exact pole locations in a common frequency unit can give a rest-mass ratio if the species are identified, dispersion and common action unit are known, and both poles are visible. That measures a ratio. It does not derive a Yukawa coupling. A thermal zero line can affect the isothermal limit separately, as in [the conserved-label experiment](qft.md).

## Photon check with two independent representations

For one Dirac species of unit charge, with positive spectral sign and the electromagnetic coupling included,

$$
 \rho(s)=\frac{\alpha}{3\pi}\left(1+\frac{2m^2}{s}\right)\sqrt{1-\frac{4m^2}{s}}\ \ (s\ge4m^2),
 \qquad
 \Pi(z)-\Pi(0)=\frac{2\alpha}{\pi}\int_0^1 x(1-x)\log\frac{1}{1-zx(1-x)/m^2}\,dx .
$$

The cut follows by taking the discontinuity of the log over its negative-argument interval. See [Eq. 29 of this Euclidean calculation](https://arxiv.org/pdf/1310.5160), with the opposite sign and charge factor removed there. Gauge invariance fixes the transverse structure and forbids a photon mass. An added Maxwell term shifts the remaining dimensionless constant. On-shell subtraction sets the renormalized scalar function to zero at zero argument **by convention**, with the measured low-energy charge as input.

In units $\alpha/\pi$, expand in $z/m^2$. For n≥1 the spectral moments after $u=\sqrt{1-4m^2/s}$ and the Feynman-parameter moments respectively are

$$
 \frac{1}{3\cdot4^n}\int_0^1 (3-u^2)u^2(1-u^2)^{n-1}du
 =\frac{2[(n+1)!]^2}{n(2n+3)!}.
$$

The program compares the first 48 coefficients exactly. At $z=-m^2$ successive magnitudes have ratio at most 1/4. The omitted absolute tail is below $5.51\times10^{-33}$ in these units. The slope is $\alpha/(15\pi m^2)$ and the scaled shift is −0.0604295428377710463. The shape prediction is conditional on mass, charge and particle content.

## QCD trace check

Take $\Theta=T^\mu_{\ \mu}=\beta(g)[G^2]/(2g)+\sum_q(1+\gamma_m)m_q[\bar q q]$ up to vacuum, equation-of-motion and scheme conventions for the renormalized operators. Running and the trace identity constrain this combination. They do not make its vacuum expectation an output of a connected noise measurement. A low-energy theorem can relate a subtraction to a condensate with specified operator and contact conventions. It then needs that additional input.

At fixed nonzero coupling the gluonic spectral power is $s^2$ up to logarithms, as in [Jamin](https://arxiv.org/abs/1202.1169). In the massless asymptotically free leading-log model the anomaly coefficients yield an extra factor proportional to $1/\log^2(s/\Lambda^2)$. At $z=-1$ in units $\Lambda^2=1$, the two-subtraction tail for unit coefficient beyond $e^L$ is bounded by $\int_{e^L}^\infty ds/(s\log^2s)=1/L$. A polynomial $c_2 z^2$ has no discontinuity and violates the required large-circle falloff for two subtractions. Consequently improved convergence does not by itself select that finite contact. Compare [Procházka and Zwicky, Sec. 3.2](https://arxiv.org/abs/1611.01367) on resummation and the reduced dimensionless coefficient. No leading-log continuation through the low-energy strong region was used.

## Exploratory held-out comparison free of three local terms

At four distinct spacelike points $z_i$, the third divided difference of R cancels every polynomial through degree two. The pole identities in [sub.py](sub.py) leave

$$
 [z_0,z_1,z_2,z_3]R=\int\frac{d\Sigma(s)}{\prod_i(s-z_i)} .
$$

This is positive semidefinite for a positive conjugate-channel spectrum. Its null space contains exactly the directions with zero spectral weight almost everywhere, since all denominators are positive. At −1,−2,−3,−4, a pole at 1 with vector (1,2) gives determinant zero. Adding a pole at 4 with vector (3,−1) gives determinant 7/28800, independently of the test polynomial. This generalizes the contact cancellation in a limited way. It predicts a finite difference if the integrated spectral weight has been measured, or enables a fourth measurement after three subtraction calibrations. It does not reveal the discarded coefficient of z and cannot determine G. Repeated poles or continua need not count particles.

All checks are conditional on supplied frequencies, wave numbers, action normalization, spectral projection, response vertices and ultraviolet class. A fundamental metric yielding the same records remains viable. Durations and lengths here come from supplied frequency and momentum standards.
