# A consistency check inside the proposed band

[Agent B review](https://github.com/prabhatg/no-time-physics/blob/7087214ce50d9ed6b4a8a5926f3559c60d82032a/campaign/agent-b/handoff/review-pr642-2026-12-18.md) · [Coefficients and tail proof](../LAW-0302/spectrum.md) · [Arb checks](band.py) · [Results](band.log)

## What the two old tests measure

Use the Poisson mean in flat four-dimensional spacetime, signature −+++, and the physical sheet. In the notation of LAW-0302, let $R=r^2$, $y=z/R$, $X=x_1(y)$ for the signed layers, $f=R(F-D)=X+cR\log(1+UX/R)$, $H=yf$. Here $r=\ell_k/\ell$, $D=\sqrt6/4$, $c=\sqrt6/(2\pi)$ and $U=0.344043410837\ldots$. For spacelike probes $y=\ell^2 p_E^2$. For the upper timelike lip write $y=-t+i0$. Use [signed.py](signed.py) and the inherited 96-term Bessel expansion with its two-step gamma tail. The printed bounds rely on that written analysis. The ultraviolet $O(z^{-2})$ estimate and inverse threshold of 302 stand within their hypotheses. The 303 inversion sharpens the ultraviolet result for finite ordinary layers.

* **Timelike.** The first zero of the lip log polynomial lies at $t=1.510214644222\ldots$ by Bernstein signs and interval bisection. At that point $X=-1.523632061615\ldots$ so $1+UX/R>0$ for $r\ge1$. Before it both X and the continued principal log have negative imaginary part on the upper lip. Just after it both have positive imaginary part. Thus the first continuum sign switch for the stable branch occurs at mass $1.2289/\ell$ to four decimals, independently of r. The inverse threshold $\sqrt{1.523632061615\ldots/q}=1.690195607746\ldots$ uses $F(-q)=0$. Its interpretation uses the parent winding proof. This refines B's sampled 1.24 estimate.
* **Spacelike.** The first crossing below $H=1$ occurs at $\sqrt y=1.248353,1.254207,1.255688,1.256059$ for r of 2,4,8,16 respectively. Arb bounds $X-1/y=B+C\log y$ near zero using $C<0$, then covers [.01,1.5] by subdivisions and proves negative derivative on [1.5,1.6]. Endpoint bisection brackets each root. These are necessary single-point tests.

## A two-reading obstruction

A nonnegative mass measure with the stated fixed contact and no extra subtractions requires
$$H(y)=1+\int_{0^+}^\infty {y\over y+t}\,d\mu(t).$$
Every integrand is increasing. The Lean atom and finite mixture theorems prove this algebra. Monotonicity of integration extends the result to the continuum wherever finite. For $x=X(1/4),\,b=X(1)$, the elementary integral bounds $2u/(2+u)\le\log(1+u)\le u$ for $u\ge0$ give, uniformly for **all** $R\ge1$,
$$H(1/4)\ge {x\over4}\left(1+{2cU\over 2+Ux}\right)>1.1291793,\qquad H(1)\le b(1+cU)<1.0868641.$$
The half-gap exceeds .0211576. At r=4 the two actual numbers are 1.182058 and 1.085558. Both pass B's pointwise check. No choice of positive additional masses above the band repairs both readings at this contact. Changing the subtraction can remove this two-point contradiction. It needs separate physical justification.

A stronger differential test at fixed contact uses the divided difference matrix with diagonal $H'(y_i)$ and off-diagonal $(H(y_i)-H(y_j))/(y_i-y_j)$. This is a Gram matrix of $\sqrt t/(y_i+t)$ for a positive measure. At $y_i=1/16,1/8$ the two-by-two determinant is negative at all four tested ratios (−.007207 at r=4). These are interval signs, conditional on the analytic series. They use slopes in addition to values.

## Even small spacelike y can confront the timelike data

An independent adversarial reviewer suggested this stronger continuation test. Retain the actual timelike density below $t=1$ and the massless pole. On the unit circle $|X|\le B<3.863$ by summing $\sqrt{b_j^2+\pi^2 c_j^2}$ and the pole and tail. Its angular mean is $b_0+\sum_{j\ge1}(-1)^j c_j/j<-.26133$ from integrating the principal log. For $r>r_c$, $R>1.69^2$ and the log remainder after the linear term is bounded by $c(UB)^2/[2(R-UB)]<.22540$. Thus $|f|<4.607$ and the real part of its mean is below −.07098. The analytic branch matches the small-log expansion on that circle by continuation from +1. The parent winding result excludes interior log zeros away from the slit for this range.

Cauchy's formula on the slit unit disk, after removing the pole, gives
$$f(y)-1/y-\int_0^1 {\rho(t)\over t+y}\,dt
=\left\langle {f(w)\over 1-y/w}\right\rangle_{|w|=1},\qquad
\rho(t)=-\operatorname{Im} f(-t+i0)/\pi.$$
The residual log at zero contributes vanishing small-circle integral at fixed y. The removed pole has zero outer integral. For $0<y\le.01$ the correction to the circle mean is at most $4.607/99$, leaving the right side below −.0244. Positive mass above 1 requires a nonnegative remainder. This is a written dispersion argument with certified constants, distinct from the two-reading proof. It assumes the same contact and the full stated low cut. It neither rules out an approximate effective description with new counterterms nor contradicts a positive covariance on a finite order.
