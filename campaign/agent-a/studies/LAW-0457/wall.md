# How a boundary carries spin and where its energy sits

## Can winding do it by itself?

Start with [0456](../LAW-0456/lump.md), now in an axially wound sector. In units $c=\hbar=1$ write $S_\pm=F(\rho,z)e^{\pm i(n\phi-\omega t)}/2$. The global relative transformation has opposite unit charges. In a static lapse with signature $(-+++)$ and flat spatial slices, the two Noether densities for relative charge and angular momentum about the axis are

$$
j=\omega F^2/N,\qquad T^0{}_\phi N=n\omega F^2/N.
$$

This follows from the canonical angular kinetic term $-F^2(\partial\varphi)^2/2$. Thus $J_z=nQ$ in this single harmonic, a [known result](https://arxiv.org/abs/hep-th/0205157). Regularity requires $F\sim\rho^{|n|}$ near the axis. The gradient energy includes $n^2F^2/(2\rho^2)$. Neither the axial hole nor an outer tail supplies a new surface term in $\int Nj\nabla\ln F$. Both have $F^2\to0$. For $n=0$ the axial area shrinks to zero. A weight $N^{a-1}F^2$ gives $k=a/4$ for the logarithmic phase by integration by parts for every n. Angular momentum is unchanged. [Direct integration](matter.log) tests nine $(n,a)$ combinations with a displaced Gaussian and a smooth exponential lapse. The profiles check identities, not the nonlinear field equation.

Consequently the scalar gate in [review 969](https://github.com/prabhatg/no-time-physics/pull/969) stops here. Quantized integer relative number and integer winding give orbital angular momentum in integer units. A superposition of harmonics need not obey a single winding law. No half-spin, prepared axial projection or nucleon coupling follows. A different field is needed.

## A spinor localized by the same mass sign change for both partners

Test a stronger completion with a real scalar $\Phi$, $m=y\Phi$ and two Dirac fields. The local flat Hamiltonian density is

$$
{\cal H}=\frac{\Pi^2+|\nabla\Phi|^2}{2}
+\frac{\lambda_s}{4}(\Phi^2-v^2)^2+
\sum_{t=\pm1}\psi_t^\dagger
[-i\boldsymbol\alpha\cdot\nabla+\beta m+i\beta\gamma_5 tP]\psi_t.
$$

The gap P is a constant, the same magnitude for both. The complex mass angles $\arg(m+i tP)$ rotate oppositely **through space**. A static texture supplies no periodic time signal by itself. The scalar equation has source $-y\sum\bar\psi_t\psi_t$ and Pauli occupation applies. With no drive and closed boundaries this time-independent Hamiltonian conserves total energy and separate numbers. The scalar and fermion energy balances exchange work $\dot m\sum\bar\psi_t\psi_t$ with opposite signs. An imposed profile instead uses an external holder. Gauge fields, vacuum polarization, the Dirac sea subtraction, a tensor action and dynamical P are outside the one-body calculation. If P can move, the pseudoscalar density also sources it and can distort the solution. A mirror doublet and the mass structure are new inputs. This is an alternative to the scalar Q-ball mechanism. There is no derivation of this Hamiltonian from winding.

For a spherical wall at R take $m=-m_\infty$ inside and $+m_\infty$ outside, or their tanh interpolation. Let $u$ be the lowest positive $j=1/2,\kappa=-1$ state of $H_0$ with eigenvalue $\lambda$. With $\Gamma=i\beta\gamma_5$, $\Gamma^2=1$ and $\{\Gamma,H_0\}=0$. The pair $(u,\Gamma u)$ has Hamiltonian $\lambda\tau_3+tP\tau_1$. The occupied positive level is
$\psi=A u+C\Gamma u$, with real coefficients, $A^2+C^2=1$, $2AC=tP/E$, $A^2-C^2=\lambda/E$, $E^2=\lambda^2+P^2$.
The scalar source of this level remains radial since $\{\Gamma,\beta\}=0$. Direct time evolution is already a Dirac law in a given spacetime. A continuous deformation with a second mass can unwind the sign reversal without closing the gap. Localization is conditional on the profile and conserved tags.

**H20-D postulate.** At the stationary radius only, let the magnitude of the internal mass equal the first surface energy, $P=\lambda$. Then each component contributes half the squared energy. This hypothesis is falsifiable with the spectrum before measuring a dipole. It is an additional scale relation. Opposite signs, stationarity and anomaly cancellation do not enforce it. During mechanical variations P remains constant. Choosing P as a function of R would change the source and pressure.

## Exact probe identity

Use $u=(G\Omega_{-1}, iF\Omega_{+1})^T/r$ with $\Omega_{+1}= -\boldsymbol\sigma\cdot\hat r\,\Omega_{-1}$ and $\int(G^2+F^2)dr=1$. Here F is the lower radial spinor. For magnetic projection $s=2m_j=\pm1$, the angular overlap of $\cos\vartheta$ is $-s/3$. The radial equations are
$G'=G/r+(m+\lambda)F$, $F'=-F/r+(m-\lambda)G$.
Write $B=\int(G^2-F^2)dr=\partial_\delta\lambda[m+\delta]|_0$, and $I=-2\int rGF\,dr$. Direct differentiation gives

$$
(G^2-F^2)'=2(G^2+F^2)/r+4\lambda GF,
\qquad 2\lambda I=2+B .
$$

The second equality follows after multiplying by r, integrating, and checking $r(G^2-F^2)$ at both endpoints. The mixed probability density has a dipole proportional to $4AC\,sGF\cos\vartheta$. Its first moment is $z_\psi=-stP I/(3E)$. Thus the null result in 0456 is evaded by the spinor cross term. The measured spin density is also different. With unit spin vector $\mathbf s$ parallel or antiparallel to z,

$$
4\pi r^2\psi^\dagger\boldsymbol\Sigma\psi=
(G^2-F^2)\mathbf s+2F^2\hat r(\hat r\cdot\mathbf s)+4ACGF\hat r .
$$

A supported frame with $N=1-gz$ has $H_N=\{N,H\}/2$ at first order, neglecting spatial curvature. For a normalized stationary eigenstate $\delta E=-g E z_\psi=s g k_{\rm wall}$. Restoring units gives $s k_{\rm wall}\hbar g/c$. The ordinary magnetic moment from the minimally coupled current is $\mu_z=q\langle(\mathbf r\times\boldsymbol\alpha)_z\rangle/2=qs\lambda I/(3E)$. The cross term vanishes by parity for this operator. Hence

$$
k_{\rm wall}=t\frac{P}{6\lambda}(2+B)
=t\frac{P}{4\lambda}\left(1+\frac{\langle\Sigma_z\rangle}{s}\right)
=t\frac{P}{4\lambda}g_{\rm mode},
\qquad g_{\rm mode}=\frac{4E\mu_z}{qs}.
$$

This relation uses probe energy E and a wall-centered magnetic moment. A Pauli term changes it. The wall-centered electric dipole obeys $qz_\psi/\mu_z=-tP/\lambda$. Changing the sign of P preserves the entire spectrum yet reverses the response. Determining that sign needs a tagged partner or a calibrated phase. At equal gaps the bound $|B|\le1$ implies $1/6\le|k_{\rm wall}|\le1/2$. This nonzero result is for a fixed scalar center.

**A second spatial test.** Define $J_3=-2\int r^3GF\,dr$, $D_2=\int r^2(G^2-F^2)dr$ and $N_2=\int r^2(G^2+F^2)dr$. The same equations give $2\lambda J_3=2N_2+3D_2$. Replace z by $z(r^2/R^2-1)$ in the drive. The response becomes $tP(J_3/R^2-I)/3$. This vanishes for an infinitely sharp probability shell. It probes the actual radial width. This drive is a simulator potential. In vacuum the linearized Newtonian potential is harmonic, and its higher regular multipoles are orthogonal to the spin-half density dipole. No free vacuum tidal signal is claimed.

## Numerical test

[Continuum solver](wall.py) · [All 40 responses](wall.log) · [Chain solver](chain.py) · [Refinement](chain.log)

For a sharp wall matching $G\propto\sinh(ar)$ to an outer exponential at $R$ with $a^2=m_\infty^2-\lambda^2$ gives $a[(\lambda+m_\infty)\coth(aR)+\lambda-m_\infty]=2m_\infty/R$. Ignoring exponentially small terms and differentiating the offset matching condition yields, with $z=(m_\infty R)^{-2}$,

$$
\lambda R=1+z/2+7z^2/8+\cdots,\quad B=z+3z^2+\cdots,\quad I/R=1+5z^2/8+\cdots .
$$

The order-z term cancels at fixed PR. It remains at fixed $P/\lambda$. The two-domain boundary value solver tested $m_\infty R=4,6,10,16,24$, sharp and smooth with width $1/m_\infty$. All runs passed the $2\times10^{-5}$ gate for domain and mesh refinement, mass derivatives and moment identities. The two-channel solve uses $H\chi=E(1+gz)\chi$ to first order, where $\chi=\sqrt N\psi$. In the radial pair basis z projects to $r\tau_x\sigma_x/3$ for spin up. Couplings to higher j start affecting energy at second order. A central difference at $gR=10^{-4}$ tests $P/\lambda=0,1,-1,2$. The paired boundary is a remote box. The zero control is checked before display rounding.

|Profile, mass × radius|λR|B|Equal-gap k, positive partner|Next energy / first|
|---|---:|---:|---:|---:|
|Sharp 4|1.03289|0.07205|0.345341|1.56684|
|Smooth 4|1.05301|0.12050|0.353416|1.55089|
|Sharp 10|1.00509|0.01031|0.335052|1.58086|
|Smooth 10|1.00837|0.01704|0.336173|1.58052|
|Sharp 24|1.00087|0.00175|0.333624|1.58113|

At 24 the scaled sharp remainder $(I/R-1)/z^2$ is 0.62959, approaching 0.625. An independent finite matrix averages forward and backward radial derivatives with their adjoints and diagonalizes the symmetrized tilted Hamiltonian. For the sharp case at four it gives 0.345019 and 0.036110 for the linear and shaped drive at 128 cells per radius. Both are within 0.001 of the continuum moments. The computed mass profiles are imposed backgrounds. The next [mechanical test](balance.md) determines how far this approximation can be trusted.
