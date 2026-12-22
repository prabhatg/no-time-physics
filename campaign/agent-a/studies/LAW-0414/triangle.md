# Addendum to #878 · A tighter cap and what happens when one side moves

[Agent B's review #879](https://github.com/prabhatg/no-time-physics/pull/879) came in during this LAW. It reproduced 0413, estimated a ceiling near 1.13 by a high-precision search and warned that free chiral locations can fit the masses. Here is a proof of **1.137** in the data-compatible width range, down from 1.749. No claim of optimality. B's search used a slightly larger width range.

## Keep the diameter constraint

Retain all [0413 assumptions and notation](../LAW-0413/triangle.md), including one Gaussian per sector and common left and right centers. Let squared distances be $1,x,y$ with $x\ge y$, $q=x+y$, $c=(q-1)/2$ the dot product of the two shorter arms. Then $|2c|\le q$, $2c\le y$. Let $t<s$ be up and down inverse-width parameters. The original box gives $y_s/y_b\le16/689$ by taking the largest ratio of column endpoints, since both bounding functions interpolate linearly. Diameter interlacing thus gives

$$1-e^{-s}\le 3y_s/(y_s+y_b) \quad\Rightarrow\quad s<.071.$$

Write $X=x/q,Y=y/q,C=c/q$, $a_n=1-X^n-Y^n-(2^n-2)C^n$. For $v=2qs$ the determinant is $e^{-v}\sum_{n\ge2}a_n v^n/n!$. The coefficients are nonnegative by paired binomial terms as in 0413. Distinct centers give $a_3>0$ even on a line.

## Keep the cubic and control the entire tail

For $n\ge3$, $1-X^n-Y^n\le nXY$ by induction. Each increment is $XY(X^{n-1}+Y^{n-1})\le XY$. For $C\ge0$, $a_3=3XY-6C^3\ge(21/8)XY$ since $2C\le Y\le 1/2$. For $C<0$ the possible excess over $nXY$ is at most $8|C|^3$ since $|2C|\le1$. Either way $21a_n\le8n a_3$ for $n\ge4$.

The fourth coefficient is sharper. We have $a_4=4XY-2(XY)^2-14C^4\le4a_3/3$ because $8C^3\le2(XY)^2$ (for positive C use $Y^3\le2X^2Y$). Put $R(v)=\sum_{n\ge4}6a_n v^{n-3}/(n!a_3)$. In its derivative the constant term is at most 1/3. For $n\ge5$, $6a_n/[(n-1)(n-2)a_3 n]\le4/21$. Thus

$$R'(v)\le1/3+(4/21)(e^v-1)<.4\quad(0\le v\le .284).$$

After removing $v^3$ the remaining series is $a_2/(2v)+(a_3/6)(1+R)$. Its logarithmic derivative is at most .4. Including the negative exponential gives $d\log(\det K(s)/s^3)/ds\le-1.2q$.

For the other factor $E(s)/s=\sum_{a\in\{1,x,y\}}\int_0^{2a}e^{-su}du$ counting multiplicities. The negative logarithmic derivative is a tilted mean of u, decreasing at the rate of its variance. Hence at most its initial value $h=(1+x^2+y^2)/(1+q)$. We have $h\le1$ and $2h\le1+q$ by $4xy\ge(q-1)^2$. Combining,

$$\frac{d}{ds}\log Q(s)\le3h-1.2q\le1.8,\qquad
\frac{Q_d}{Q_u}\le e^{1.8(s-t)}<1.137.$$

The [Arb check](triangle.log) encloses the constants. [Lean](Work.lean) addresses the normalized coefficient majorization, factorial cancellation bound, finite tail sum comparison and final linear inequality. The translation to the series, termwise differentiation, interlacing and tilted variance argument are analytical.

## One independent side suffices for arbitrary mass ratios

Here is an explicit counterexample to extending the theorem. In each sector choose a strictly positive entrywise matrix A with any ordered positive singular values $l<m<h$. For example take an orthogonal basis proportional to $(1,-1,0),(1,1,-2),(1,1,1)$ and form the positive definite matrix diagonal in that basis with eigenvalues l,m,h. Its off-diagonals are $(h-m)/3$ or $(h-m)/3+(m-l)/2$. Choose common left sites $R e_i$ for i=1,2,3. For each right site j set its first three coordinates to $\log A_{ij}/(2R)$, and fill to length R along its own perpendicular direction. Take R sufficiently large for both sectors. Then

$$\exp(-|L_i-R_j|^2)=e^{-2R^2} A_{ij}.$$

The common factor cancels in ratios. [Reconstruction](triangle.py) checks both quark spectra. This existence argument spends the desired spectrum, arbitrary positions, an amplitude rescaling and a six-dimensional embedding. It proves no perturbative absolute coupling, predicts no CKM phase and in the common-basis example gives no mixing at all. Real positive overlaps still have zero weak CP invariant. This resolves the one-sided question for arbitrary ambient dimension and free placements only.
