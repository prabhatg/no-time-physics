# Can loop matter make its own gravitational elasticity?

## Make one constitutive choice

This [second test](elastic-gate.md) uses Agent B's [review of 0451](https://github.com/prabhatg/no-time-physics/pull/957). Take a dilute reference set of equal, stress-free circular loops. Lock their shapes to one slowly varying displacement $u_i$ by ideal constraints. Phase densities relax at fixed winding and charge. Assume no sliding, bending energy, pinning energy, prestress or extra inertia. A connected set of ideal locking constraints is a strong new input. Free isolated loops can move independently and give no such shear modulus. In the long-wave limit the center translations carry the leading kinetic energy. Pair opposite circulations to cancel a handed response. Internal rotations, scattering and gyroscopic gradients are omitted. The reference orientation and density are supplied.

From [0451](../LAW-0451/README.md) the length energy obeys $E/M=(s+1/s)/2$, where $s=L/L_*$ and $M$ denotes rest **energy**. Thus a small fractional extension $h$ costs $Mh^2/2$. For a loop of normal $n$ the tangent average gives

$$
h=P_{ij}e_{ij},\qquad P=(I-nn^T)/2,\quad
e_{ij}=(\partial_i u_j+\partial_j u_i)/2.
$$

Let $\mathcal U$ be the sum of the rest energies per volume and $\rho=\mathcal U/c^2$ the inertial density. The isotropic second and fourth moments of $n$ are $\delta_{ij}/3$ and $(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/15$. Substitution gives

$$
W=\frac{\mathcal U}2\langle h^2\rangle
=\frac{\mathcal U}{120}\left[6(\mathrm{tr}\,e)^2+2e:e\right]
=\frac{\lambda}{2}(\mathrm{tr}\,e)^2+\mu_s e:e .
$$

**The loop rule fixes $\lambda=6\mu_s$ and $\mu_s=\mathcal U/60$.** Requiring the fractional stretch of each tangent to cost energy *before* relaxing the phase would instead yield $\langle(tet)^2\rangle$ and $\lambda=\mu_s$. This order of averaging is experimentally meaningful. Matching shear by rescaling the overall strength leaves the longitudinal response different.

Use the action density $\rho\dot u^2/2-W$. Stress is $\sigma=\lambda I\,\mathrm{tr}\,e+2\mu_s e$. The local energy flux is $-\sigma\dot u$ and the source power is $f\cdot\dot u$. Internal locking forces cancel for ideal constraints. Maintenance of a moving defect, an external trap or damping has to enter the balance. Positive elastic energy gives a stable acoustic spectrum. This does not address mechanical stability of the underlying network.

## Three waves and no transverse tensor

The dynamical matrix times density is $\mu_s k^2 I+(\lambda+\mu_s)kk^T$. Two eigenvectors orthogonal to $k$ and one parallel give

$$
c_T/c=1/\sqrt{60}=.12910,\qquad
c_L/c=\sqrt{8/60}=.36515,\qquad c_L/c_T=\sqrt8.
$$

Here $c$ is the limiting speed of the original loop action. Calibrating $c_T$ as the observed light speed instead forces $c_L=\sqrt8\,c_{\rm light}$. The transverse strains along $k\parallel z$ are $xz$ and $yz$. They transform as a vector under rotation about the ray. For every displacement, projecting $k_i u_j+k_j u_i$ on both transverse indices gives zero. The $xx-yy$ and $xy$ gravitational polarizations are missing. The longitudinal strain is $zz$. Compatible strain is locally a coordinate change of the spatial metric at this order. Its linear spatial curvature vanishes. Defects with incompatible strain can change that statement, but no tensor propagation law for incompatibility has been obtained.

## A static signature using the same constants

Let one loop's natural length increase by a small fraction $\delta$. At fixed elastic curvature the tagged cost is $M(P:e-\delta)^2/2$. Orientation averaging gives the source $-p\,\nabla\cdot u$ with **$p/(M\delta)=1/3$**. An unchanged relaxed loop has zero such coupling. At finite frequency the source vertex is proportional to $ikp$ on the longitudinal branch only. An individual oriented defect also has shear projections. This number characterizes a prescribed size mismatch. There is no universal gravitational charge for rest energy.

Minimization on a large region gives

$$
u_r=\frac{p}{S_{D-1}(\lambda+2\mu_s)r^{D-1}},\quad
\frac{\mu_s}{p}\oint u\cdot dS=\frac{\mu_s}{\lambda+2\mu_s}=\frac18.
$$

$S_{D-1}$ is the unit sphere area in $D$ dimensions. Take $D=3$ in the medium or $D=2$ in plane strain with the effective two-dimensional moduli and integrated source. Outside the center the divergence vanishes. A second isotropic defect couples to the divergence and therefore feels **zero** long-range force in the infinite linear medium. In Fourier space two derivative vertices cancel the $1/k^2$ pole. Anisotropic dipoles can see $r^{-3}$ interaction energy in three dimensions. An external force monopole can restore a displacement Green function with $1/r$, at the expense of a reaction elsewhere. Neither gives universal Newton attraction. On a periodic box subtract the constant mode. The outward flux encloses a fraction $1-A_{\rm disk}/A_{\rm box}$ of the effective source. Boundary strain in a physical sample requires its own correction.

## Independent numerical checks

Six unoriented icosahedral axes are generated from cyclic permutations of $(0,1,\pm(1+\sqrt5)/2)$ and normalized. Direct summation of their matrices reproduces the energy and speeds over 64 seeded directions, including zero transverse tensor projection. The second test uses a periodic triangular mesh, piecewise linear displacements and lumped masses. Evaluate the strain on each triangle. Fourier transform the two orientations separately. Their unit-cell gradients are conjugate up to phase and sign. Distribute unit pressure moment equally over the six triangles at the origin. Invert the resulting static matrix on every nonzero wavevector and integrate divergence over elements with centroids inside the disk. The speed measurement uses the first reciprocal-axis wave.

|Edge cells|Measured speed ratio, loop rule|Corrected flux, loop rule|Corrected flux, tangent rule|
|---:|---:|---:|---:|
|24|2.82843|.122456|.314287|
|48|2.82843|.124711|.333074|
|96|2.82843|.125020|.333372|
|Continuum|2.82843|.125000|.333333|

The common finite-edge dispersion cancels in this speed ratio on the chosen axis. The static test uses all spatial frequencies. [Code](elastic.py) · [Values including raw flux](elastic.log) · [Laboratory protocol](lab.md)

**Decision.** The derived medium has quantitative, coupled static and dynamic responses. It fails the gravity gate before there is a way to fit Newton's constant. The [area theory](area.md) changes the independent degrees of freedom. Its extra structure cannot be credited to this elasticity calculation.
