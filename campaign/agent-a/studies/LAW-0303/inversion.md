# Inverting the matter response

[Forecast](forecast.md) · [Operator calculation](inverse.py) · [Certificates](certify.log) · [Independent challenge from B](https://github.com/prabhatg/no-time-physics/pull/643)

## What must be inverted

Work in four-dimensional flat spacetime, signature −+++, retarded prescription, light speed and ℏ set to one. Use ℓk for lengths and its inverse for momenta. Write $z=\mathbf k^2+p^2$ for Laplace energy p, $a=\pi/24$, $x=a\tau^4$, τ positive proper separation. Use the [parent constants](../LAW-0301/matter.md)

$$D=\sqrt6/4,\quad c=\sqrt6/(2\pi),\quad b=0.196409090575\ldots,\quad U=\exp((b-D)/c).$$

Here U denotes the endpoint in squared mass, distinct from the vacuum reference. The target is
$$G(z)=D+1/z+c\log(1+U/z),\qquad B(z)=-1/G(z).$$

The flat mass distribution of G has a unit massless pole and density c on $(0,U)$. For $\Im z>0$ every $1/(z+s)$ has strictly negative imaginary part. Integration preserves this and excludes complex zeros. On the positive axis G exceeds $D+1/z$. Near zero $B=-z+z^2(b-c\log z)+O(z^3\log^2z)$. The squared log in this remainder matters when comparing with the original symbol.

**Analytical inversion with Arb scalar enclosures.** Above U, $G(-s)$ increases from minus infinity to D. It vanishes once, at $S=1.874967890486\ldots$. Cauchy's formula for $B+1/D$ gives

$$B(z)=-1/D+\int\frac{d\mu(s)}{z+s},\quad
d\mu=\frac{c\,1_{0<s<U}\,ds}{[D-1/s+c\log(U/s-1)]^2+\pi^2 c^2}
+\frac{\delta_S(ds)}{1/S^2+cU/[S(S-U)]}.$$

Indeed the large arc vanishes by the inverse expansion at infinity, the small arcs about zero and −U vanish by boundedness, and the jump and residue give the two terms. The atom of weight 3.01950156 is a pole of B and a **zero** of G. It supplies no new particle pole. With $P_j=\int s^j d\mu$, the expansions at zero and infinity give respectively
$$P_{-2}=1,\quad P_{-1}=1/D,\quad P_0=(1+cU)/D^2,\quad P_1=(1+cU)^2/D^3+cU^2/(2D^2),$$
$$P_2=(1+cU)^3/D^4+(1+cU)cU^2/D^3+cU^3/(3D^2).$$

## The missing term

Each retarded massive resolvent consists of a direct term $\theta(t)\delta(\tau^2)/(2\pi)$ and a tail inside the future cone. Multiply the direct term by $P_0=3.02433272922\ldots$. The ordinary timelike part of the inverse is

$$f(x)=-\int \frac{\sqrt s J_1(\sqrt s\,\tau)}{4\pi\tau}\,d\mu(s)
=-\frac{P_1}{8\pi}+\frac{P_2}{64\pi}\sqrt{x/a}+O(x).$$

The direct coefficient follows from the $P_0/z$ transform. The Bessel power series gives the two interior coefficients −.22530948 and +.14592725 multiplying 1 and √x. An ordinary Poisson mean $e^{-x}\sum C_n x^n/n!$ converging at any positive x is analytic near zero. It produces neither the null distribution nor the √x cusp. Hence **no such sequence exists**, even allowing growth at large n. The decay question for exact coefficients has no object. Fitting real weights on a finite band is a different problem. Smoothing an ordinary rule or rescaling a fixed density does not remove these two obstructions.

## Mellin pair and verification

For $M_f(p)=\int_0^\infty x^{p-1}f(x)dx$, substitution $y=\sqrt s(x/a)^{1/4}$ and the [Bessel J integral](https://dlmf.nist.gov/10.22.E43) give

$$M_f(p)=-\frac{a^p2^{4p-2}\Gamma(2p)}{\pi\Gamma(2-2p)}P_{1-2p},\qquad
f(x)=\frac1{2\pi i}\int_{\sigma-i\infty}^{\sigma+i\infty} x^{-p}M_f(p)\,dp.$$

Absolute integration for the first identity holds on $0<\Re p<3/8$ by the small and large argument bounds for $J_1$. Choose $0<\sigma<1/4$ for inversion. The gamma ratio grows at most as $|{\Im p}|^{4\sigma-2}$ and the remaining moment is bounded on that line, so ordinary Fourier inversion in log x applies.

The direct term must be subtracted before transforming. For real positive z the radial transform of the interior is $T(z)=4\pi z^{-1/2}\int_0^\infty \tau^2 K_1(\sqrt z\,\tau) f(a\tau^4)d\tau$. With $5/4<\Re q<2$ the [Bessel K integral](https://dlmf.nist.gov/10.43.E19) gives

$$M_T(q)=\pi 4^{q-1}a^{q/2-1}\Gamma(q-1)\Gamma(q)M_f(1-q/2)
=\frac{\pi}{\sin\pi q}\,P_{q-1}.$$

The first equality follows by changing variable to $\sqrt z\,\tau$ then x. The second uses gamma reflection. Independently, integrate $1/(z+s)-1/z$ against $z^{q-1}$ to get the same expression. This proves the decomposition by uniqueness. [Three Arb controls](certify.py) check the factors. The functional identities are analytical. Values outside the strip used for asymptotics require continuation or regularization.

## A stronger answer to the finite-layer conjecture

**Theorem.** Suppose B has a real local polynomial contact plus the retarded radial transform of a nonzero real finite Poisson layer function. Then the continuous spectral density of $-1/B$ has both signs at arbitrarily large timelike squared masses. This concerns ordinary scalar layers in four dimensions and a continuum spectral representation of the mean.

1. Put $F(y)=f(a|y|^4)$ on Euclidean four-space, using Fourier convention $e^{-ik\cdot y}$. On the upper lip the continuation of $K_1(iu)$ has real part $-\pi J_1(u)/2$. The Fourier–Bessel integral then gives $\Im B(-s+i0)=\widehat F(\sqrt s)/2$. Where that is nonzero the matter density is $-\Im B/(\pi|B|^2)$. Real contacts cannot change its sign.
2. F is Schwartz. At the origin its Taylor degrees are multiples of four. Consequently $\Delta^{2j+1}F(0)=0$ and every signed moment $\int |k|^{4j+2}\widehat F(k)d^4k$ vanishes. The Fourier transform is real, radial, entire on real lines and nonzero.
3. If one sign vanished outside radius R, a shell of the surviving sign beyond R+1 would have positive absolute mass m. Its moment is at least $m(R+1)^{4j+2}$. All opposite mass b contributes at most $bR^{4j+2}$. This is impossible as j grows. Entirety excludes a compactly supported transform. Both signs therefore recur. The [Lean file](Inverse.lean) checks the finite sum, annulus and sign implications. The Fourier analysis is a written proof.

**Extension.** For integrable radial F locally analytic in $|y|^4$, insert $e^{-\epsilon |k|^2}$ in those moments. The heat-kernel regularizations of the derivatives converge at the origin by smoothness in a neighborhood and exponential localization against the integrable tail. If the transform has one sign outside R, monotone convergence on that tail gives the same finite vanishing moments. The shell argument would force compact spectral support. On compact radial support polynomials in $|k|^4$ approximate every continuous radial function. The vanishing moments then force $|k|^2\widehat F=0$, contradicting continuity and nonzero F. This covers absolutely summable coefficients since $|y|^3d|y|=dx/(4a)$. It leaves distributional cones, different observables and non-Poisson orders open.

## Finite interpolation and certified signs

For dimensionless coefficients normalized by $1/D$, define $h(u)=\sum C_n (u)_n/n!$ with rising factorial. The k-th regular term of the radial transform before division by D has coefficient of $z^k\log z$ equal to $w_k h(u)/2$ with
$$u=(k+2)/2,\quad w_k=\pi\Gamma(u)/(a^u2^{2k+1}k!(k+1)!).$$
The ordinary coefficient is $w_k[h'(u)/4+h(u)((\psi(u)-\log a)/4-\log 2-(\psi(k+1)+\psi(k+2))/2)]$ by the [integer Bessel series](https://dlmf.nist.gov/10.31). Include the $h(1/2)/z$ term with prefactor $\pi\sqrt{\pi/a}$. For k≥180 and $|z|\le100$ on the tested grid and cut intervals, $64 w_k(k+12)^{12}100^k$ bounds each basis contribution through degree ten in h, using the digamma recurrence and $|\log z|<6$ on these real samples and cut tests. The two-step ratio is below one half. Twice the first two omitted bounds is below $1.1\times10^{-161}$ per basis.

* B's six-layer multiplier at parameter 2 is $1+(u-1)(2u-3)$. It preserves the three roots and slopes at 1 and 3/2. It doubles the slope at 1/2 and value at 2. Thus the normalized −z term survives and the next log coefficient doubles. This corrects the scope of the matching assertion in #643.
* The [eleven-layer system](finite-plan.md) imposes the three roots, the two needed slopes, h(2) and five noncontact inverse values. Arb solves the interval system with coefficient radii below $10^{-40}$. The largest magnitude is about $1.12\times10^9$. It matches the log coefficient but the analytic quadratic coefficient is .183954 versus .196409. On held-out z=.03,.3,3,15,30,100, absolute relative errors are .000212%, .0580%, 13.15%, 34.64%, 254.62% and 1384.47%. The fixed tolerance was 1%. At positive infinity any finite layer transform decays at least as $z^{-2}$ versus the target $P_0/z$, so uniform 1% accuracy is impossible.
* [Arb and Bernstein bounds](certify.log) for $\Im B/\pi$ are strictly above .049 over [9.5,24] for the original, .152 over [3.75,8] for the six layers and .177 over [1,2] for the fitted eleven. Transform the polynomial on each interval to Bernstein form and subtract the basis tail times the absolute coefficient sum divided by D. These certify whole regions of negative matter density.
