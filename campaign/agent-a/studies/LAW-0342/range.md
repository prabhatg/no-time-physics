# Exactly where do growing modes return?

[Registered challenge](range-plan.md) · [Arb certificate](range.py) · [Enclosures](range.log)

The $(3,-4)$ rule gives a **finite** stability interval. Here stability means absence of exponentially growing poles of the flat, homogeneous **mean retarded response**. No assertion about positivity of a quantum state or each random sample follows from counting those poles. The mass parameter is $\eta=m^2\ell^2$. Define
$$
\eta_1=0.656326435491233143\ \ (\pm4.93\times10^{-19}),\qquad
\eta_2=36.2998555136346419\ \ (\pm3.49\times10^{-17}).
$$

|Mass range|Growing conjugate pole pairs|Other result|
|---|---:|---|
|$0<\eta<\eta_1$|0|Includes all $0<\eta\le10^{-8}$|
|$\eta=\eta_1$|0|A marginal pair on the cut|
|$\eta_1<\eta<\eta_2$|1|No positive-real-axis root|
|$\eta=\eta_2$|1|One additional marginal pair|
|$\eta>\eta_2$|2|Both pairs persist|

The massless rule has no growing pole and retains its zero-frequency singularity. In the first finite interval the real timelike continuum near zero has the desired sign but **the full continuum fails spectral positivity**. The threshold calculation below is independent of a small-mass perturbation around the original link pole. The proof uses the same radial normalization and K₁ series as [LAW-0341](../LAW-0341/mass.md).

## Mean and notation

Put $\alpha=\pi/24$, $j=1/(2\pi\sqrt6)$ and $u=\tau/\ell$ for proper time τ inside the past cone. The mean weight on two inserted endpoints is $f(u)=(3-4\alpha u^4)e^{-\alpha u^4}$. With Laplace momentum q and spatial momentum p set $y=\ell^2(q^2+|p|^2)$, using the principal square root and logarithm. Let
$$
K(w)=wK_1(w),\qquad I_f(y)=\int_0^\infty u f(u)K(u\sqrt y)\,du,\qquad F(y)=4\pi j I_f(y).
$$
The massless response is $\ell^2F(y)/y$. The normalization $F(0)=1$ follows because the mean of $\alpha u^4$ under $u e^{-\alpha u^4}du$ is 1/2. On expanding the causal chain series, consecutive intervals have independent counts after insertion of their vertices. The absolute ordered-simplex bound and right half-plane summation of [the prior argument](../LAW-0341/mass.md) apply with the bounded scores $3,-4$. The mean massive transfer is therefore
$$
G_\eta(y)=\ell^2\frac{F(y)}{D_\eta(y)},\qquad D_\eta(y)=y+\eta F(y).
$$
Every zero of $D_\eta$ in the open slit plane is a pole for $\eta>0$, since a simultaneous numerator zero would force $y=0$. Every such zero gives a growing mode at $p=0$ via the principal square root with $\operatorname{Re}q>0$. Conversely $y$ is in this slit plane whenever $\operatorname{Re}q>0$ for real p. Thus counting zeros here answers the plane-wave growth question. It gives no growth timescale for localized measurements without a pulse calculation.

On positive real y the factor K is positive decreasing since $K'(w)=-wK_0(w)$. The weight f changes sign only once from positive to negative. Subtracting K at that crossing inside the integral leaves a nonnegative contribution, and the constant contribution is strictly positive by $F(0)=1$. Hence $D_\eta>0$ on the positive axis.

## Large arguments, uniformly to both cut lips

For $\operatorname{Re}w>0$, substitution in the radial integral representation on the positive axis followed by continuation gives
$$
K(w)=e^{-w}\int_0^\infty e^{-v}\sqrt{v(v+2w)}\,dv,\quad
|K(w)|\le 1+\sqrt{\pi/2}|w|^{1/2}.
$$
The bound extends continuously to $\operatorname{Re}w=0$. With $\mathcal D f=f''+3f'/u$, the radial Bessel equation and two integrations by parts give
$$
y I_f(y)=2 f(0)+ I_{\mathcal D f}(y).
$$
Indeed $k(u)=K(u\sqrt y)$ satisfies $k''-k'/u=yk$. The endpoint expression $[u f k'-(2f+u f')k]_0^\infty$ equals $2f(0)$. Smooth even profiles times the rapidly decaying exponential justify repetition. Iterating six times,
$$
y I_f(y)=6+2\sum_{r=1}^{5}(\mathcal D^r f)(0)y^{-r}+y^{-5} I_{\mathcal D^6 f}(y).
$$
Use $x=\alpha^{1/4}u$, $p_0(x)=3-4x^4$ and $\mathcal D^r f=\alpha^{r/2}p_r(x)e^{-x^4}$. The recurrence on each monomial $x^d$ is
$$
x^d\longmapsto d(d+2)x^{d-2}-(8d+24)x^{d+2}+16x^{d+6}.
$$
Zero coefficients are discarded. Define $M_b=\int x^be^{-x^4}dx=\Gamma((b+1)/4)/4$ on the positive half line. Cauchy–Schwarz bounds $\int u^b|\mathcal D^6 f|du$ by
$$
B_b=\alpha^{3-(b+1)/4}\sqrt{M_b\int_0^\infty x^b p_6(x)^2 e^{-x^4}dx}.
$$
Compute the last integral by the same moments. At $T=320$ the [script](range.py) certifies
$$
\frac{|yI_f(y)-6|}{6}
\le \frac{2\sum_{r=1}^{5}|(\mathcal D^r f)(0)| T^{-r}
 +T^{-5}(B_1+\sqrt{\pi/2}\,T^{1/4}B_{3/2})}{6}<.563
\quad (|y|\ge T).
$$
Thus $F=O(1/y)$ on the full slit and $\operatorname{Re}F(-t+i0)<0$ for $t\ge320$. This last sign alone rules out all further positive-mass boundary crossings, even when $\eta$ is very large.

## Finite cut certificate

For $t>0$ evaluate the upper lip as
$$
F(-t+i0)=1+t[P(t)+Q(t)\log t]+i\pi tQ(t).
$$
Let $x=(n+2)/2$ and $\psi$ denote the digamma function. Set
$$
w_n=\frac{\pi\Gamma(x)}{2\alpha^x 4^n n!(n+1)!},\quad
a_n=\frac{\psi(x)-\log\alpha}{4}-\log2-\frac{\psi(n+1)+\psi(n+2)}{2}.
$$
The series for P and Q have respective coefficients
$$
P_n=(-1)^n j w_n [1+(2n+1)a_n],\qquad
Q_n=(-1)^n j w_n (2n+1)/2.
$$
These follow from the link series by applying $3+4\alpha\partial_\alpha$ to the radial integral at fixed j before evaluating α. The zeroth normalization is preserved. In particular $Q(0)>0$. The series and its derivatives converge absolutely on compact intervals by the coefficient ratio.

The certificate uses 320-bit balls. For $n\ge192$, a joint bound for each term of P, Q and Q′ on $[0,320]$ is $10(n+2)^4 w_n 320^n$, using the digamma recurrence, monotonicity and the harmonic sum. Gamma Cauchy–Schwarz gives
$$
w_{n+1}/w_n\le\frac{\sqrt{(n+2)/2}}{4\sqrt\alpha(n+1)(n+2)}
 <\frac{1}{2(n+1)^{3/2}}.
$$
The majorant ratio is below 1/2 from that index on. Twice the first omitted majorant is below $2.04\times10^{-104}$. An initial 160-term bound was about $4.56\times10^{-67}$ and missed the deliberately stricter $10^{-95}$ internal target, so the certificate uses 192 terms. For each unit tile translate the two truncated polynomials to its center with ball arithmetic and enlarge the evaluations by the proven series remainder. Exclude a tile by the strict sign of Q or, above 100, by negative real part. Otherwise certify monotonicity of Q and check both endpoints, subdividing if needed. Isolate each sign change by 85 certified bisections and use the resulting ball to enclose $t/\operatorname{Re}F$.

|t at zero of Q|Real part of F|Sign of Q′|Positive η for a cut zero|
|---:|---:|---:|---:|
|1.5102146442|2.30101145|−|.6563264355|
|13.6316570546|−3.18740371|+|none|
|30.0431000525|.82763690|−|36.2998555136|
|50.0807539715|−.35711011|+|none|
|73.1968822143|−.00470967|−|none|
|99.0311975344|−.06265486|+|none|

There are no additional zeros of Q up to 100. Above 100 the certificate excludes additional crossings of the **positive** real ray by $D_\eta$ without counting all zeros of Q. Away from boundary poles the signed spectral density per dimensionless t is
$$
-\frac{\operatorname{Im}G_\eta(-t+i0)}{\pi\ell^2}
=\frac{t^2 Q(t)}{|D_\eta(-t+i0)|^2}.
$$
Consequently its first negative band lies between rows one and two, with another between rows three and four and a third between rows five and six. The sign depends only on the underlying layers, even when the mass term changes. A positive pole or finite-dimensional positive part cannot fix these bands in an invariant scalar spectral representation of this very response.

## Winding and threshold cases

Use a positively oriented upper half-annulus, shrinking the small circle to zero and expanding the large one for fixed η. The positive axis contributes zero argument change and the large semicircle contributes π in the limit. The negative lip is traversed from large t down to zero. Track its argument using the branch $(0,2\pi)$, starting near π and ending near zero because $\operatorname{Im}D_\eta>0$ at small t. Its change is $-\pi$ plus $2\pi$ per upward crossing of the positive real ray, minus $2\pi$ per downward crossing. The small circle contributes zero in the limit since $D_\eta\to\eta$. The cut values give a legitimate contour limit by continuous extension on the upper lip whenever there is no boundary zero.

A positive-ray crossing requires $Q(t)=0$, $\operatorname{Re}F>0$, and $\eta>t/\operatorname{Re}F$. Both possible crossings are upward because Q′ is negative when t is traversed in decreasing order. This proves the table by the argument principle and conjugation. At equality the lip zero is simple because the derivative of its imaginary part along the lip is nonzero. In a local analytic continuation from above,
$$
\frac{dy}{d\eta}=-\frac{F}{1+\eta F'},\qquad
\operatorname{Im} F'=-\pi t Q'>0
$$
at that zero. Hence the zero moves into the open upper half-plane with increasing η. All other interior zeros retain their count by continuity on a contour avoiding that small disk. This justifies the marginal rows without counting a lip zero as exponential growth.

## General obstruction for a fixed list and an unbounded bath

Let a nonzero real finite list of layer scores have first nonzero entry $b_n$ at rank n, and retain the same positive prefactor j and ordinary mass feedback. Its mean profile begins as $f(u)=(b_n/n!)\alpha^n u^{4n}+O(u^{4n+4})$. Since $\mathcal D u^d=d(d+2)u^{d-2}$, all $(\mathcal D^r f)(0)$ for $r<2n$ vanish and
$$
c_n=8\pi j\,(\mathcal D^{2n}f)(0)=
8\pi j\frac{b_n\alpha^n}{n!}\,4^{2n}(2n)!(2n+1)!\ne0.
$$
Iterating the same Bessel identity $2n+2$ times and using the bound on K gives $F(y)=c_n y^{-2n-1}+o(|y|^{-2n-1})$ uniformly up to the cut. Rescale $y=\eta^{1/(2n+2)}z$. Dividing $D_\eta$ by this scale, the limit on compact disks off zero and the cut is $z+c_n/z^{2n+1}$. For positive $c_n$ the simple roots of $z^{2n+2}=-c_n$ all lie off the cut. For negative $c_n$ there is a simple positive real root, in particular for $n=0,b_0<0$. Rouché's theorem on a small circle about any such root supplies a growing pole for all sufficiently large η. In the positive-real-root case the unique nearby root stays real by conjugation.

Thus **no fixed nonzero finite list with this mass insertion can be stable for arbitrarily large masses**. For an internal mass-squared eigenvalue t in units $1/k^2$, the two-layer result requires $t<\eta_1(k/\ell)^2$ for strictly subthreshold propagation. The [previous oscillator bath](../LAW-0341/reciprocal.md) has unbounded continuous mass support. For any fixed nonzero $\ell/k$ it contains an unstable range of channels, even if the detector has extremely small weight there. The finite-rank coupling does not remove that essential spectrum, as seen by choosing normalized functions orthogonal to the coupled vector in successively smaller mass intervals. This excludes **uniform channelwise** stability. A particular integrated port requires its own transfer analysis. Truncating the mass spectrum, changing the insertion, using an unbounded number of layers or adding derivative terms changes the hypothesis.

Run `python -B range.py > range.log` with Python FLINT. All numerical enclosures concern the deterministic symbol. The winding, mean identity, large-argument and general obstruction arguments are analytical.
