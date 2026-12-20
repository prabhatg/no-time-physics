# Can a localized drive excite the unstable retarded mode?

[Arb certificate](instability.py) · [Output](instability.log) · [Previous contour count](../LAW-0362/poles.md) · [Directed equation](../LAW-0347/response.md)

**Yes, even between disjoint source and detector regions in the continuum model.** This concerns the infinite Minkowski retarded replacement with a common scalar multiplier on trace-reversed stress. It uses neither the inverse of an individual random order nor the inverse of the metric Hessian of the global action.

The unstable modes were known in [Aslanbeigi, Saravani and Sorkin, §3.2](https://arxiv.org/abs/1403.1622) and [Belenchia, Benincasa and Liberati](https://arxiv.org/abs/1411.6513). LAW-0362 already certified the global zero count. I received the instability question and 0347 response and recovered the growing root by exploratory Bessel quadrature before checking the 0362 count. The direct Laplace disk below is an independent local check. The transfer to a compact detector uses the earlier global result. No claim of priority.

## Local zero without the contour scan

Take nonlocality scale and c equal to one. Write $z=p^2+|\mathbf q|^2$, $\Re p>0$ with Laplace transform $e^{-pt}$. Let $G(z)=\mu/(1-I(z))$, $\mu=\sqrt6/4$, $a=\pi/24$. At zero spatial momentum the physical branch has $\sqrt z=p$. By 0347, analytically continued on this half-plane,

$$
 F(p)=1-I(p^2)=1-2ap^2\int_0^\infty r^5 e^{-ar^4}K_2(pr)\,dr,\qquad
 F'(p)=2ap^2\int_0^\infty r^6 e^{-ar^4}K_1(pr)\,dr .
$$

For $\sigma=\Re p$ the positive hyperbolic integral gives $|K_j(pr)|\le K_j(\sigma r)$. The derivative identity for $x^jK_j(x)$ and the limit at zero give $K_2(x)\le2/x^2$ and $K_1(x)\le1/x$ on the positive axis. These estimates justify differentiation locally and bound $|F|\le1+|p|^2/\sigma^2$.

Use the center $p_0=0.37559833144084+5.05223865397196i$. At 144 bits, Acb integrates from $l=2^{-20}$ to $L=6$. The omitted errors for F and its derivative are bounded respectively by

$$
 \frac{|p_0|^2}{\sigma^2}(al^4+e^{-aL^4}),\qquad
 \frac{2a|p_0|^2}{\sigma}\left[\frac{l^6}6+
 e^{-aL^4/2}\frac{\sqrt\pi}8(2/a)^{3/2}\right].
$$

Both are below $10^{-20}$. The enclosure gives $|F(p_0)|<2\times10^{-12}$ and $|F'(p_0)|>1.8$. On the disk of radius 1/8 the bound is 577 since $\sigma>1/4$ and $|p|<6$. On the circle of radius $r_0=10^{-10}$ the Cauchy tail after linear order is bounded by $577(8r_0)^2/(1-8r_0)<4\times10^{-16}$. Adding the constant error still leaves less than $|F'(p_0)|r_0$. Rouché's theorem against the linear monomial gives one simple zero $p_*$ there. Its square $z_*$ lies in the earlier box. The growing branches $\sqrt{z_*-q^2}$ and its conjugate have strictly positive real parts for every real q, decreasing from .37559833 to .11312222 at q=16. This is a continuum calculation. The branch is not a finite matrix eigenvalue.

## Can compact sources and separated sensors remove the pole?

A nonnegative smooth unit-integral pulse g supported in $[0,1/4]$ has $|\tilde g(p_*)|>.73$. Rotate by $e^{i\Im(p_*)/8}$ and use $e^{-\Re(p_*)/4}\cos(\Im(p_*)/8)$ as the lower bound on the real part. Thus a positive compact scalar source with any nonnegative unit spatial bump couples. An isolated conserved positive mass cannot turn on and off with compact spacetime support because its total energy is constant. Gravity requires another test.

Let $e=\mathrm{diag}(1,-1,0)$, $H_{ij}=e_{ij}\psi(\mathbf x)g(t)$ with $\psi$ smooth, compact, nonnegative and of integral one. Set

$$
 \delta T^{00}=\partial_i\partial_j H_{ij},\quad
 \delta T^{0i}=-\partial_t\partial_j H_{ij},\quad
 \delta T^{ij}=\partial_t^2 H_{ij}.
$$

Flat conservation holds by commutation. The total added energy and momentum vanish. The perturbation is signed. A static smooth compact dust background strictly positive over the drive region can dominate all components for sufficiently small drive amplitude, keeping the total stress inside the dominant energy cone there. Compare drive on and off with identical initial history. This is a kinematically admissible prescribed modulation in linear response. No free material, pump, stable self-gravitating baseline or autonomous actuator is derived.

Use a disjoint smooth unit spatial window to read $-2 e^{ij}R^{(1)}_{0i0j}$ in a supplied inertial frame. This is a tidal observable, insensitive to a pure linear gauge perturbation. With unit metric coupling $h_{\mu\nu}=G(z)(T_{\mu\nu}-\eta_{\mu\nu}T/2)$ and zero initial perturbation, at $\mathbf q=0$ only the spatial time derivative of the strain survives. The numerator multiplying G per unit drive is $N(p,0)=2p^4\tilde g(p)$, whose magnitude exceeds 900 at the pole. Translation of either window does not change this zero-momentum coefficient.

One Fourier component alone would have zero measure. To check survival in the localized signal, approach $p_*$ from $\Re p>\Re p_*$ and set $\lambda=\sqrt{p^2-z_*}$ with positive real part. The [0362 global count](../LAW-0362/poles.md) and large-z bound ensure the spatial integral is holomorphic in that open right half-plane, agreeing with the causal Laplace solution from large real p. For real spatial momentum away from zero it extends locally across $p_*$, since no other singularity lies on $z_*+[0,\infty)$ and smooth compact windows give rapid decay. Near zero split off the simple pole with residue $R_*=2\mu p_*/F'(p_*)$. The angular mean of N is $N(p,0)+O(q^2)$ by smoothness and parity of the integration. In the $d^3q/(2\pi)^3$ convention the singular part, up to terms analytic in p and higher orders, is

$$
 \frac{R_* N(p,0)}{2\pi^2}\int_0^b\frac{q^2}{q^2+\lambda^2}\,dq
 =\frac{R_* N(p,0)}{2\pi^2}\left[b-\lambda\arctan(b/\lambda)\right]
$$

for any sufficiently small fixed b. The nonanalytic term is $-R_* N(p_*,0)\lambda/(4\pi)$. Higher even powers of q in the angular Taylor series first contribute nonanalytic terms of order $\lambda^3$. Consequently a separated causal tidal response cannot be polynomially bounded in time, since its Laplace transform would then be holomorphic for every $\Re p>0$. The coefficient does not depend on separation at this order for fixed windows. The expansion is nonuniform in separation and gives no instantaneous signal. It does not establish a nonlinear late-time waveform.

A static positive-axis evaluation of $G(q^2)$ therefore cannot be assumed to describe causal settling. Advanced data, projection of the growing pole, a different equation or an explicitly restricted source family would change the problem. The Bessel bounds, analytic continuation and compact-source argument are analytical. Only the displayed local disk and numerical inequalities are interval checked here.
