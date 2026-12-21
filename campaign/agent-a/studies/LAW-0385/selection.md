# Six layers suffice for stability. None of the six-layer survivors has a positive particle spectrum

**Scope.** Flat 3+1 dimensional Poisson **mean** equation, unit diagonal, real fixed layer list, positive infrared slope, retarded principal branch. Growth means an off-cut zero, including on the positive real axis. A neutral zero on the cut may still be resonant. This criterion says nothing about stability of each random realization. The [forecast](protocol.md) of an empty class was wrong.

## 1. Exact reduction

At density s let $x=sV$, $f=e^{-x}\sum_{j=0}^d w_j x^j/j!$. Write $c=\pi/24$, $D=z\partial_z$ and
$$H_f(z)=4\pi z^{-1/2}\int_0^\infty \tau^2 f(c\tau^4) K_1(\tau\sqrt z)\,d\tau.$$
The diagonal-minus-integral symbol is $1-H_f$. See the [general framework](https://arxiv.org/abs/1403.1622) and [previous reduction](../LAW-0384/selection.md). With $P(q)=\sum w_j(q)_j/j!$ the three cancellations $P(1/2)=P(1)=P(3/2)=0$ eliminate the inverse power and two logs in the infrared. Matching $P'(1)$ to the minimal list fixes the constant term. The first four columns have determinant $-1/192$. Define
$$v=(1,-9,16,-8,0,0),\quad (Tw)_j=-2(j+1)w_j+2jw_{j-1},\quad w_{-1}=0.$$
The dilation $\lambda^{-2}f(x/\lambda^2)$ transforms to $H_f(\lambda z)$ by substitution. At the infinitesimal level this gives T and D. Thus all admissible lists up to degree five are uniquely
$$w=v+aTv+bT^2v,\qquad F=d+aDd+bD^2d,\quad d=1-H_v.$$
Slope $\ell=\sqrt6(1+a+b)/4>0$. [Z3 and exact algebra](gates.log) verify span and converse. Below degree three the moment conditions are impossible. For $b=0$ the [260 previous disks](degree.py) are regenerated to cover the entire line $a>-1$ after setting $t=a/(2+a)$. The minimum here counts highest allowed interval cardinality. Degree five uses six layers j=0 to 5 plus the diagonal. This does not optimize the number of nonzero weights over arbitrary higher degrees.

## 2. Evaluation and bounds

Use the [derived series and rotated integral](../LAW-0362/asym.md). Put $u=z/(4\sqrt c)$. On the slit plane
$$d(z)=\sqrt\pi u/2+\sum_{n\ge0} C_n u^{n+2}(\log u-B_n).$$
$C_0=1/2,C_1=\sqrt\pi/8,\ C_{n+2}/C_n=1/[2(n+1)(n+2)(n+3)]$. The digamma combination $B_n=\psi(n+1)+\psi(n+3)-\psi(2+n/2)/2$ grows by $\sum_{j=1}^3 1/(n+j)$ at each two-step increment. Hence $0<B_n\le n+1$. Both banks have separate analytic continuations locally. For $.001\le |z|\le512$ use $|u|\le356$, $|\log u|<14$. The omitted terms of any $D^j d,\ 0\le j\le3$ are bounded by the sum from n=260 of
$$C_n 356^{n+2}(n+2)^3(n+18).$$
This follows by differentiating the single logarithm. Sum each parity geometrically with the first ratio bounded as in [locus385.py](locus385.py). Error below $10^{-125}$. Shift polynomials to a nearby real center before interval evaluation. The [exterior parameter check](outer385.py) needs only radius 240, bound 168, n=160 and error below $10^{-80}$.

In the box $|a|\le.8,|b|\le.15$, the following two estimates hold uniformly.

* Near zero $|F-\ell z|/|z|\le.011859<.0306186\le\ell$ on $0<|z|\le.001$. Use $n+2\le2\cdot 2^n$, $n+15\le15\cdot2^n$, $C_n\le1/2$ and maximize the radial power times the absolute-log bound at the outer endpoint. The resulting geometric sum has ratio $8(.001)/(4\sqrt c)$.
* Write $1-d=2c\int y e^{-cy^2} k(zy)\,dy$ with $k(w)=w K_2(\sqrt w)/2$. In the upper half-plane rotate y to angle $-\pi/4$. In the [Bessel integral](https://dlmf.nist.gov/10.32#E9) put $t=\sqrt{zy}\cosh v$. Then $\Re t\ge m|t|$ with $m=\sin(\pi/8)$. D and its square multiply the term proportional to $z\exp(-t)$ by $1-t/2$ and $1-5t/4+t^2/4$. The rotation and differentiation follow by exponential domination on the interior, then take the bank limit. The radial gamma integrals for extra powers of $|t|$ multiply the original bound by $6/m$ and $42/m^2$. Consequently for $|z|\ge512$,
$$ |1-F|\le \frac{8\pi}{m^6|z|^2}
 \left(1+.8+.15+\frac6m(.8/2+5\cdot.15/4)+\frac{42\cdot.15}{4m^2}\right)<.669.$$
Conjugation covers the other half-plane. [Numerical inequalities](anchor.log) use Arb.

## 3. An interior point and all nonnegative masses

At $p=(1/50,3/100)$ the list is $(1.08,-12.92,41.68,-66.96,56.32,-19.2)$. On the upper lip of the cut $z=-x+i0$, [525 closed intervals](anchor.py) certify either positive real part or a strict sign of the imaginary part. For $0<x\le.001$ the imaginary part in units $\pi |u|^2$ has first term $(1+2a+4b)/2$. The rest relative to this term is bounded by $4|u|/(1-4|u|)<1$. The lower lip is conjugate. Thus neither lip touches the closed negative real ray.

For each fixed $\mu>0$, the image of a sufficiently small inner circle under $F_p+\mu$ is in the right half-plane, as is the outer circle. Both lips avoid the negative ray even after this shift. The contour image admits a single-valued principal log, so the argument principle gives zero roots. Contours just inside the lips have the same winding by compactness and strict separation. This works at arbitrarily large outer and arbitrarily small inner radii. Hurwitz's theorem or persistence on a small disk about any putative zero gives the result also at $\mu=0$. The intended shift is $\mu=\ell m_{\rm phys}^2/\sqrt s$. This supplies a massive stability test at p only.

## 4. Count the whole region

First exclude the unbounded exterior of the box. Divide $(1,a,b)$ by $\max(|a|/.8,|b|/.15)$ there. Its representatives lie in the four closed rectangles
$$(t,\pm.8,.15s'),\qquad(t,.8s',\pm.15),\qquad 0\le t\le1,\ -1\le s'\le1.$$
[Certificates](certificates.tsv) give face, t, s', widths, real and imaginary center, radius and rounded diagnostic ratio. [Checker](check.py) sums signed corner differences as exact dyadic fractions. Taking cumulative sums in both coordinates proves multiplicity one on each half-open face. Closures cover the edges. It then evaluates **all 1,416 disks** (344, 196, 391, 485) in complex balls. In $z=z_c+r\delta$ expand the logarithm through 100, bounding its tail by $(r/|z_c|)^{101}/(1-r/|z_c|)$ times the absolute coefficient sum of its multiplier. Together with the series error the combined pad is $10^{-26}$. Each disk is wholly above the cut. For each vertex polynomial P, project its linear coefficient onto the common direction of the sum of the four linear coefficients. The projected size exceeds the absolute coefficient sum of all remaining terms plus the pad. This extends by convexity across the rectangle. Rouché gives a growing zero everywhere on that face. Largest ratio below .999778. Rounded ratios are never the certificate. [Search](outer385.py) uses floating seeds only to propose disks.

Within the box let $e=Dd, f_2=D^2d, g=D^3d$ on the upper lip and $[v,w]=\Im(\bar v w)$. The only possible boundary of the stable class is where F vanishes on the lip. The two scale bounds exclude escape through zero or infinity. The small and large z estimates alone do not exclude roots in the intervening annulus. At every possible lip zero the [518-cell check](locus385.log) ensures $[e,f_2]<0$. The cut locus is therefore
$$c(x)=([f_2,d],[d,e])/[e,f_2],\qquad
c'(x)=([f_2,h],[h,e])/(x[e,f_2]),\quad h=e+a f_2+b g.$$
Here h uses the coefficients at c. On any ray $p+tv$ at such a crossing, $[F_p,h]>0$ by the same enclosure. Differentiating a simple root gives
$$\frac{dz}{dt}=\frac{z F_p}{t h},\qquad
\Im\frac{dz}{dt}=\frac{x[F_p,h]}{t|h|^2}>0.$$
Each encounter adds a conjugate pair as t increases. Tangencies are excluded and simultaneous encounters add both pairs. Also $\det(c-p,c')=[F_p,h]/(x[e,f_2])<0$. The locus turns strictly clockwise.

The first crossing in every direction is the following **one loop**. The function close in [locus385.py](locus385.py) encloses a pair $l,r$ solving $c(l)=c(r)$ within $10^{-12}$ of 18.57755259159419 and 40.97757472984827. The Newton map with fixed center inverse maps the product box strictly inside itself (center correction below one quarter-width, derivative infinity norm below 1/2). The common point is approximately $(.13604719005,.04940367192)$. Over consecutive intervals with ends $l,20,23,28,34,39,r$ the vector from p stays respectively in the northeast quadrant, right, lower, left, upper half-planes and northeast quadrant. With strict rotation this gives exactly one turn. The loop lies in $(-.05,.14)\times(.02,.05)$. The a coordinate decreases on [18,20], increases on [39,42] and stays below .136 on [20,39]. Thus both short exterior continuations exceed the loop's maximum a. The remaining possible loci lie outside the enclosing rectangle. Intervals discarded early satisfy $|d|>.8|e|+.15|f_2|$ or the unique locus is outside the coefficient box. This proves the first-crossing assertion. Persistence of off-cut roots includes the boundary itself in the no-growth class. Exclude that boundary if strictly nonsingular banks are required.

**Answer.** The exact set is $p+t(c(x)-p)$ for $l\le x\le r,\ 0\le t\le1$. It contains continuum many points. One connected component, no isolated islands. [8192 enclosed arcs](measure.py) give area $0.0030734\pm0.00000009$. For clockwise orientation integrate $b\,da$. On each arc replace the coordinates by their endpoint chord. Coordinate error is bounded by half the derivative range times interval length by integrating forward and backward. Integrate the second error term by parts. This gives the pad used in code. Applying the same calculation in $(\Phi(a),\Phi(b))$ and dividing by $\Phi(1/\sqrt2)$ gives conditional prior probability $0.0006417\pm0.00000004$. These are enclosure radii.

## 5. Why the stable answer still fails a quantum test

At both x=1 and x=15 evaluate the four corners of the loop's enclosing rectangle. Affinity gives $\Im F(-1+i0)>.52$ and $\Im F(-15+i0)<-1.20$ **throughout**. The inverse has opposite imaginary signs there, even with a real constant mass shift. A positive Källén–Lehmann measure has one discontinuity sign and a real contact polynomial cannot repair it. Thus the stable and particle-positive intersection is empty. An independent general check from [0383](../LAW-0383/experiment.md) is that after removing the contact, a regular finite-list inverse decays as $O(z^{-2})$ on the positive axis. A positive measure containing a unit massless pole cannot decay faster than $1/z$ in an unsubtracted Stieltjes representation.

Finite positive states remain possible by taking the positive part of $i(G-G^\dagger)$ with specified volume weights. This does not repair a sign-changing invariant spectrum. Sharp weights at r=s extend to r≥s by $\mathbb E w_{\mathrm{Bin}(n,s/r)}$ on an interval with n interior records and by the retained vertex factor s/r in the integral. Independent thinnings compose. On one chain the disjoint intervals make the mean product exact, including the resolvent on bounded patches. This statement concerns means. It does not commute a nonlinear state prescription with deletion. [Numerical controls](statistics.log) check composition through n=39, a finite positive state and gauge conjugation. [Curved inverse tests and scoring](transfer.md).
