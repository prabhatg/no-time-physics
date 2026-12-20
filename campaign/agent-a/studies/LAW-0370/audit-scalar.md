# What static force can a closed stressed body measure?

I received the optical ansatz, conformal scaling rule and [0336 coefficients](../LAW-0336/moments.md) before any new scores. I derived the inverse separately. The compact stress test below is an exploratory response to the sign question. All distances, the stationary laboratory, linear metric vertex and preparation of stress are supplied. No gravitational data are fitted.

## Inverting the two gradients

Take a stationary background after subtraction of its full zero-gradient potential. In optical variables write the spatial action per coordinate time as

$$
 \int\sqrt h\,[F(\phi)R[h]/2+C(\phi)h^{ij}\partial_i\phi\partial_j\phi]d^3x.
$$

This assumes a regular local expansion through two spatial derivatives at a fixed coordinate window, spatial covariance and no additional spatial tensors. A lapse Laplacian is included by integrating by parts. At constant lapse perturbation the layer density becomes $\rho e^{4\phi}$, the action prefactor relative to the rescaled one gains $e^{2\phi}$, and hence $f=F(0)$, $b=F'(0)=2f+4\rho\partial_\rho f$. Write $c=C(0)$ and $d=b^2-fc$. The conformal cosine coefficient per squared wave number is $c/2$.

Set $h_{ij}=e^{2u}\delta_{ij}$ in spatial scalar gauge. Then $\sqrt h R/2=e^u[-2\Delta u-|\nabla u|^2]$. Integrating by parts gives the kinetic form $c|\nabla\phi|^2+2b\nabla\phi\cdot\nabla u+f|\nabla u|^2$. A flat conserved stationary source has density r and transverse spatial stress U with trace s. Its scalar vertex is $(s-r)\phi+su$ from $T^{\mu\nu}\delta g_{\mu\nu}/2$. For nonzero spatial momentum q and $fd\ne0$,

$$
 2d q^2\phi=-fr+(f-b)s,\qquad 2d q^2u=br+(c-b)s .
$$

A static clock responds to $\phi$. Spatial line elements respond to $\phi+u$ and the optical index to u for a pure scalar perturbation. With dust calibration $\gamma=(b-f)/f$, and the light deflection relative to Einstein is $b/(2f)$ in the usual weak metric comparison. This ratio involves no fit of G. A constant shift of u and a global time normalization require boundary conditions.

In the transverse plane let $\tau=U-sI_2/2$. The trace-free metric strain t defined by $\delta h=2t$ has action $-f|\nabla t|^2/2+t:U$, giving $q^2t=\tau/f$. In attractive-dust conventions the bilinear static exchange times $q^2$ excluding currents is

$$
 A rr'+B(rs'+sr')+P ss'+E\tau:\tau',\quad
 (A,B,P,E)=\left(\frac f{2d},\frac{b-f}{2d},\frac{f-2b+c}{2d},\frac1f\right).
$$

Two transverse beams of unit energy with direction cosine x thus give $c/(2d)+(x^2-1/2)/f$ before the current term. Their collinear intensities alone cannot test the separate coefficients. The quantity P is the [0368](../LAW-0368/pole.md) scalar pressure coefficient $C_{0368}+E/2$. The Einstein check $(f,b,c)=(1,2,3)$ gives $(1/2,1/2,0,1)$.

## Two independent attacks

**Boosts.** A Lorentz-invariant residue proportional to $aT:T'+h_0\operatorname{tr}T\operatorname{tr}T'$ has $A+B=E$ and $P+B=E/2$ even with an extra scalar. They imply $fb=2d$ and $f(c-b)=d$. Since d is nonzero, $c=3b/2$, $b=2f$, $c=3f$. This is an exact conditional rigidity statement for a two-gradient spatial metric and lapse. A spatially nonlocal additional term such as $R[h](-\Delta)^{-1}R[h]$ changes only the scalar curvature block at quadratic order. Integrating out another long-range field can generate terms of this kind and evade the argument.

For the triangular window put $a_0=12\sqrt6/(5\pi\sqrt\rho)$. At first order in this small parameter [0336](../LAW-0336/moments.md) gives $f=1-a_0$, $c=3+4a_0$. My first expansion incorrectly kept $2a_0$ in b. The $2f$ term cancels it exactly, so $b=2+O(a_0^2)$ assuming the differentiated expansion. Thus $d=1-a_0+O(a_0^2)$, $P=+3a_0/2+O(a_0^2)$, and $P+B-E/2=2a_0+O(a_0^2)$. There is no negative pressure test from that leading triangular term. An apparent agreement in $A+B=E$ at first order misses the other identity.

**Regulator and stability.** Zero-gradient removal matters. For a potential $\sqrt h V(\phi)$ flat stationarity needs $V(0)=V'(0)=0$. These conditions still allow $V''(0)\ne0$, shifting c by $V''(0)/(2q^2)$ in the inverse. Even a tiny fixed term can change the limiting force. A single volume subtraction proportional to $e^{4\phi}$ enforces both stationarity conditions only if the raw potential obeys $V'(0)=4V(0)$. Terms such as $\sqrt h\,\lambda|\nabla\phi|^2$ can change P without changing the uniform geometry or f. A separate curl-squared operator can independently alter the current test. Neither term is part of the prescribed bare mean. They illustrate which inputs would be needed to transport a failure to another boundary theory.

If the measured static coefficients are the residues of the same constant-numerator poles as in [0368](../LAW-0368/pole.md), positivity on the transverse trace drive requires $P\ge0$. Similarly $D+2E=\sum_i[V_i+2(1-w_i)E_i]\ge0$ for subluminal squared speeds $w_i$, positive vector weights $V_i$ and tensor weights $E_i$. An independent instantaneous elliptic shift response $-\alpha |j_\perp|^2/q^2$ with $\alpha>0$ can violate the second inequality while leaving all radiative weights unchanged. This formal static correction alone need not admit a causal completion. A numerator depending on $\omega/q$ also breaks the static-to-radiation identification. Neither sign is by itself evidence of a propagating ghost.

## A separated stress experiment

A pure isotropic transverse pressure with $U_{ij}=(\delta_{ij}\Delta-\partial_i\partial_j)\sigma$ is conserved for compact smooth $\sigma$. Its trace contains a Laplacian. The $1/q^2$ kernel then produces only local terms against another such drive, so a pair of separated instruments of this type cannot directly read P.

A stronger distinction holds for any two smooth stationary divergenceless stresses in **disjoint balls**. Write $G=1/(4\pi R)$ for the spatial Green function and $H_{ij}=G*(U_{ij}-\delta_{ij}s)$. Outside the source $\Delta H=0$ and $\partial_i H_{ij}=\partial_j\operatorname{tr}H/2$. The linearized three-dimensional Ricci tensor vanishes, hence so does the linearized Riemann tensor in three dimensions. On the probe ball this makes H a symmetrized gradient, whose contraction against the other conserved stress integrates to zero. Thus in separated work one can replace $U:U'$ by $ss'$ under G. This argument avoids any assumption about linked supports. Combining the two sectors gives

$$
 P+E/2=\frac{(b-f)^2}{2df}=\frac{B^2}{A},\qquad
 \mathcal W_{12}=A\int (r_1+\gamma s_1)\,G*(r_2+\gamma s_2)\,d^3x
$$

for the static density and stress part, omitting a common coupling. This is exact for the leading massless kernel and boundary condition used here. Higher gradients, massive poles and additional boundary forces are outside it. For a Lorentz-invariant residue the separated stress coefficient instead equals A. Consequently comparing this coefficient to A tests $\gamma^2$ against unity without isolating P or requiring a moving beam.

For an explicit signed pressure drive take $\Delta U_{ij}=(\mathbf e\times\nabla)_i(\mathbf e\times\nabla)_j\sigma$ with radial compact profile, unit symmetry axis e and $\Delta r=0$. It is transverse by commutation of derivatives. Place the probe on this axis. Its trace is $(\Delta-\partial_{\mathbf e}^2)\sigma$. Outside each ball radial convolution acts by its integral $S=\int\sigma$ on a harmonic function. For a radial dust probe of energy M and for two aligned pressure drives the work coefficients become respectively

$$
 -\frac{2 B S_1 M}{4\pi R^3},\qquad
 +\frac{24 A\gamma^2 S_1 S_2}{4\pi R^5}.
$$

These are the second and fourth derivatives of G. Compare the odd part in one signed load and the double difference in two signed loads. Test equal total density by local compensation at linear order. A background with positive density can dominate the stress, but a material device realizing the stress profile with fixed density and no independent long-range fields remains a requirement. A load applied through external struts must include those struts. The result is a force target, not an estimate of achievable precision.

For an isolated stationary bound body $\int U_{ij}=0$ follows from integrating $\partial_k(x_i U_{kj})$. Rest energy includes nuclear binding, internal radiation, wall energy and the detector supply. Opposite changes of internal energy cancel in the monopole, and transferring energy outside changes the enclosed source. A spherical pressure change with conserved support stress and unchanged integrated energy gives no exterior monopole change even when $\gamma\ne1$. The anisotropic drive above probes higher moments precisely because a composition or pressure monopole alone cannot do so. This argument is first order in gravity, without nonlinear gravitational binding, QCD structure, material calibration or a derivation of rods and clocks.
