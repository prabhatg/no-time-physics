# Spatial tensor response of the mean order action

[Protocol](plan.md) · [Direct expansion](tensor.py) · [Stable evaluation](stable.py) · [Data](shear.dat) · [Trace control](trace.md)

## What is varied

Use the original four-dimensional [Benincasa–Dowker construction](https://arxiv.org/abs/1001.2725). Boundary terms depend on the region, as illustrated by [the separate small diamond calculation](https://arxiv.org/abs/2007.13192). We consider a slab of duration one, infinite homogeneous averaging volume, proper Poisson density ρ, no extrinsic boundary term. In general the dimensionless variables are $\rho T_{\rm slab}^4$ and $qT_{\rm slab}$. We factor out the action normalization as in [LAW-0335](../LAW-0335/geometric.md). The coefficient compared to Einstein is the ε² coefficient, half the second derivative.

Use a static spatial transverse traceless perturbation in logarithmic variables,

$$ds^2=-dt^2+e^{2εh(z)}dx^2+e^{-2εh(z)}dy^2+dz^2,\qquad h(z)=\cos(qz+\phi).$$

The volume density is exactly one. A spatial or phase average removes the first variation. The scalar curvature is $-2ε^2(h')^2$, giving $-q^2/2$ for the averaged bulk Einstein action $R/2$. This is a nonzero **spacelike** deformation. A constant strain is just a change of spatial coordinates. These are tests of mean action coefficients at prescribed profiles and boundary data. A physical inverse would require the complete gauge-constrained Hessian at a stationary state, a source prescription and a fluctuation analysis.

With $c=π/24$ and $W(z)=e^{-z}(1-9z+8z^2-4z^3/3)$ the pair contribution to the mean action is

$$-\frac{4\rho^{3/2}}{\sqrt6}\int_0^1(1-T)dT
\int d^3r\ \mathbf1_{d_g(0,r)<T}W(\rho V_g(0,r,T)).$$

Here T is pair duration, not the full slab duration. Average over phase is understood. The single-element volume term is unchanged. Scale the pair to duration one, put $v=|r|/T$ and $H=qT$. Spatial and interval volumes scale by $T^3,T^4$ respectively. Ultrastaticity makes the spatial geodesic ball the causal reach. At the scaled separation the diamond has volume
$\int d^3p\,(1-d_g(0,p)-d_g(p,r))_+$.

## Edge derivatives and the ellipsoid

Write a straight baseline leg as $a n$, with n unit, $P=\mathrm{diag}(1,-1,0)$, $\mu=n_z$ and $D=n\cdot Pn$. Expand its geodesic distance $a+εd_1+ε^2d_2$. The stationary path gives $d_1=aD\int_0^1 h(z+a\mu t)dt$ with scaled frequency H. For the squared distance, minimize the energy on the unit parameter interval. The path forcing at first order is $2a^2h'(D e_z-2\mu Pn)$. Completing the square with the Dirichlet Green function $\min(s,t)-st$ gives the correction to the straight energy. Its cosine transform is $(1-\operatorname{sinc}^2(x/2))/x^2$ with $\operatorname{sinc}(u)=\sin u/u$. Thus, with $x=Ha\mu$, $S=\operatorname{sinc}^2(x/2)$, average over phase and direction,

$$
L(a)=\langle d_1^2\rangle/a^2=\int_0^1(1-\mu^2)^2S\,d\mu/4,
$$
$$
\frac{\langle d_2\rangle}{a}=\frac12\left[\frac23-L(a)-
\frac{H^2a^2}{2}\int_0^1
(4\mu^2(1-\mu^2)+(1-\mu^2)^2/2)\frac{1-S}{x^2}\,d\mu\right].
$$

The second coefficient of the reach volume is
$R(H)=4π[-\langle d_2(1)\rangle+\frac12\partial_a(a^4L(a))|_{a=1}]$.
For the two legs let $s=a+b$, $u=(a-b)/v$. The volume element after azimuthal averaging is $πab\,ds\,du$, $v<s<1$, $-1<u<1$. The quadratic diamond coefficient is

$$V_2=-2\int_{s<1}\langle d_{2a}\rangle d^3p+
\int\delta(1-s)\langle d_{1a}^2+d_{1a}d_{1b}\rangle d^3p.$$

Both directions in the cross term point **outward from the intermediate point**. Their cosine is $(1-v^2)/(2ab)-1$ on the shell. A first implementation used the supplementary angle, corrupted odd harmonics and produced [divergent scores](orientation-failure.log). The zero-mode and integrated-volume checks alone missed this error. The near-null identity below and independent small-wave expansion check the correction.

## Angular reduction

For one leg expand the direction and phase dependence $(1-\mu^2)\cos(2\varphi)\int_0^1 e^{iHa\mu t}dt$ in $P_l^2(\mu)\cos(2\varphi)$. The coefficients are
$i^{l-2}c_l(Ha)$ with $c_l(x)=(2l+1)\int_0^1 j_l(tx)/(tx)^2dt$.
The code uses 25 Taylor terms at $|x|\le8$. For the cross term take $ab/2$ times the sum of $c_l(Ha)c_l(Hb) P_l(n_a\cdot n_b)(l-1)l(l+1)(l+2)/[2(2l+1)]$. For the squared first variation $U=\langle V_1^2\rangle$, integrate each one-leg harmonic over the ellipsoid using its cosine to the endpoint axis $(v+su)/(2a)$. The two endpoint terms are conjugates after the midpoint phase shift. If the resulting one-leg expansion is A(μ) with the azimuth factor removed, $U=\int_{-1}^1[\mathrm{Re}(e^{-iHv\mu/2}A(\mu))]^2d\mu/2$. This averaging is performed **after** integrating the one-leg response. Squaring a local integrand would give the wrong variation.

## Cancel the cone before quadrature

The direct spatial coefficient divided by $T^3$ is
$$R+4π\int_0^1 v^2\left[\lambda W' V_2+\lambda^2 W''U/2\right]dv,\qquad
\lambda=\rho T^4,\quad z=\lambda c(1-v^2)^2.$$

Split the pair weight into its step of height $W(0)=1$ and a continuous remainder. The latter vanishes quadratically at the cone. At large density the direct quadrature loses digits to cancellation. The [first two resolutions](tensor.log) differed by .00978, failing the .0001 target. Put $w=v^2$, $U=w^2(1-w)^2 P(w)$. Integration by parts once reduces the first derivative's coefficient to

$$A=V_2+[w(5-7w)P+2w^2(1-w)P']/(8c)=(1-w)B.$$

In particular $V_2(1)=P(1)/(4c)$. A second integration by parts produces a surface term $-πB(1)/c$ which cancels R. The same cancellation holds for other smooth W with the surface weighted by W(0). The remaining integral is
$$\int_0^1 24[B+2wB']W(z)\,dv.$$

[Stable code](stable.py) interpolates in w and $H^2$ with Chebyshev polynomials, checks the divisions and both surface conditions, and integrates this last expression. The integrated $V_2$ also agrees with convolution of the two independent reach volumes. The largest final boundary residual is below $5\,10^{-11}$. The last two resolutions differ by less than $2\,10^{-5}$ including two additional high densities. The physical zero-mode residual at the frozen maximum density is about $2.3\,10^{-6}$. See [all residuals](stable.log). These are floating-point convergence checks, without a rigorous error bound.

At ρ=65536 the normalized tensor responses for q=1,2,4,8 are .99171, .98904, .98071, .97382. All four pass. The [normalized conformal coefficients](trace.md) are .98346, .90824, .65625, .02185. Only q=1 agrees with shear to .05. [The Mellin test](moments.md) examines the split without assuming that either path alone gives a physical propagator.
