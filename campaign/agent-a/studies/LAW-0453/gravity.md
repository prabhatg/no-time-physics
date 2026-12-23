# Does this give tensor gravity in our exterior?

## Signature and dynamics

The [positive allocation](rotation.md) is real and definite. To test its strongest continuation one must complexify to $SO(3,\mathbb C)$, select a root, require $F^i\wedge\bar F^j=0$ and impose a real Lorentzian metric with imaginary chiral volume in the chosen convention. Use $\Sigma^i\wedge\Sigma^j=-2i\delta^{ij}\mathrm{vol}_g$. The real-branch positivity argument is lost. The complex stationary equation still makes sense away from root degeneracies. Flat space with $X=0$ and the strict $\Lambda=0$ theory cannot use this inversion. References on [reality conditions](https://arxiv.org/abs/2012.05706) and [signed roots](https://arxiv.org/abs/1610.02343) address these limitations.

On the resulting Einstein branch, the Weyl Bianchi equation and its dual propagate symmetric trace-free electric and magnetic tidal fields. In a locally inertial vacuum patch at wavelengths short compared with the background curvature scale the principal terms are $\partial_t E=c\,\mathrm{curl}\,H$, $\partial_t H=-c\,\mathrm{curl}\,E$, with vanishing divergences and symmetrized curl on one index. Curl twice gives minus the spatial Laplacian on transverse fields. Along $z$, $E_{iz}=0$ and $E_{xx}+E_{yy}=0$. The two components $E_{xx},E_{xy}$ rotate through twice the physical angle and $H$ is fixed for each traveling wave. Speed $c$ is relative to the reconstructed cone. Matching it to light requires the same matter metric. [Tensor ranks](geometry.log) independently give two components and 10 vacuum Weyl components before differential constraints in four dimensions, zero Weyl components in three.

## Source test and energy conservation

The vacuum result does not predict a coupling to matter. To make the extra input explicit, denote the dimensionless action multiplier by $\kappa$. Use coordinates of length and a chiral sign convention in which $S=i\hbar\kappa\int\mathcal L\nu$. The equivalent first-order expression is

$$
S=i\hbar\kappa\Lambda\int
\left(2\Sigma_i\wedge F^i-\Lambda P_{ij}\Sigma^i\wedge\Sigma^j\right).
$$

Eliminating $\Sigma$ by its own equation recovers exactly the rotation cost. Varying trace-constrained $P$ enforces simplicity. Thus the first-order form is derived by algebraic elimination in vacuum. For a control, add ordinary $S_m[g(\Sigma),\chi]$ using the reconstructed metric, with no independent spin source. This is **new physics input** about what the measuring apparatus couples to. On the simple branch the first-order action reduces to the Einstein action with $G_{\rm eff}\Lambda\hbar/c^3=1/(16\pi\kappa)$ in magnitude. One can check the factor on shell since $F=M\Sigma$ gives $S=2\hbar\kappa\Lambda^2\int\mathrm{vol}_g$, while the Einstein vacuum density is $c^3\Lambda/(8\pi G_{\rm eff})$.

Metric variation now gives the local trace-reversed source and its small-loop effect,

$$
R_{\mu\nu}=\Lambda g_{\mu\nu}
+\frac{8\pi G_{\rm eff}}{c^4}(T_{\mu\nu}-g_{\mu\nu}T/2),\qquad
\delta V^\alpha=\frac12 R^\alpha{}_{\beta\mu\nu}V^\beta A^{\mu\nu}+o(|A|).
$$

Sign depends on loop orientation. The Ricci contraction is not a trace of an antisymmetric rotation generator, which vanishes. For a finite loop one must parallel transport the curvature insertions and respect ordering. Neither enclosed mass nor integrated Ricci fixes the Weyl part. In vacuum on this branch the static limit has the unscreened Newton pole on subcosmological scales. With minimally coupled matter the linear exchange numerator is $2T_{\mu\nu}T'^{\mu\nu}-TT'$, $\gamma=1$, $\alpha_1=0$ and point-limit differential fall vanishes. These are the Einstein control's predictions.

Conservation follows from the contracted Bianchi identity with the complete source. In a time-independent exterior a variable-mass particle has conserved Killing energy $-m u_t$ in natural units. Its equation is $a^\mu=-(g^{\mu\nu}+u^\mu u^\nu)\partial_\nu\ln m$. Kinetic energy alone need not be constant. In a coupled theory a mass depending explicitly on $P$ adds a trace-free term to the share equation, spoiling the vacuum simplicity proof. A mass depending on $F$ also changes the transport equation. These contributions, supports and radiative flux must be included. The [mass test](mass.md) is a test-body limit. No fully coupled solution with this novel gap, positive quantum Hamiltonian or general local gravitational energy density is established.

## Absolute normalization

The supplementary unit-cost hypothesis $\kappa=1$ predicts $G\Lambda\hbar/c^3=1/(16\pi)=.0198944$. The [reference calculation](mass.log) uses the illustrative $\Lambda=1.1\times10^{-52}\ {\rm m}^{-2}$ and SI constants, giving $2.874\times10^{-122}$. The required multiplier is **$6.923\times10^{119}$**. The one-unit normalization fails. Multiplication of the vacuum action by any constant leaves its classical vacuum extrema unchanged. Therefore the rotation sharing rule alone does not predict $G$. No microscopic grain or upper bound of 1.14 μm follows. A chart step and a physical grain must be distinguished.

## Exterior sign obstruction

Take a spherical static vacuum exterior, $f=1-2\mu/r-Hr^2$, $\mu=GM_{\rm source}/c^2$, $H=\Lambda/3$, $w=\mu/r^3$. With our curvature convention the radial and tangential sectional curvatures are $-f''/2=H+2w$ and $-f'/(2r)=H-w$. Hence

$$
M=\mathrm{diag}(H+2w,H-w,H-w),\qquad X\ \propto\ M^2 .
$$

After factoring out the common chiral volume, the principal root gives absolute values. At $w=H$ rank falls to one. For $w>H$ the Einstein shares $M/\Lambda$ contain two negative entries. The principal response instead returns $\Sigma'=s\,\mathrm{diag}(1,-1,-1)\Sigma$ with $s=(4w-H)/(3H)$. The sign matrix is a rotation, but the factor $s$ is spatially varying. Reconstructed $g'=s g$ would have to be Einstein too.

This last point can be checked independently. If $g$ and $s g$ are both Einstein in four dimensions, the trace-free Hessian of $s^{-1/2}$ with respect to $g$ must vanish by the conformal Ricci transformation. The time and angular diagonal Hessian components divided by their respective metric entries differ by

$$
(f'/2-f/r)(s^{-1/2})'=(3\mu/r^2-1/r)(s^{-1/2})' .
$$

This is nonzero on an open weak exterior interval inside the crossing. The positive branch fails throughout that domain. With the Earth parameters the formal crossing is $4.95\times10^{16}$ m. This is an isolated-source illustration, far beyond the region in which Earth dominates. At Earth's surface $s$ is about $6.24\times10^{29}$. Reinstating signed eigenvalues can recover the Einstein connection locally. Negative shares have lost their original carrier interpretation. No continuous microscopic crossing rule has been given.
