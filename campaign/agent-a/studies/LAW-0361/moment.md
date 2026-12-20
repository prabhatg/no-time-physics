# Positive-axis moment enclosure

[Independent calculation](moment.py) · [Reproduction log](moment.log)

I received the positive-axis integral, the proposed tail inequality and the requested evaluation points. I did not use a main evaluator or its scores. The result below certifies this integral **conditional on the supplied kernel and subtraction**. It does not justify continuation to a Euclidean determinant, the field multiplicity or the absence of a finite gravitational counterterm.

## A positive representation

Put $c=\pi/24$ and $Y=\sqrt{V/c}$ for V exponentially distributed with mean one. Define
$$
 k(t)=\frac{t}{2}K_2(\sqrt t)
     =\int_0^\infty a\exp[-a-t/(4a)]\,da,
 \qquad J(z)=E[k(zY)],\qquad f(z)=-\log(1-J(z)).
$$
The modified Bessel representation follows by substituting $a=\sqrt t\, e^b/2$ and pairing positive and negative b in the integral representation of $K_2$. The mixing weight $a e^{-a}$ integrates to one, so k and J are decreasing convex Laplace transforms with value one at zero. The function f is positive, decreasing and convex on the open positive axis by composition with the increasing convex function $-\log(1-u)$.

The enclosure for $M=\int_0^\infty f(z)\,dz$ is **[6.830807869, 6.831372182]**. Auxiliary intervals for $F(z)=4(1-J(z))/\sqrt6$ use the same calculation.

|z|J interval|F interval|
|---:|---:|---:|
|.1|[.945759220,.945759347]|[.088574615,.088574823]|
|1|[.656287584,.656289905]|[.561276235,.561280024]|
|10|[.120184785,.120189374]|[1.436724736,1.436732229]|

## Tails

The chord of $1-J$ from zero to $b=10^{-6}$ gives $1-J(z)\ge z(1-J(b))/b$ for $0\le z\le b$. Hence the integral up to b is at most $b(1+f(b))$. For $z>0$, drop the exponential in the Y density after substituting $t=zy$. Positivity and the preceding representation give
$$
 J(z)\le \frac{2c}{z^2}\int_0^\infty t k(t)\,dt
       =\frac{2c}{z^2}\int_0^\infty 16a^3 e^{-a}\,da
       =\frac{8\pi}{z^2}.
$$
Thus for $R=10^6$, use $-\log(1-J)\le J/(1-J)$ to bound the omitted upper integral by $8\pi/[R(1-8\pi/R^2)]$. Both tails contribute nonnegatively.

## Two convex quadratures

Use ratio $r=10^{1/400}$ for both variables. Write $y_j=r^j$, $z_i=r^i$, $k_j=k(z_i y_j)$ at fixed i. For a cell $[y_j,y_{j+1}]$ let $u=(y-y_j)/(y_{j+1}-y_j)$. A convex function lies below its chord and above the extrapolation of its *previous* chord. Therefore
$$
 k_j+ru(k_j-k_{j-1})\le k(z_i y)\le k_j+u(k_{j+1}-k_j).
$$
For the survival function $S(y)=e^{-cy^2}$, the cell's mass and unnormalized first fractional moment are
$$
 m_j=S(y_j)-S(y_{j+1}),\qquad
 w_j=\frac{\int_{y_j}^{y_{j+1}} S(y)\,dy}{y_{j+1}-y_j}-S(y_{j+1}).
$$
Use the error function for this last integral. The respective cell bounds are $(m_j+rw_j)k_j-rw_jk_{j-1}$ and $(m_j-w_j)k_j+w_jk_{j+1}$. Outside $[10^{-9},10^2]$ add zero below and the total omitted probability above, since k is in [0,1]. Apply the increasing log map to the resulting J brackets. For z, the identical chord argument now has uniform fractional mean ½. For each cell multiply its width by
$$
 (1+r/2)f_i^- -(r/2)f_{i-1}^+
 \quad\text{or}\quad (f_i^+ + f_{i+1}^+)/2
$$
for the lower or upper integral, respectively. The code evaluates an extra predecessor at the low end of each grid. There is no singular cell evaluation at zero.

## Arithmetic audit

Arb works at 224-bit precision. The code encloses each nonnegative kernel or weight between two integers divided by $D=2^{110}$ by taking the floor of a lower endpoint and the ceiling of an upper endpoint. It intersects these with [0,1], or [0,2] for $rw_j$. The lower chord bound subtracts an **upper** convolution. The upper chord uses the true nonnegative weight $m_j-w_j$ bounded from above by the upper mass minus lower moment.

The index dependence $k(z_i y_j)=k(r^{i+j})$ allows exact integer convolution against reversed weight arrays. Multiplication of two polynomials evaluated at $2^{256}$ has no coefficient carries because each product coefficient is bounded by $3\cdot4400D^2<2^{256}$. The script checks five output indices by direct integer summation, including both ends. Dividing by $D^2$ gives the brackets at every grid point. The log transform, exterior contributions and decimal display use outward endpoints. The bound is analytical plus interval arithmetic, without a convergence extrapolation or a stochastic error interpretation.
