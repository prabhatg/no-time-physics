# An exact-vacuum control for the fourth probe

[Protocol](mink-plan.md) · [Calculation](mink.py) · [Numerical rows](mink.log)

**The same Minkowski vacuum fails the cubic transfer test on four moments per chirality and passes it on eight.** The exact state alone does not ensure that the modular generator computed after finite compression acts geometrically. At 32 moments all seven gains and both local consistency tests pass. The algebra here differs from the one obtained by spectral cuts on an order. This result provides a control for that experiment and leaves the cause of its discrepancy open.

## Eliminate the infrared constant before computing a generator

Use two independent chiral copies in the supplied 1+1 null square $u=t+x,v=t-x$, with $|u|,|v|<1$. For either coordinate s take the chiral vacuum distribution

$$
W(s,r)=-\frac{\log|s-r|}{4\pi}+c+\frac{i}{8}\operatorname{sgn}(r-s).
$$

The real constant c drops out exactly. The n-th Legendre polynomial $P_n$ for $n\ge1$ has zero integral. Its primitive $f_n=(P_{n+1}-P_{n-1})/(2n+1)$ vanishes at both endpoints. Thus a field moment $M_n=\int P_n\phi=-\int f_n\partial_s\phi$ uses only the chiral current. The zero-extended primitive is continuous and piecewise smooth with finite derivative norm. It can be approximated in that norm by compact interior smooth smearings. This is a finite family of current observables with no separately chosen scalar zero mode.

Write $W_{ij}=C_{ij}+iD_{ij}/2$ for the moments. For i,j from 1 through m the exact entries are

$$
C_{ij}=\begin{cases}
-2/[\pi((i-j)^2-1)((i+j+1)^2-1)] & i+j\text{ even},\\
0 & i+j\text{ odd},
\end{cases}
\qquad
D_{ij}=\begin{cases}
(j-i)/[(2i+1)(2j+1)] & |i-j|=1,\\
0 & \text{otherwise}.
\end{cases}
$$

The sign integral yields $D_{ij}=-\int P_i f_j/2$. For the log integral, integrate by parts against $f_j$ and use the principal value $Q_k(s)=\frac12\int P_k(r)/(s-r)\,dr$. This gives $2(Q_{j+1}-Q_{j-1})/(2j+1)$ for the inner log integral. The Legendre equation and its two endpoint terms give $\int P_i Q_k=[1-(-1)^{i+k}]/[i(i+1)-k(k+1)]$ for different indices. Equal indices have odd integrand. Substitution gives C. A separate exact rational implementation checks all 144 entries of each matrix through m=12 by expanding the shifted polynomials into monomials and integrating over both ordered triangles.

## Which operation comes first?

For even m the skew tridiagonal D is invertible by expansion of its determinant in adjacent pairs. The compressed Gaussian calculation whitens C, diagonalizes $iC^{-1/2}DC^{-1/2}$, maps each signed eigenvalue d to $\operatorname{sgn}(d)\log[(2+|d|)/(2-|d|)]$, multiplies by −i and removes the whitening. Rescaling by the Legendre norms $2/(2n+1)$ converts this moment generator into a generator on field coefficients. The default numerical occupation floor is $10^{-10}$ on $1/|d|-1/2$. An independent calculation uses Cholesky whitening and a real SVD between opposite parities at 90 and 135 decimal digits with no floor. Scores after that calculation are evaluated in double precision.

The comparison instead starts with the supplied continuum geometric generator $\pi(1-s^2)\partial_s$ and projects its output onto the same polynomials. Projection removes constants. Every displacement and its geometric derivative are representable modulo constants from m=8 onward, so this control is exact there. At m=4 the four primary polynomials and their first geometric derivatives are already representable. Their failure under the restricted-state generator cannot be explained by losing the highest power of their first geometric derivatives.

Let a,b,c,d denote the responses to $t,tx,t^2+x^2,t^3+3tx^2$ in that order. Fit three additive constants to $tc-2xb-2(t^2-x^2)a=0$ on even rows of the interior midpoint grid. Evaluate on odd rows and predict $d=3(t^2-x^2)a+6xb$ without fitting its shape. The first denominator is the root sum of squares of the three geometric terms. The second is the norm of the centered geometric d. Adding a 50% cubic distortion yields exactly .5 transfer error in the control. Gains are projections of centered responses onto the centered geometric targets. No probe gets a fitted time unit.

## Resolution and logarithmic sensitivity

|Moments per chirality|Three-profile error|Cubic transfer error|Gain of t|Cubic gain|Chiral F gain|Floored modes|
|---:|---:|---:|---:|---:|---:|---:|
|4|.01739|.34970|.97748|.48342|.59792|0|
|8|.00127|.07606|1.00262|.86832|.90151|0|
|16|.000272|.01795|1.00113|.96655|.97587|0|
|32|.0000581|.004720|1.00031|.99112|.99355|6|
|64|.0000301|.001346|1.00008|.99769|.99817|19|
|128|.0000352|.000727|1.00002|.99940|.99938|49|

The table uses the primary floor and $F(s)=(1-s^2)^3$. At m=32 both quadratic gains are .99662, both cubic gains .99112 and both chiral gains .99355. The largest gain separation is .00919, below .05. No-floor inversion gives .004676 for cubic transfer at m=32, with agreement to better than 1e−10 between the two high-precision computations. The maximum frequency without clipping is 42.98 versus 23.03 with the primary floor. At m=128 the cubic error varies from .02953 to .000313 when the floor changes from 1e−6 to 1e−13. The fixed-floor sequence cannot certify continuum convergence. These deterministic checks have no host sampling intervals.

All geometry and the vacuum law were supplied. Neither an absolute clock nor an independent radius emerges. A fundamental metric remains compatible. A direct discriminator would compress both the order state and reference state on the **same** smeared current family and compare the commutator, covariance and modular responses separately.

Replay with `OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python mink.py > mink.log`. The first row names the columns. Each numerical row gives m, method, count of clipped positive modes, maximum modular frequency, the two local errors, seven centered gains and seven centered relative errors. The final three probes are $x^3+3t^2x,F(u),F(v)$. Zero maximum frequency in the projection rows is a placeholder since this control uses the continuum derivative directly.
