# Physical audit · what does pressure radiate?

[Protocol](physicalplan.md) · [Independent evaluator](physical.py) · [Results](physical.log)

I received the scalar action and the qualitative static and rotation claims. I used no primary script or scores. The test supplies asymptotic time, material density, sound speed, radius, initial displacement, outgoing boundary conditions, G and c=1. It addresses universal coupling and stress. It does not derive those inputs from an order.

## An apparent static counterexample fails

Write $N=e^{-\phi}$, $b=e^\phi$. Matter sees lapse N and spatial scale b. Varying its action with respect to the scalar gives

$$
(\partial_t^2-\nabla^2)\phi=4\pi G J,\qquad
J=\sqrt{-g}(-T^0{}_0+T^i{}_i).
$$

The free scalar has positive Hamiltonian but propagates at coordinate speed 1. The limiting speed of ordinary matter is $N/b=e^{-2\phi}$. At positive potential there is a faster gravitational communication channel. A single operational order of *all* signals cannot be inferred just from matter rays. A common characteristic cone would require further dynamics. At linear order the static scalar reproduces both weak metric potentials of GR. Reversing an isolated stationary source's spin leaves its density and pressure trace unchanged at linear order in spin. There is no odd shift field or corresponding frame dragging for a source at rest in this frame. A translating Earth, supports, or an independent spin coupling require a separate reduction of [GP-B](https://arxiv.org/abs/1105.3456).

Photons in a cavity contribute twice their energy to J at zero gravity. In a sphere of radius R the two tangential stresses of the wall integrate to $-2(pR/2)4\pi R^2=-3pV$, canceling the apparent excess. Unit radiation energy plus wall energy 2 gives charge 3. Dropping just the wall stress gives 4 but violates conservation. This is the [known pressure paradox](https://doi.org/10.1103/PhysRev.116.1045).

For the specified scalar action there is a stronger static identity. The matter translation equation is $\partial_\mu(\sqrt{-g}T^\mu{}_\nu)=J\partial_\nu\phi$. The flat-space field stress has opposite divergence. For a regular localized stationary solution with no omitted external forces, integration of the spatial divergence multiplied by position gives zero integrated total spatial trace. The static field's spatial trace integrates to $-E_\phi=-\int |\nabla\phi|^2\,d^3x/(8\pi G)$. The surface term vanishes for an inverse-distance tail. Hence

$$
 \int J\,d^3x=E_{\rm matter}+E_\phi,
 \qquad E_{\rm matter}=-\int \sqrt{-g}\,T^0{}_0\,d^3x.
$$

This includes gravitational binding through the matter redshift and field energy. The same argument at the level of stationary quantum expectation values needs a conserved renormalized stress including constituents, gauge fields, trace anomaly and containment. It supplies neither nuclear masses nor a guarantee that inertial response under a boost agrees with this rest energy. A spatially uniform shift of $\phi$ at zero self-gravity rescales a free, relaxed bound system's energy by N at fixed internal quantum numbers. Clamping its coordinate size adds work. No phase comparison follows without $\hbar$.

## A conserved dynamical counterexample survives

In linear response, evaluate the retarded field on the zeroth-order source. For a radial cosine perturbation of frequency $\omega$ the far field is $GA\cos[\omega(t-r)]/r$ with

$$
 A=4\pi\int s^2 j_0(\omega s)\,\delta J(s)\,ds,\qquad j_0(x)=\sin(x)/x.
$$

The kernel follows by angular averaging the retardation. In the polynomial test of the [protocol](physicalplan.md), both flat conservation equations hold by commutation of derivatives. Integration by parts sends $\Delta F$ to $-\omega^2 F$ on this shell. The stress adds another $-3\omega^2 F$. Total first-order energy vanishes, yet $A=-4\omega^2\widetilde F(|\mathbf k|=\omega)$, where the tilde transforms the spatial cosine amplitude. All four nonzero frequencies gave negative A. The static value is exactly zero. The first series implementation accidentally expanded cosine and failed at .25. Changing the factorial from $(2k)!$ to $(2k+1)!$ for the required sinc restored agreement at the original tolerance.

### Realization by an acoustic mode

Take a gravity-free self-bound barotropic fluid at zero equilibrium pressure, radius and density 1. Allow small negative pressure without cavitation and ignore viscosity and surface tension. For a density perturbation $\delta j_0(\pi s)\cos(\omega t)$, linear continuity and Euler give displacement $\boldsymbol\xi=\delta\nabla j_0(\pi s)\cos(\omega t)/\pi^2$, pressure perturbation $c_s^2$ times the density perturbation, and $\omega=\pi c_s$. This is the fundamental radial pressure mode with a free boundary. The surface moves by $-\delta\cos(\omega t)/\pi^2$. Its mass sheet exactly cancels the interior mass fluctuation. Retain it also at nonzero frequency:

$$
\begin{aligned}
\frac{A}{4\pi\delta}
&=(1+3c_s^2)\int_0^1 s^2 j_0(\pi s)j_0(\omega s)\,ds
-\frac{j_0(\omega)}{\pi^2}\\
&=\frac{4c_s^2 j_0(\omega)}{\pi^2-\omega^2}.
\end{aligned}
$$

For $c_s=1/2$, the volume contributes .15050716 and the surface −.06450307. Both grids reproduce $8/(3\pi^3)=.08600409$. At $\delta=.001$, the period-averaged outgoing field power $G\omega^2 A^2/2$ is $1.4410\times10^{-6}G$. This follows from integrating $-\dot\phi\partial_r\phi/(4\pi G)$ over a distant sphere. Relative to the initial linear mode energy $c_s^2\delta^2/\pi$ the leading energy loss rate is $18.1083G$ in these units. The approximation requires a sufficiently small G, weak displacement and times short relative to damping. An eternal undamped source needs a pump. A free-fall detector would compare transverse separation to its equilibrium value via $R_{0x0x}=-\ddot\phi$ for a locally z-directed wave, holding its detector calibration fixed.

Spherical GR has no such vacuum radiation. Scalar radiation from [spherical shells](https://arxiv.org/abs/gr-qc/0011028) and [radial stellar modes](https://doi.org/10.1103/PhysRevD.89.064031) already exists in the literature. See also the [December 2026 collapse preprint](https://arxiv.org/abs/2612.25330) in a different massive scalar theory. This calculation isolates a prediction of this action and source. No experimental sensitivity, priority or actual detection is asserted.

### Additional self-equilibrated source after reading the primary protocol

Can the [second spherical stress](protocol.md) actually vary without moving any mass at linear order? An example uses a material displacement u and local symmetric tensor oscillators X attached to each material cell. In the unstrained frame take strain $e_{ij}=(\partial_i u_j+\partial_j u_i)/2$, kinetic density $(\rho|\dot u|^2+\dot X:\dot X)/2$ and potential

$$
 W=\tfrac12\lambda e:e+\tfrac12\omega^2 X:X+g e:X,
 \qquad 0<g^2<\lambda\omega^2,\quad 0<\lambda<\rho.
$$

This is positive with subluminal principal elastic speeds and an independent cell frequency. Prepare $u=\dot u=\dot X=0$ and $-g X_{ij}=(\partial_i\partial_j-\delta_{ij}\Delta)H_0$ for a smooth compact radial profile inside the material. Momentum flux is minus tensile stress. Since the prepared stress has zero divergence and vanishes at the boundary, $\rho\ddot u_i=\partial_j(\lambda e_{ij}+gX_{ij})=0$ and $\ddot X+\omega^2 X=-g e$ maintain $u=0$ and the required stress with the factor $\cos\omega t$. No density or momentum perturbation is needed at first order. The oscillator energy is positive at second order. The transverse trace at $|\mathbf k|=\omega$ is $2\omega^2\widetilde H_0$ and requires a profile with nonzero transform there. This realization costs a spatially prepared phase, degenerate internal frequencies and a material stress coupling. It is an effective linear continuum check. Preparation noise, material dispersion, and gravitational radiation reaction remain open.
