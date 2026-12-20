# A mass line from four interval counts

[Design](sharp-plan.md) · [Interval solve](sharp.py) · [Log](sharp.log) · [Growth](growth.md)

**Conditional construction.** Given any desired dimensionless physical squared mass $0<t\le10^{-8}$, there is a real, normalized, four-layer retarded mean with a positive pole at $y=-t$, a nonnegative continuous spectral part through timelike squared mass .01 and no other pole on the physical sheet. This uses the mass as input twice, in the hopping weights and in the mass insertion. It fails the global positive-state test.

## Two entire functions

Use $s=q^2+|\mathbf p|^2$ in Laplace variables, $y=\ell^2s$, $j=1/(2\pi\sqrt6)$ and $\alpha=\pi/24$. For a Poisson order the mean mark at volume V is $\exp(-V/\ell^4)\sum b_r (V/\ell^4)^r/r!$. Write $P(x)=\sum b_r(x)_r/r!$ with rising factorials. Its value at one half is the cone normalization. In [the radial integral](range.md), multiplying by $(\alpha u^4)^r/r!$ replaces each Mellin gamma factor by $\Gamma(x)(x)_r/r!$. A log of the radius differentiates this product, giving the extra derivative term below. By the [integrated Bessel expansion](../LAW-0341/mass.md), with $x=1+n/2$ and $\psi$ the digamma function,
$$
w_n=\frac{\pi\Gamma(x)}{2\alpha^x4^n n!(n+1)!},\qquad
a_n=\frac{\psi(x)-\log\alpha}{4}-\log2-\frac{\psi(n+1)+\psi(n+2)}2,
$$
$$
Q(y)=\sum_{n\ge0} w_n P(x)y^n,\quad
A(y)=j\sum_{n\ge0}w_n [a_nP(x)+P'(x)/4]y^n,\quad
F(y)=s\bar G_0(s)=1+y[A(y)+(j/2)Q(y)\log y].
$$
Use the principal log. Consecutive open intervals are disjoint, so [Poisson factorization](orders.md) gives $\bar G_m/\ell^2=F/D$ for $D=y+\eta F$, $\eta=m_{\rm bare}^2\ell^2$. This is a property of this specific chain expansion.

## Interpolation on the cut

Solve the **linear** constraints $P(1/2)=1$, $P(2)=-1$, $Q(-t)=Q'(-t)=0$. The first fixes normalization. The second sets a negative low-energy curvature scale. The last two suppress absorption without a sign change there. At zero the last two become $P(1)=P(3/2)=0$. The unique limiting weights T are $(5,-25,36,-16)$ and $P'(1)=-1/3$. Hence $A(0)\to-j$ and $Q''(0)\to-3/\pi$.

Arb solves one interval linear system for the whole closed t interval, including zero. All four weights are within .00053 of T. On $|y|\le.01$ the absolute-coefficient tests give $|A|,|A'|,|Q''|<1$, and on its real diameter $Q''<0$. For clarity about error control, $w_{n+1}/w_n\le\sqrt x/[4\sqrt\alpha(n+1)(n+2)]$ by Cauchy–Schwarz. For $n\ge120$ and $|y|\le50$, the omitted terms for each basis column or assembled series, including derivatives through two, are bounded by $w_n50^n(n+4)^8$. Indeed each rising product and its first x derivative are bounded by $(n+4)^3$, $|a_n|<n+4$ by the digamma recurrence, the sum of absolute weights is below 100 and the extra n powers are at most two. The successive bound ratio is below 1/2. Twice the first gives less than $8.46\,10^{-116}$. Coefficients are enclosed first, before using their size in the assembled series.

Now set $\eta=t/F(-t)=t-jt^2+O(t^3)$, positive and below $2\,10^{-8}$. In the slit disk factor
$$
D=(y+t)\left[1+\eta\left(\frac{yA(y)+tA(-t)}{y+t}
+\frac j2 y(y+t)\log y\frac{Q(y)}{(y+t)^2}\right)\right].
$$
The first divided difference is at most 1.01 in modulus by the segment bound. The last quotient is bounded by 1/2. Since $|y\log y|\le .01(|\log .01|+\pi)$, the whole inner parenthesis is below 2. This avoids differentiating the log at zero. Outside this disk the [radial estimate](../LAW-0341/mass.md) gives $|F|\le100(1+3|y|^{1/4})$. Each layer has absolute radial mass $(1/2)_r/r!\le1$ before weighting, and the extra half-power moment is bounded by $[(r+1/2)/\alpha]^{1/8}<1.52$ relative to it. Thus $|\eta F|<|y|$ throughout the exterior, including both banks of the cut.

Both local continuations at the line have the same real simple pole with residue
$$
Z=\frac{F(-t)}{1+\eta[A(-t)-tA'(-t)]}=1+2jt+O(t^2).
$$
On the upper bank $y=-u+i0$ the continuous density is
$$
-\mathrm{Im}(F/D)/\pi=-ju^2Q(-u)/(2|D|^2).
$$
At t take its removable limit $-jt^2Q''(-t)/(4D'(-t)^2)$ in addition to the delta of weight Z. Concavity gives the desired low-band sign. **The same certified box has $Q(-8)>0$ and $Q(-10)>0$**. These are explicit negative spectral weights. More generally any bounded finite list gives $F/y=O(y^{-2})$ along the positive axis by scaling the Bessel integral, excluding a nonzero positive Stieltjes measure for this diagonal response. A hard momentum cut would change the response and requires its own causality proof.

## What is paid

A frozen list cannot supply sharp lines for a continuous mass family. Real poles at positive timelike u require $Q(-u)=0$. Accumulation at finite u would force the entire Q to vanish and hence the polynomial P to vanish at infinitely many arguments, contradicting normalization. With the tuned coefficients held fixed a ±1% shift of target **squared** mass gives negative Q on both sides, so neither neighboring target is a real pole for any real positive insertion. At $10^{-8}$ the values are about $-4.77\,10^{-21}$. For a relative bare detuning of fixed small nonzero fraction, the leading continued width in units of bare mass is $(3j/8)\eta(\eta-t)^2$ from the quadratic zero, using $u=\eta+O(\eta^2)$. At exact tuning use the factorization above.

For a prescribed finite positive internal matrix L with spectrum in the band in discreteness units, form $b_r(L)$ and $\eta(L)$ by spectral calculus. Use these same functions on every event and restrict parallel transports to intertwiners of L. This is a single matrix prescription, covariant under changes of frame, conditional on the spectrum. The flat free result holds in each channel. It selects neither L nor its multiplicities, and does not cover the unbounded bath. In the zero-mass limit it uses T, whose individual-order fluctuations are especially large in the [coarse trials](orders.md). The improved shell bound and this coarse failure concern different probes.
