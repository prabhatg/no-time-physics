# Could an entirely different distance save this idea?

**After the freeze.** This extension uses only six charged inputs and the same matching convention. It adds no likelihood or parsimony credit. The question arose after seeing the charged failure. It can be checked independently of the count experiment.

Allow *any* metric on three co-located families, including arbitrary fitted positions, and a different positive width per sector. Any three points embed as a Euclidean triangle, possibly collinear. Assume canonical fields and singular values proportional to those of a single matrix $K_{ij}=\exp(-t d_{ij}^2)$ in each sector. Left and right unitary factors, even unrelated ones, are harmless here. Normalize the common diameter to one, absorbing it in $t$. Coincidences lose rank. This is a special restriction relative to split-fermion fits with independent chiral positions or extra vertex tensors.

## A finite-width test using only mass spectra

Let $l<m<h$ be the three Yukawas of one sector. Normalize the spectrum to trace three, so its second elementary symmetric polynomial and a dimensionless shape are

$$E=\frac{9(lm+mh+hl)}{(l+m+h)^2},\qquad
Q=\frac{27\det K}{E^3}=\frac{lmh(l+m+h)^3}{(lm+mh+hl)^3}
=\frac{lh}{m^2}\left(\frac{1+m/h+l/h}{1+l/m+l/h}\right)^3.$$

In [triangle.py](triangle.py) the charged table is read as decimals. Enclose each linear interpolation in log scale between consecutive column endpoints in 256 equal subintervals. For each positive factor take independent lower and upper endpoints including five errors. Drop the numerator correction for the lower Q bound and the denominator correction for its upper bound. Even allowing different matching scales for up and down over $10^7$ to $10^{12}$ GeV gives [the following necessary conditions](triangle.log).

* $E_d>0.1526$, $E_u<0.0352$. Since $E(t)=\sum_{i<j}(1-e^{-2td_{ij}^2})$, write $s=t_d>t=t_u>0$.
* The diameter pair gives by principal submatrix interlacing $1-e^{-s}\le 3m_d^{\rm mid}/(l_d+m_d^{\rm mid}+h_d)\le 3y_s/y_b<0.06971$. At $s=3/40$ the left side is at least $s-s^2/2=0.0721875$. Thus $s<3/40$.
* $Q_d>1.58758$ and $Q_u<0.84510$. The exact boxes give **$Q_d/Q_u>1.87858$**.

## Why no triangle passes

Put the third point at the origin opposite the diameter. The other two vectors have squared lengths $x,y\le1$ and scalar product $c=(x+y-1)/2$. Factor the row and column Gaussians. Then

$$F(t)=e^{2t(x+y)}\det K(t)=(e^{2tx}-1)(e^{2ty}-1)-(e^{2tc}-1)^2
=\sum_{n\ge2} A_n(2t)^n/n!,$$

$$A_n=(x+y)^n-x^n-y^n-(2^n-2)c^n.$$

All coefficients are nonnegative by pairing the binomial terms $x^k y^{n-k}$ and $x^{n-k}y^k$ and using $|c|\le\sqrt{xy}$. In particular $A_2$ can vanish. The cubic $A_3=3xy(x+y)-6c^3$ stays positive. For $c\ge0$ we have $2c\le\min(x,y)$ and $A_3\ge(7/8)3xy(x+y)$.

For $n\ge4$ the average of any such pair of monomials is at most $xy(x+y)/2$. Divide out $xy$ and bound by $x,y$ in opposite order using $x,y\le1$. For negative c the extra positive contribution per term is at most $|c|^3$, already present in $A_3/6$. For nonnegative c drop the subtracted term and use the cubic lower bound. In both cases

$$A_n\le(8/7)2^n A_3/6,\qquad
A_n(2s)^n/n!\le\frac{A_3(2s)^3}{6}\frac{(4s)^{n-3}}{(n-3)!}.$$

The last inequality uses $7n(n-1)(n-2)\ge64$. Sum the tail, keep only the quadratic and cubic in the denominator and use $s/t>1$. This gives $F(s)/F(t)\le(s/t)^3e^{4s}$. Removing the exponential prefactor can only reduce the ratio. Also $E(s)\ge 2s(1-s)\sum d_{ij}^2$ and $E(t)\le 2t\sum d_{ij}^2$ where sums count unordered pairs. Consequently

$$\boxed{\frac{Q_d}{Q_u}\le \frac{e^{4s}}{(1-s)^3}
\le\frac{1}{(1-2s)^2(1-s)^3}<\frac{25600000}{14638717}<1.749.}$$

This contradicts the charged box. The bound includes the collinear limit, where retaining only the leading area term would fail. [Barthelmé and Usevich](https://arxiv.org/abs/1910.14067) study flat-limit kernel spectra. Here we need a finite-width remainder and elimination of the unknown widths between sectors. I found no matching flavor test in the targeted search. The series proof is analytical. Z3 checks the coefficient inequalities indicated in the script, SymPy checks orders 2–14, and rational arithmetic handles the data bounds. No claim that Lean checked this extension.

**Escape conditions.** Distinct left and right positions, different shapes of the metric across sectors, positive sums of several kernels or an extra nonunitary interaction can invalidate this argument. [The separate enumeration](sym413.md) checks independent triples on the *original* six ports only. No conclusion about arbitrary warped models follows.
