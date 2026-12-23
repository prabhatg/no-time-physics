# Conserved sources, tensor poles and the energy test

## Where the spin assumption enters

Use staggered Fourier amplitudes with the half-cell phases included and convention $\exp[i(kx-\omega n)]$. Write $q_i=2\sin(k_i/2)$, $q_0=2\sin(\omega/2)$, $X=\sum_i q_i^2/4$. With signature $(-+++)$ the four [collision equations](matter.md) give $(-q_0,q_i)T^{\mu\nu}=0$ with components $(\rho,J_i,S_{ij})$. They give **no** kinetic operator for a gravitational field.

Add one symmetric field $h$, translations, a parity-even self-adjoint symbol constructed only from the metric and the common derivative $Q$, two derivatives, and a gauge identity for every field. Set $s=Q^\mu Q_\mu$, $V_\nu=Q^\mu h_{\mu\nu}$, $H=h^\mu{}_\mu$. The general symbol within this restriction is

$$
K_{\mu\nu}=as h_{\mu\nu}+b(Q_\mu V_\nu+Q_\nu V_\mu)
+c(Q_\mu Q_\nu H+\eta_{\mu\nu}Q\cdot V)+d\eta_{\mu\nu}sH .
$$

Contraction with $Q^\mu$ gives $a+b=b+c=c+d=0$ by independence off shell. This is linearized Einstein theory in the chosen derivatives. The time components lack second time derivatives, giving four field constraints. The identity propagates them from consistent initial data when the source is conserved. For a nonzero null wave the harmonic condition on the trace reverse removes four amplitudes and residual gauge removes four more. In harmonic gauge the inverse acts on the trace-reversed source. For two conserved insertions its numerator in Newton units is

$$
B=2T:T'-{\rm tr}(T){\rm tr}(T').
$$

Take the static potential per probe to be $-4\pi G\, B/|\mathbf Q|^2$ in Fourier units with the two densities included. The sign, $G$, universal metric coupling and zero-mode boundary prescription are supplied. With the deposition below, the density kernel is $f^4/|\mathbf Q|^2=f^2/|\mathbf q|^2$. This has an attractive $1/r$ tail in three large dimensions and allows short-range differences. Free periodic calculations omit the spatial mean. An isolated system requires decaying or outgoing boundary conditions.

Align z with $\mathbf Q$. Conservation on the null shell identifies the time and z rows up to sign, so the self residue is $(S_{xx}-S_{yy})^2+4S_{xy}^2$. [256 numerical pairs](waves.log) verify the polarized identity by projection in independent frames, including longitudinal controls. Off shell the scalar and vector constraint fields can be excited. Only the two radiative modes survive **given** the kinetic hypotheses. An axial packet ensemble cannot even drive the cross polarization along a lattice axis. A propagator allowing two modes and matter able to create arbitrary waves are separate requirements.

To see the freedom left by collisions, replace the two coefficients $(2,-1)$ by $(2-\delta,\delta-1)$. Every static dust pair has the same leading force. For transverse $S_{xx}=S_{yy}=1$ the self residue is $2\delta$. In fact this is tensor exchange with weight $1-\delta/2$ plus trace exchange with weight $\delta/2$. For $0<\delta<2$ both are positive. Transverse trace at a null frequency is accessible even in the gas. Use the explicit beam harmonic below. Its transverse trace is nonzero. A free scalar can couple to traceful rest and collision sources as well. The null-beam source after smoothing has trace $1-f^2$ per unit density. Agreement with Newton and the four identities has no power to distinguish these mediators.

## A fixed dispersive hypothesis

The unfiltered wave recurrence at unit step has $|\mathbf q|^2=12$ at the spatial corner, outside its stable interval $(0,4)$. Propose a common neighbor average

$$
f=1-\alpha X,\quad \alpha=1-1/\sqrt 2,\quad
Q=(q_0,f\mathbf q),\qquad T'=(f^2\rho,fJ,S).
$$

Here $T'$ denotes deposition. The two balance equations pick up factors $f^2,f$. Each factor is a finite stencil with central weight $1-3\alpha/2$ and six neighbor weights $\alpha/4$. The choice of $\alpha$ is an additional postulate that locks the four-cell diagonal resonance. It is not selected by conservation. We use a common linear function for simplicity. This is a finite-range update with a wider domain of dependence than one packet hop. It does not establish a universal microscopic light cone.

For $0<X\le3$, $f>0$ and $Xf^2\le4/(27\alpha)<1$. Write $K=4Xf^2$. For a real projected tensor coordinate,

$$
h_{n+1}=(2-K)h_n-h_{n-1}+F_n,\quad
E_{n+1/2}=\tfrac12[(h_{n+1}-h_n)^2+K h_{n+1}h_n].
$$

The quadratic is positive since it equals half the sum of $(1-K/4)(\Delta h)^2$ and $K h_{\rm mid}^2$. Its change is $F_n(h_{n+1}-h_{n-1})/2$. This proves a free radiative energy and a driven work identity. It provides no matter work term.

The exact dispersion $\sin^2(\omega/2)=Xf^2$ predicts, for unit direction $d$ and small $p=|\mathbf k|$,

$$
\omega/p=1-C(d)p^2+O(p^4),\qquad C(d)=\alpha/4+(\sum_i d_i^4-1)/24 .
$$

The axial coefficient is .07322330 and the body-diagonal coefficient is .04544553. The difference $1/36$ is independent of the common smoothing slope. The radial group delay coefficient is $3C$. This prediction applies to the proposed lattice operator. Cubic symmetry alone permits different stencils.

## Why a straight beam radiates

An undisturbed +x ray has $\omega=k_x$. For any continuous stable unit-step wave symbol with $K(0,k_\perp)>0$ and $K(\pi,k_\perp)<4$, $K-4\sin^2(k_x/2)$ changes sign at fixed transverse momentum. Thus a resonant mode exists on an infinite grid. Nonzero radiation additionally requires a nonzero source projection. For the present derivative, take $k_z=0$. The plus amplitude for $S_{xx}=1$ is $\sin^2\theta/\sqrt2$ for unit tensor norm, with $\theta$ the angle from x to $\mathbf Q$. Solving near the origin gives $k_y=\sqrt{\alpha/2}\,k_x^2+O(k_x^4)$. The power residue scales as $k_x^4$. A continuous scalar filter with unit zero-momentum gain cannot remove this branch.

Even allowing analytic tensor corrections that preserve the beam's fourfold axial symmetry and its normalized zero-momentum tensor, $S_{xy}=O(k_y)$ and $S_{yy}-S_{zz}=O(k_y^2)$ by rotation. The unnormalized plus projection is

$$
\sin^2\theta(S_{xx}-S_{yy})-2\sin\theta\cos\theta S_{xy}+(S_{yy}-S_{zz})
=\sin^2\theta[1+o(1)] .
$$

This extension requires the same low-momentum branch and a regular vertex. The crossing argument alone does not cover singular, nonlocal or multibranch completions.

**Finite witness.** On a four-cell periodic cube take opposite rays starting at $x=y=0$ on the separate lines $z=0,1$. They never scatter, have zero total momentum, and have real $S_{xx}$ Fourier component $2\cos(\pi n/2)$ at $(\pi/2,\pi/2,0)$. [Direct replay](packets.py) confirms it. There $X=1$, $K=2$. Absorb gain and projection into $F$. From $h_0=h_1=0$ and $F_n=F\cos(\pi n/2)$ one gets $h_{4m}=0$, $h_{4m+1}=2mF$. At step 64 the wave has energy $512F^2$ while the beam energy is unchanged. The periodic source can be treated as an externally powered generator. An isolated positive-energy theory with the stipulated unchanged gas and bounded interaction energy cannot do this indefinitely. A perturbative radiation calculation may legitimately omit recoil at leading field order. It cannot claim exact conservation at the next order.

## Two attempted repairs

1. **Preserve axial propagation.** Set $r_i=q_i^2/4$, $c_i=1-r_i/2$, $F_c=\prod_i c_i$, $f_i=F_c/c_i$. Use $Q_i=f_iq_i$ and the polynomial deposits $F_c^2\rho,F_c^2J_i/f_i,F_c^2S_{ij}/(f_if_j)$. The function $\sum r_i f_i^2$ is separately convex, so its maximum is realized at a cube corner. Corner values at zero through three excited axes are $0,1,1/2,3/16$. The axial Nyquist mode is marginal. At $(r_x,r_y,r_z)=(3/5,11/15,0)$ this sum is $3/5$, giving another oblique radiating mode.
2. **Half steps.** With unfiltered space and $\Delta t=1/2$, put density on even steps, average neighboring densities on odd steps, duplicate face flux on the two half intervals, and deposit twice the stress at even steps and zero at odd ones. Both conservation equations hold but stress can exceed energy. For any compact normalized translation-covariant lift of a straight beam, integrate transversely and take the parity-averaged comoving Fourier transforms $R,T$ of density and axial stress using $\exp[-ik(x-m/2)]$ at microstep $m$. The two differences give $16\sin^2(k/4)R=4\sin^2(k/2)T$. Thus $T=\sec^2(k/4)R$ near zero, $T(0)=R(0)=1$ and the parity-averaged second moment of $S_{xx}-\rho$ is $-1/8$. The equal positive and negative masses of this difference must each reach $1/(8L^2)$ for support radius $L$. No such lift has pointwise $S_{xx}\le\rho$. This is a restriction on this stagger and source interpretation. For the explicit lift, alias branch $l=0,1$ has $(\rho,J,S)=(j^2,j,1)$ with $j=(-1)^l\cos[(k+2\pi l)/4]$. The first check missed the odd-branch face sign and failed. Restoring the half-offset phase passes all six checks. The principal branch still resonates at $r_y+r_z=4\sin^4(k_x/4)$.

The invariant with the widest scope here is the [packet virial](matter.md). Neither field repair changes it. See [the reciprocal control](lab.md) for an explicit change of matter dynamics.
