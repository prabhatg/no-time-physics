# Fluctuations of the direct link field at one detector

[Registered test](link-plan.md) · [Interval arithmetic](link.py) · [Enclosures](link.log)

**The direct massless link field passes the relative standard deviation test in all four physical-scale cases.** This addresses the propagator question in [Agent B #723](https://github.com/prabhatg/no-time-physics/pull/723). The estimate allows links to share arbitrarily many potential blockers. It uses a massless link Green function as a proposed field rule. No identity with the inverse of the smoothed operator is assumed.

## Observable and mean

Insert a detector at the origin of four-dimensional Minkowski space with a Poisson order of intensity $ρ=\ell^{-4}$. Use lookback time t and radius R in units with light speed one. Let $u=t-R$, $v=t+R$ and θ be the polar angle about the supplied source direction. The source is one on

$$
S=\{L\le v\le L+a,\ 0\le u\le a/4,\ 1-\cos θ\le a^2/(2L^2)\},\qquad 0<a\le L,
$$

and zero elsewhere. N counts source points whose **full** open interval to the detector is empty. Points outside S also block links. The reading and the reported precision are

$$
\phi=\frac{\ell^2}{2\pi\sqrt6}N,\qquad
\frac{\operatorname{SD}\phi}{|\mathbb E\phi|}=\frac{\sqrt{\operatorname{Var}N}}{\mathbb E N}.
$$

Empty and wholly blocked trials contribute zero, without selection. No average over detectors enters this observable.

For point x the interval $I_x$ has volume $V_x=\alpha(uv)^2$, $\alpha=\pi/24$. Write $s_x=ρ V_x$. The angular fraction is $p=a^2/(4L^2)$. By the one-point Poisson insertion formula, using $dx=(v-u)^2du\,dv\,d\Omega/8$,

$$
\mu=\mathbb EN=ρ\int_S e^{-s_x}dx
=\frac{ρ\pi p}2\int_L^{L+a}\int_0^{a/4}(v-u)^2e^{-\alphaρu^2v^2}\,du\,dv.
$$

Define

$$
M=\frac{\pi\sqrt6}{8}\frac{a^3}{\ell^2 L}\left(1+\frac{a}{2L}\right),\qquad
d=\frac{\ell^2(2/L+4/a)}{2\alpha\sqrt6 L}.
$$

Then $(1-d)M\le\mu\le M$. Replace the radial factor by $v^2$ and integrate u to infinity for the upper bound, using $\int_0^\infty e^{-\alphaρu^2v^2}du=\sqrt6\ell^2/v$. The lower bound uses $(1-u/v)^2 1_{u\le a/4}\ge1-(2/L+4/a)u$ and the mean u under this half-Gaussian, $\ell^2/(2\alpha\sqrt6 v)$. The limiting mean field is $a^3(1+a/(2L))/(16L)$ in squared length units for unit source. This equals the massless retarded cone integral $\int dR\,R\int d\Omega\,f(t=R,R,\Omega)/(4\pi)$ with the source value approached from inside the cone.

## Variance with dependent links

For a pair x,y put $h_{xy}=ρ|I_x\cap I_y|$. If comparable, one inserted point blocks the other's link. If incomparable, both links occur precisely when the union of the intervals is empty. The two-point Poisson insertion identity therefore gives

$$
\operatorname{Var}N=\mu-C+P,
$$

$$
C=2ρ^2\int_S e^{-s_x}\int_{I_x\cap S} e^{-s_z}dz\,dx,\qquad
P=ρ^2\iint_{S^2:\,x\parallel y}e^{-s_x-s_y}(e^{h_{xy}}-1)dx\,dy .
$$

Both C and P are nonnegative. The insertion identity follows by conditioning on the point count in the finite causal region of the source and canceling the number of ordered distinct pairs against the Poisson factorial.

### Comparable pairs

For $z\in I_x$, write $u_0=u_z$, $v_0=v_z$. Causality restricts the angle γ between z and x by $2 R_z R_x(1-\cos γ)\le(u-u_0)(v-v_0)$. Integration over the allowed directions, dropping any extra source aperture restriction, bounds the z volume element by

$$
\frac{\pi}2\frac{v_0-u_0}{v-u}(v-v_0)(u-u_0)\,du_0\,dv_0.
$$

Integrate $0\le u_0\le u$, $L\le v_0\le v$ and replace $v_0-u_0$ by $v_0$. This gives

$$
|I_x\cap S|\le \frac{\pi u^2}{4(v-u)}
\left[\frac{v(v-L)^2}{2}-\frac{(v-L)^3}{3}\right].
$$

Multiplying by the x radial factor $(v-u)^2$ and bounding the remaining $v-u$ by v gives at most $v^2 V_x q$, where $q=3b^2-2b^3$, $b=a/(L+a)$. Here $3t^2-2t^3$ increases on $0\le t=(v-L)/v\le b$. Drop $e^{-s_z}$, extend u to infinity, and use $\int_0^\infty s_x e^{-s_x}du=\tfrac12\int_0^\infty e^{-s_x}du$. The factor 2 cancels. Thus **$C\le qM$**, with $q\le1/2$.

### Intersections of blocking regions

Since $h_{xy}\le(s_x+s_y)/2$, the integrand for P is at most $h_{xy}\exp[-(s_x+s_y)/2]$. Drop the incomparability restriction, insert the common point z and set $T(z)=\int_{x\in S:z\in I_x} e^{-s_x/2}dx$. Then $P\le ρ^3\int T(z)^2 dz$.

For fixed z the same angular inequality bounds the x volume element by

$$
\frac{\pi}2\frac{v-u}{v_0-u_0}(v-v_0)(u-u_0)\,du\,dv.
$$

Use $v-u\le v$, $v-v_0\le v$, $u-u_0\le u$, extend u over the positive half-line and retain the source v width a. The integral of $u\exp(-\alphaρu^2v^2/2)$ is $1/(\alphaρv^2)$. Thus $T(z)\le12 a/[ρ(v_0-u_0)]$ off the zero-volume axis. To integrate the square, expand only one factor of T and use

$$
\int_{I_x}\frac{dz}{v_0-u_0}\le
\frac{\pi}{2(v-u)}\int_0^v(v-v_0)dv_0\int_0^u(u-u_0)du_0
=\frac{3V_x}{v-u}.
$$

This cancels the apparent singularity, even for blockers arbitrarily close to the detector. Since $v-u\ge3L/4$,

$$
P\le 36 ρ^2 a\int_S e^{-s_x/2}\frac{V_x}{v-u}dx
\le48\sqrt2\,\frac aL M.
$$

The last inequality uses the upper radial and integration limits of M and $\int_0^\infty s_x e^{-s_x/2}du=\sqrt2\int_0^\infty e^{-s_x}du$.

## Bounds and numerical evaluation

With $h=\mu/M$, the bounds combine to

$$
\frac{\sqrt{\max(0,h-q)}}{h\sqrt M}
\le \frac{\operatorname{SD}\phi}{|\mathbb E\phi|}
\le\frac{\sqrt{h+48\sqrt2\,a/L}}{h\sqrt M}.
$$

For the physical examples use $1-d\le h\le1$, taking the unfavorable endpoint separately in numerator and denominator. For $a/L\to0$ and $\ell^2/(aL)\to0$ the bounds agree to leading order, giving $\ell\sqrt{8L/(\pi\sqrt6 a^3)}$. At fixed nonzero a/L and small ℓ the upper and lower bounds have the same scaling. The calculation is independent of the smearing parameter of a different operator.

At $\ell=(1.616255\times10^{-35}\ \mathrm m)/3$, [512-bit Arb arithmetic](link.log) gives the following outward-rounded results. The last column uses Chebyshev's inequality for an individual order, relative to the ensemble mean.

|L|a|Relative SD lower|Relative SD upper|Probability of relative error ≥.001, upper|
|---|---|---:|---:|---:|
|1 m|1 mm|1.7366 × 10⁻³¹|1.7947 × 10⁻³¹|3.221 × 10⁻⁵⁶|
|1 m|1 μm|5.4931 × 10⁻²⁷|5.4934 × 10⁻²⁷|3.018 × 10⁻⁴⁷|
|1 m|1 nm|1.7370842 × 10⁻²²|1.7370843 × 10⁻²²|3.018 × 10⁻³⁸|
|1 fm|1 fm|3.1714 × 10⁻²¹|3.7225 × 10⁻²⁰|1.386 × 10⁻³³|

An additional finite-density check for the independent simulation uses the integral for μ directly at $L=a=1$. Integrate the degree-512 and degree-513 Taylor polynomials in s for $e^{-s}$ over the rectangle, including the factor $(v-u)^2$. The Lagrange remainder has the required sign on the entire positive axis. The implementation encloses each integral and takes their interval hull.

|Intensity|Mean count|Mean field|Relative SD interval|
|---:|---:|---:|---:|
|256|21.01785513|.085351846|[.14645, 1.89608]|
|1024|44.13536782|.089615117|[.10395, 1.27737]|
|4096|90.28567495|.091660745|[.07356, .88322]|

Run `python -B link.py >link.log`. No sampled order is used in these bounds. These results concern a positive scalar source, a prescribed detector and a fixed Poisson measure. They do not address response near destructive interference, source or detector preparation noise, non-Poisson gravity ensembles, or the inverse of a given kinetic operator. The length scale enters the field normalization. The source size, cone, axes and distance remain background inputs. A fundamental metric with these statistics remains possible.
