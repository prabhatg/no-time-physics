# Independent audit of the mean kernel and its light-cone layer

[Protocol](audit-plan.md) · [Exact coefficients and interval evaluator](audit.py) · [Full enclosures](audit.log). Run `python -B audit.py > audit.log`. The common input is the [frozen law](plan.md). This evaluator uses causal power series independently of numerical integration over spectral mass. The estimates after the scored results are exploratory analytical extensions.

## Direct real-space certificate

Put $M=m^2$, $A=uv$ for nonnegative null separations, $x=rA$ and $a=r/(r+M)$. Use the Poisson process with the endpoints inserted. On a chain the open link intervals have disjoint interiors and no other chain site lies in them. Their counts are therefore independent after conditioning on the chain by Poisson insertion. Averaging a single link and dividing by b gives

$$
a^2 h(x),\qquad h(x)=2e^{-x}(1-2x+x^2/2)
=\sum_{n\ge0}h_n x^n/(n!)^2,\qquad h_n=(-1)^n(n+2)! .
$$

Each further convolution in the scaled null variables contributes a factor a, since the intensity, coordinate scaling and link normalization give $\rho b a^2/r=a$. In these variables the causal convolution of basis elements indexed by j,k has index $j+k+1$, by two beta integrals. Thus the mean normalized off-diagonal response is

$$
K_{r,M}(A)=a^2\sum_{n\ge0}u_n x^n/(n!)^2,
\qquad u_n=h_n+a\sum_{j=0}^{n-1} h_j u_{n-1-j}.
$$

This is an entire expansion in x. Indeed $|u_n|\le 2^n(n+2)!$ by induction. For $n\ge1$ the factorial product ratio $(j+2)!(n+1-j)!/(n+2)!$ is largest at the ends and at most $2/(n+2)$. The inductive bound divided by $2^n(n+2)!$ is then at most $2^{-n}+2(1-2^{-n})/(n+2)\le1$. The same proof bounds absolute expansion of the chain sum. The Poisson chain expectation can also be interchanged directly on a finite rectangle since the link weights are bounded and k internal ordered sites contribute an integration factor $A^k/(k!)^2$.

For $a=p/q$, form $H(t)=\sum h_n q^n t^n$ **formally**. The coefficients of $H/(1-ptH)$ are $q^n u_n$. All 1700 retained integers are computed exactly by FLINT before evaluating at 1024 bits with Arb. This formal series with factorial coefficients is never numerically evaluated as a convergent ordinary generating function. The discarded tail in the physical kernel is bounded by

$$
\frac{(2x)^N(N+1)(N+2)}{N!}
\left(1-\frac{2x(N+3)}{(N+1)^2}\right)^{-1},\qquad N=1700,\quad 0\le x\le256.
$$

All output intervals meet the absolute radius gate. A first development check for the A=0 identity incorrectly required one rounded interval to contain an independently rounded interval. The replay checks overlap and uses the exact constant coefficient $2a^2$.

|r|Massless at A=1|Unit mass at A=1|Unit mass error vs $J_0(2)$|
|---:|---:|---:|---:|
|4|1.04309076|.06512838|−.15876240|
|16|1.00678780|.13670245|−.08718833|
|64|1.00061399|.19143866|−.03245212|
|256|1.00003608|.21455038|−.00934040|

Near zero, the exact approach from the comparable side is $2a^2$, and this tends to 2 while the Bessel target tends to 1. Even strictly inside the light cone at $A=1/(4r)$ the gaps at r=256 are .60776250 and .59281967 for M=0 and 1. Holding x fixed as r increases, the absolute coefficient bound permits termwise passage to $a=1$. Both masses approach the same nontrivial profile $1+D(x)=K_{1,0}(x)$. At x=1/4 that profile lies within 1e−15 of 1.607762503873719. This obstructs uniform convergence on the open timelike square as well as on its closure. A strictly incomparable pair has zero response.

## Spectral objections

Write s for the product of the two Laplace arguments and $z=s/r$. The **full** transform, including its contact, is

$$
T_{r,M}(s)=\frac{1}{M+s[1-z e^z E_1(z)]}
=\frac1{r+M}+\mathcal L K_{r,M}.
$$

At M=0 the massless atom has residue 1, but $T_{r,0}(s)-1/s\sim\log(r/s)/r$ as s decreases to zero at fixed r. Thus even the absolute Laplace error is unbounded there. At M>0 the zero residue vanishes. Taking M down to zero and s down to zero in $sT$ gives opposite orders of limits. On the cut $z=-y+i0$, y positive, the imaginary part of the denominator is $r\pi y^2e^{-y}$, strictly positive. There is **no isolated positive-mass pole** at finite r. A narrow continuous peak may converge to an atom in the limit. The total mass $2a^2$ tends to two. The local limit has mass one. Any weak-convergence assertion must accommodate the other unit at infinity, for example by testing compactly supported functions. These statements concern the mean causal response and do not identify physical particles.

## Exploratory sharp rates

The following consequences use the positive Stieltjes representation, independently of any numerical inversion. At M=0 and r=1, the transform's cut gives

$$
D(x)=\int_0^\infty \phi(y) J_0(2\sqrt{xy})\,dy,\qquad
\phi(y)=\frac{e^{-y}}{(1-ye^{-y}\mathrm{Ei}(y))^2+\pi^2 y^2 e^{-2y}} .
$$

This is the continuum part after separating the unit massless pole and the contact. Let $L f=(yf')'$. The Bessel factor J satisfies $LJ=-xJ$. Near zero $\phi=1+2y\log y+(2\gamma-1)y+O(y^2\log^2 y)$ from the convergent logarithmic expansion of Ei. Consequently $y\phi'\to0$, $y(L\phi)'\to2$ and $L^2\phi=O(1+\log^2 y)$ there. At infinity the reciprocal-power expansion of $ye^{-y}\mathrm{Ei}(y)$ starts with $1+1/y$ and the exponential numerator ensures integrability of these derivatives. Integrating twice by parts gives

$$
x^2D(x)=2+\int_0^\infty L^2\phi(y)J_0(2\sqrt{xy})\,dy\longrightarrow 2.
$$

The 2 is the second boundary flux at zero. The integral vanishes by dominated convergence since J is bounded by one and decays at every positive y. Thus $|D(x)|\le C/(1+x^2)$. In particular the bulk massless correction falls as $2/(rA)^2$ at fixed positive A. The observed scaled errors at A=1 are .68945, 1.73768, 2.51489 and 2.36452, illustrating a slow approach.

### One common integrated scale for both masses

Use causal convolutions on the unit square and write δ for the identity. Set $E=\delta/r+d_r$ with $d_r(u,v)=D(ruv)$, $J_M(A)=J_0(2\sqrt{MA})$, and $S=\delta-MJ_M$. The full massive resolvent difference from the continuum is

$$
T_{r,M}-T_{\infty,M}=S^{*2}*E*(\delta+M S*E)^{*-1}
$$

in position space, by the scalar resolvent identity. The norm of E as a finite measure is $O(\log r/r)$ by the bound on D. Hence the last inverse has a convergent Neumann expansion for large r and fixed M. Off the contact the difference equals $d_r+O(\log r/r)$ uniformly. To see this, the bounded regular part of $S^{*2}$ convoluted with E satisfies this bound. In each term with at least two copies of E one can bound one regular factor in supremum norm and every remaining E by its measure norm. Terms using only contacts from E have an even smaller regular part. The regular factors in each power of S are bounded by an exponential in the power, absorbed by the small Neumann ratio.

Changing variables gives the sharper common leading law

$$
\int_0^1\!\int_0^1 |K_{r,M}(uv)-J_M(uv)|^2\,du\,dv
\sim \frac{\log r}{r}\int_0^\infty D(x)^2\,dx .
$$

Indeed the integral for $d_r^2$ equals $r^{-1}\int_0^r D(x)^2\log(r/x)\,dx$ and the uniform remainder is smaller in root mean square. The constant is positive. The series majorant beyond degree zero is below .400 for $x\le1/32$, as checked in the log. These are rates for the **mean** kernel. They do not bound the fluctuations about that mean on a single order.

### A massive sign reversal far beyond the scored sizes

Two moments of D follow by transforming it at r=1. Its double Laplace transform is $-\log s-\gamma-1+o(1)$ at zero. Integrating first along fixed uv expresses it as $\int D(x)\,2K_0(2\sqrt{sx})\,dx$ with the modified Bessel function. The small-argument expansion of the factor is $-\log(sx)-2\gamma+o(1)$. Subtracting the displayed terms gives a remainder bounded by $C(1+|\log x|)$ for $0<s\le1$, integrable against $|D|$. Hence $\int D=1$ and $\int D\log x=1-\gamma$.

At fixed positive u,v, all terms with at least two E factors in the resolvent are $o(1/r)$. For the term $d_r*d_r$, split the integration at u/2 and v/2. On same-end rectangles one factor is $O(r^{-2})$. On opposite rectangles the two decays are bounded by separate one-dimensional functions of complementary distances, each with integral $O(1/r)$. Higher terms and convolutions with bounded functions follow by the measure bounds.

Put $f=S^{*2}-\delta=-2M J_M+M^2 J_M*J_M=\sum c_n A^n$ with $c_n=-M(n+2)(-M)^n/(n!)^2$. For smooth f change variables in $d_r*f$ to $x=rab$ over the integration point (a,b). The inner integral is

$$
\int_{x/(rv)}^u f((u-a)(v-x/(ra)))\,da/a.
$$

Its constant part is $f(A)\log(rA/x)$. Subtract f(A) on each edge and use the bounded mixed derivative to bound the remaining integrand by $O(x/r)$. Each of the two edge integrals tends to $\int_0^1[f(A(1-t))-f(A)]dt/t=-\sum H_n c_n A^n$, where $H_n$ are harmonic numbers. The integrated edge errors vanish by domination using $|D|$ and the mixed term vanishes by the decay bound. Adding $f(A)/r$ from the contact in E gives

$$
K_{r,M}(A)-J_M(A)=
\frac{f(A)(\log(rA)+\gamma)-2\sum H_n c_n A^n}{r}+o(1/r).
$$

For M=A=1 the coefficients of $\log r$ and the constant in the numerator are **+.128943249474402** and **−3.393574512498334**. The [script](audit.py) bounds the convergent coefficient series using 50 terms with geometric tail. The exact errors at all four scored sizes are negative, yet the asymptotic sign must become positive. No crossover density is certified by the expansion. The massless case has zero first-order coefficient and requires the separate boundary-flux result above.
