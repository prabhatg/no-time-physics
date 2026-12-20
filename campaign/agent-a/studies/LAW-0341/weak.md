# A fixed-length consistency theorem for a smooth detector

[Protocol](plan.md) · [Unit gain](gain-plan.md) · [Exact polynomial and Arb checks](bound.py) · [Numbers](bound.log) · [Higher fluctuations](chaos.md)

Use units of L, $h=k/L\le1$, $R=1/h$, $n=(L/\ell)^4$, $\alpha=\pi/24$, $\beta=4/\sqrt6$, and let f,G be deterministic compact $C^4$ profiles, $g=L^{-4}G$. Bound their absolute values by one and Euclidean multilinear derivative norms by $100^j$ through j=4. Assume the combined support has diameter at most one for $|t|+|\mathbf x|$. A gain C multiplying G also multiplies the noise bounds. All sums use a **single** Poisson process. Units, sampling law, frame and apparatus are prescribed. Write
$$
S=L^2\rho^{-1}\sum_x g(x) B f(x),\quad
S_0=\int G\Box f,\quad \Box=-\partial_t^2+\nabla^2
$$
with derivatives in box units and B the minimal [previous operator](../LAW-0340/four.md). The result is
$$
\begin{split}
|\mathbb E S-S_0| &\le \|G\|_1\,\frac{\beta\pi\,10^8 h^2}{2\alpha^2}
 \left[\frac1{144}+\frac5{12}(1+\log R)\right],\\
\operatorname{SD}S&\le10^9(\ell/k)^2+
200000(\ell/k)^4 R\sqrt{1+\log R}.
\end{split}
$$
For a positive unit integral detector the first bound is unchanged by its peak height. In the SD bound use C for the entire right side if the unit integral requires amplification. This is an absolute error in the stated units. It controls a weak equation, before inversion. [One projection](bridge.md) and [actual propagators](fields.md) are separate.

## Mean including its finite bias

In polar null coordinates $0\le u\le v$ of the past displacement d, write $s=\alpha(uv)^2/h^4$, $W=e^{-s}(1-9s+8s^2-4s^3/3)$. Let F be the angular average of $f(x-d)$. The mean local output is
$$
-\beta h^{-2} f(x)+\beta(\pi/2)h^{-6}\int_0^\infty dv\int_0^v du\,(v-u)^2 W(s) F(u,v).
$$
The identity $6W=\partial_u^3(u^3e^{-s})$ allows integration by parts three times in u. The inner integral becomes
$$
v^3e^{-\alpha v^4/h^4} F(v,v)/3
-\tfrac16\int_0^v u^3 e^{-s}\partial_u^3[(v-u)^2 F]du .
$$
No surface term at the receiver has been discarded.

Apply this expression to the Taylor polynomial through cubic order at the receiver. Each degree j gives a symmetric homogeneous polynomial in u,v after angular averaging. On a monomial pair $(u^i v^{j-i}+u^{j-i}v^i)/2$ the integrated value is a coefficient times $\int_0^\infty v^{j+3}e^{-\alpha v^4/h^4}dv$. For each term $c_{pq}u^pv^q$ after multiplication by $(v-u)^2$, subtract $c_{pq}p(p-1)(p-2)/(3(p-q))$ for $p\ge3$ from the boundary coefficient 1/3. This follows by substituting $y=uv$ and integrating over $v\ge\sqrt y$ with $p>q$. In order $(j,i)=(0,0),(1,0),(2,0),(2,1),(3,0),(3,1)$ the coefficients are
$$
1/3,\quad 0,\quad 1/3,\quad -2/3,\quad 0,\quad 0 .
$$
The initial scratch expectations for the two quadratic coefficients used the wrong common factor. Direct monomial integration above and the [exact polynomial check](bound.log) give the displayed values. The quadratic Taylor terms are $(u+v)^2 f_{tt}/8+(v-u)^2\nabla^2 f/24$. Thus the constant cancels the diagonal and the quadratic gives exactly $\Box f$. The integrations on polynomials concern the expression **after** integration by parts, where all the resulting integrals converge.

Write D=$10^8$. For $v\le1$ the Taylor remainder and its first three u derivatives are bounded by $D v^{4-j}/(4-j)!$, since $|d|\le v$ and $|\partial_u d|\le1$ in Euclidean norm. The absolute third derivative of the product with $(v-u)^2$ is at most $5D v^3$. For $v>1$ the source vanishes for receivers in the detector support. Only the negative Taylor polynomial remains. The corresponding derivative is at most $5D v^2$ by summing its degrees 1 to 3 with the stated bounds. At the boundary the global fourth-order estimate still applies. The boundary error before the prefactor is bounded by $D h^8/(288\alpha^2)$. For the inner integral on $v\le h$ use $\int_0^v u^3du=v^4/4$, costing at most $5Dh^8/192$. For $v\ge h$ extend u to infinity and use $h^8/(2\alpha^2v^4)$. Integration from h to one and one to infinity gives $5Dh^8(\log R+1)/(12\alpha^2)$. Combining gives the first displayed bound.

## Linear Poisson fluctuation including changes to every rank

Let $F_z=n\,\mathbb E[D_z S]$, with $D_z$ the change on inserting a point z. The one-point insertion identity applied to both ends and the intervening counts gives
$$
F_z/\beta=-h^{-2}G(z)f(z)+h^{-6}\int_{d\succ0}\!\!d^4d
\left\{ W(s)[G(z) f(z-d)+G(z+d)f(z)]+sW'(s) A_z(d)\right\},
$$
where $A_z(d)$ averages $G(z+d-w) f(z-w)$ over uniform w in the interval from 0 to d. In fact the additional interior site changes the mean binomial coefficient by $\epsilon W'(s)$. Changing variables from the two endpoints to d and w gives the factor s exactly. Omitting the last term corresponds to different physics.

At fixed v and direction both endpoint products have u derivative bounded by 200. For $A_z$ place w at a uniform point of the rest-frame unit diamond and boost and dilate it. Its two longitudinal null coordinates are u and v times fixed fractions in [0,1]. Its transverse displacement is $\sqrt{uv}$ times a vector of norm at most 1/2. The longitudinal derivative of the product is bounded by 200. For the transverse part average opposite transverse displacements. The derivative in their common signed amplitude vanishes at zero after pairing. The second derivative in the amplitude $\sqrt{uv}$ has size at most $4\cdot10^4$ by the product rule (even bounding the transverse vector by one). Hence the u derivative is bounded by $200+2\cdot10^4v$. This argument remains bounded at the cone.

Both radial factors W and $sW'$ integrate to zero in u on the positive half-line at fixed v, by the identity for W and one integration by parts for $sW'$. Extend each product with $(v-u)^2$ by zero past $u=v$, then subtract its value at u=0 inside the integral. For $v\le1$ each resulting difference has magnitude at most $21000vu$. Larger v cannot contribute. The sum of the three radial absolute moments in u with weight u is at most
$$
\frac{h^4}{2\alpha v^2}(2\cdot34+164)<1000h^4/v^2 .
$$
Using only this estimate would leave a divergent logarithm at the origin. **Retain the derivative of the radial area factor separately.** On $v\ge h$ the integral bound just obtained gives $21000\cdot1000 h^4 \log R$. On $v<h$ use the direct volume bound with $\sup(2|W|+|sW'|)\le232$, giving at most $232h^4/12$ before angular factors. A sharper estimate avoids the logarithm altogether as follows.

For a constant-in-u mark integrate $(v-u)^2W$ directly by the three integrations by parts. For $sW'$ differentiate that identity in $\alpha$ and multiply by $\alpha$. Results are $v^3e^{-\alpha v^4/h^4}/3$ and $-(\alpha v^4/h^4)v^3e^{-\alpha v^4/h^4}/3$. Their combined absolute integral is at most $3h^4/(12\alpha)$. For the difference in the **mark alone** use $20200u$ with $(v-u)^2\le v^2$. The preceding moment bound then costs at most $20200\cdot1000h^4$ over v. Thus $|F_z|<10^8/h^2$. Its support lies in the original coordinate bounding box expanded by 1/2 spatially on either side, since an interior point lies within half the time span of at least one end. Volume is at most 8. The SD of the linear statistic is $\|F_z\|_2/\sqrt n\le10^9(\ell/k)^2$. The [independent sharp asymptotic](conformal.md) is smaller still for fixed smooth profiles. Adding the [second-difference bound](chaos.md) proves the joint statement without statistical independence of any of the intervals.

## A practical distinction between two instruments

Use the [two unit-gain tests](gain-plan.md). For radius b in [.12,.34] the radial bump $(1-|x|^2/b^2)_+^5$ has derivative bounds $10/b,90/b^2,720/b^3,5040/b^4$ by the chain rule. All meet the assumptions before normalizing. The absolute detector gains are 8405.91 and 20522.23. The overlapping signal is −128.639415 from radial integration. The remote signal is zero by disjoint supports. These are controlled profiles, not material detectors.

At $k=10^{-25}$ m the bounds at nominal spacing for the larger gain give

|L in m|Bias upper|SD upper|Point SD lower on the prior shell|
|---:|---:|---:|---:|
|1e−18|1.069e−3|5.957e−8|.203|
|1e−15|1.500e−9|5.957e−8|2.03e8|
|1e−12|1.931e−15|5.957e−8|2.03e17|
|1e−6|2.793e−27|5.957e−8|2.03e35|
|1|3.655e−39|2.706e−6|2.03e53|

The prior point column uses a different source and point output. Its failure remains. At this fixed k, the combined absolute RMS bound also stays below .05 for all species cases tested (largest bound .02311). The stronger $10^{-12}$ SD target is unresolved. For the two larger k the conservative mean bound cannot certify the full range. This rules out extrapolating a shell-independence estimate to smooth four-dimensional apertures, without selecting a preferred physical k. The large aperture in this comparison scales with the test source. A fixed tiny receiver looking at a distant source requires separate analysis.
