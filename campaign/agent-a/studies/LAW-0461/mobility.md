# Three tests of mobile energy

A stationary Green function cannot demonstrate that a particle carries its gravitational charge when it moves. Here are a prescribed source, a wave on the same grid, and an interacting failure. All results concern the linear source condition. They do not supply the full nonlinear metric equations.

## 1. Sample a continuum stress without losing conservation

Let $B_p$ be a centered unit-area cardinal spline of degree p, scaled separately to each axis. It is a convolution of p+1 boxes. A half-offset difference on a kernel satisfies $D_\alpha B_p=\partial_\alpha B_{p+1}$. Smooth $T^{\mu\nu}$ in direction $\alpha$ with degree

$$
p-\delta_{\alpha\mu}-\delta_{\alpha\nu},\qquad p\ge 2 ,
$$

then sample on the parity positions of [the model](model.md). After taking $D_\mu$ the degree is $p-\delta_{\alpha\nu}$ for every summand in the divergence. Convolution commutes with the continuum derivative. Thus conserved continuum sources are exactly balanced records. My initial plus-sign ordering failed. The physical reviewer corrected it, and [the wrong-sign control](exchange.log) retains a relative divergence norm 0.6704 on the principal example. The adjoint interpolation of the metric is fixed by the same work term. A centered time convolution requires future samples. For a precomputed drive it can be delayed globally. This is not a causal construction of instantaneous self-interaction.

Summation by parts in an open isolated region gives the first difference in the energy dipole equal to the integrated momentum, with its half-level offset. The latter is constant without boundary flux. A dipole can drift. A rule setting its first difference to zero would forbid such motion. On a periodic box the homogeneous gravitational constraints require zero net background-subtracted energy and momentum. Below we excite only nonzero Fourier components of a modulated positive stream, with the mean removed or balanced. No isolated positive mass is put on an uncompensated torus.

Set $c=a=1,\ \tau=1/2$. For a density modulation of a stream with velocity $v e_x$ take $U=(1,v,0,0)$, $k=(-\omega,K_x,K_y,0)$, $\omega=vK_x$, $S_\mu=\operatorname{sinc}(k_\mu a_\mu/2)$ with sinc equal to sine over argument. In unwrapped Fourier phases,

$$
P_\mu=k_\mu S_\mu,\quad
T_g^{\mu\nu}=\left(\prod_\alpha S_\alpha^{p+1}\right)
\frac{U^\mu U^\nu}{S_\mu S_\nu},\qquad P_\mu T_g^{\mu\nu}=0 .
$$

The incident stress amplitude is one. A real positive stream uses a sufficiently small cosine on a background. Translation by a reciprocal vector requires the half-grid phases as well. Merely folding the frequency or direction can change signs.

**Principal-zone test.** At $(K_x,K_y)=(3\pi/4,\pi/4)$, $v=8/9$, the frequency is $2\pi/3$ and $X=1$. This is exactly on the gravitational dispersion surface, even though the speed is subluminal in the reference continuum. With unit plus polarization built from the transverse in-plane vector and z, $T_+/T_g^{00}=(\sqrt2-1)^2/\sqrt2=0.12132034$. The shear is physical and conserved. For degree four its amplitude is 0.0275371. This is a driven resonance. A prescribed moving source must do work to maintain it.

## A compact sampling obstruction

There is a stronger result than that single resonance. Take the family

$$
K=(t,t,0),\quad \omega(t)=4\arcsin[\sin(t/2)/\sqrt2],\quad
v(t)=\omega(t)/t,\qquad 0<t<2\pi .
$$

The effective spatial direction is fixed along the diagonal. These are on shell. For $\pi<t<2\pi$ the input is a spatial alias with $0<v<1$, and v tends to zero. At $t=3\pi/2$ the velocity is 4/9. For the spline example $P_x=P_y$, so the grid spatial velocity factor is $\sqrt2$ and the plus ratio is $1/\sqrt2$. The absolute source is small, $3.649\times10^{-6}$ for p=4 or $2.699\times10^{-8}$ for p=6. The amplitude tends to zero toward the endpoint. Suppression and exact absence are different.

**Claim within a specified class.** No fixed linear translation-covariant sampling of continuum stress by compact spacetime kernels, with unit tensor response at zero momentum, can zero the plus amplitude for every sufficiently slow member of this family. Allow component mixing and half-cell offsets. The kernel transforms are entire in the unwrapped momenta. Contract with $U^\mu U^\nu$ and the fixed plus tensor along the analytic curve above. The amplitude is real analytic in t, separately for its real and imaginary parts. If it vanishes on any open interval near $2\pi$, it vanishes throughout the connected interval. But as $t\to0$ the analytic continuation has $v\to\sqrt2$ and identity normalization gives $v^2/(2\sqrt2)=1/\sqrt2$. Contradiction. The continuation is mathematical and assumes no physical superluminal particle. Even imposing exact conservation on the sampler cannot remove this obstruction.

This is a source-overlap result for a linear forced equation. It is not a radiation rate, a cosmic-ray bound or an instability proof for self-consistent particles. A band-limited source, noncompact prefilter, velocity-dependent vertex, modified microscopic dispersion or a new recoil channel changes a premise. Compare [numerical Cherenkov resonances](https://arxiv.org/abs/1211.0232) and [suppression methods](https://arxiv.org/abs/1401.0838).

## 2. Matter built on the same incidence grid

An exploratory alternative after the gate introduces a real scalar obeying the same centered time update and spatial differences. Put $P_\mu(p)=2\sin(a_\mu p_\mu/2)/a_\mu$. For each two-wave product with momenta p,q define its stress vertex

$$
T^{\mu\nu}(p,q)=\tfrac14 P^\mu(p-q)P^\nu(p-q)\,\phi_p\phi_q .
$$

It is local. A squared sine gives coincident and oppositely shifted pairs on an integer site. Two different sines give opposite corners around the corresponding face center. In the continuum it is the on-shell scalar stress up to an identically conserved improvement. Its divergence vanishes on the free band because

$$
P(p+q)\cdot P(p-q)=P(p)^2-P(q)^2=0,\qquad P(p)^2=P(q)^2=-m^2.
$$

For a real mode's constant part $q=-p$, the current divided by energy is $\tau\sin(k_i a)/(a\sin(\omega\tau))$, exactly the group velocity. The integrated charge agrees with the positive free conserved update energy for stable nonzero modes. In particular, writing $K=m^2-\Delta_a$ for the positive spatial operator, the integrated temporal component is

$$
\sum_x\frac{\phi_j^2-\phi_{j+1}\phi_{j-1}}{2\tau^2}
=\frac12\sum_x[(\phi_j-\phi_{j-1})^2/\tau^2+\phi_{j-1}K\phi_j].
$$

This construction replaces the independent continuum stream. For d=3, n=2 and $ma<2$, [0294's spherical embedding](../LAW-0294/lattice.md) gives a free kinematic bound on decay into the same band plus a massless wave. A packet of such waves cannot be assigned arbitrary continuum stream harmonics. [Numerical checks](native.log) include 900 on-shell pairs and 500 advances. No interacting source is inferred from the free identity.

## 3. A six-step failure for the interacting completion

Take four periodic sites along one axis, uniform in the others, $m^2=2$, $a=1$, $\tau=1/2$. Set $K y_i=4y_i-y_{i-1}-y_{i+1}$ and let $\delta y_i=(y_{i+1}-y_{i-1})/2$. For consecutive fields x,y use the local update and spatial charge

$$
z=2y-x-\tau^2(Ky+g y^3),\qquad P(x,y)=-y\cdot\delta x/\tau .
$$

The update is reversible. Antisymmetry of $\delta$ and commutation with K give $P(y,z)-P(x,y)=g\tau\, y^3\cdot\delta y$. At g=0 set $y_i(j)=\cos(\pi i/2+\alpha)\cos(\pi j/3)$. The state returns after six advances. At each step the spatial product is $-\sin(4\alpha)\cos^4(\pi j/3)/2$. Summing the six fourth powers gives 9/4. Thus

$$
\left.\frac{d\,\Delta_6 P}{dg}\right|_{g=0}=-\frac9{16}\sin(4\alpha).
$$

At $\alpha=\pi/8$ no smooth single-valued correction $P_g=P+gP_1+O(g^2)$ of the instantaneous state can be exactly conserved by this update. At first order the extra term telescopes to zero on the free closed orbit. The original drift does not. This rules out even a spatially nonlocal smooth charge correction with that specified free limit, on this box or any multiple admitting the repeated profile. It does not rule out changing the evolution, introducing history, or transferring recoil to another variable.

This sharpens the [0289 collision test](../LAW-0289/ward.md) for fully discrete time with a small closed trajectory. It is also an experimental sign reversal. The pointwise product has a related obstruction. A periodic derivative obeying the ordinary Leibniz rule on Fourier modes would require an additive symbol on a finite cyclic group, hence zero. A nonlinear gauge completion would need different operations or additional variables. The linear field does not repair the uncoupled matter failure in the weak-gravity limit.
