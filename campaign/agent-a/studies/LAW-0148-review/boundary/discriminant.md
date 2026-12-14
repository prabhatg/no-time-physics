# The full discriminant and the rows it misses

**LAW-0148 scope — ordinary series, this tangent, fixed 0111, classical.** For the two additional families use the [chart coordinates and complete sixth gradient](gradient.md). The same formula applies on 34-1 by the stated exchange. Every tangent on these two families has a sixth-order bundle jet over the complex numbers. **None has a seventh-order jet.** At the mixed tangent the same calculation gives a second, direct test independent of the cyclic argument.

## A seventh-order test that allows all corrections

Let $U=\partial a/\partial(u_0,u_6,u_8,W,r,k,x,v,y)$. Write $q$ for the thirteen second-order parameters, $c_*(q)$ for the corrected third addition and $d_*(q)$ for the fourth addition solving the image rows. Keep all nine flat second-order parameters symbolic. On this family the source through degree seven, including the linearized image terms, is
$$
t^6 Z_6(q)+t^7 R_7(q)\pmod {t^8}.
$$
The convention is positive ordered curvature. Use $Z_6=w-Jd_*$ from [gradient.py](gradient.py). The entries of $R_7$ include $(DF_4-D^2p[b,-])d_*$. In particular one cannot drop the fourth correction or replace the first term by a cyclic permutation of a raw Čech product.

Here is why $M=U^T R_7$ on the sixth locus is a necessary test for **every** continuation.

1. The fifth equation on the fifteen free second slots is affine, since $K^T D^2p[K,K]=0$. Its rank-two projection and the nonzero thirteen-row minor of $D$ give exactly the parameterization in the gradient calculation. The same rank-two matrix acts on the third kernel addition at six. After the two pivots, every possible third addition is $c_*+D\lambda$.
2. Substitute $q+t\lambda$ for $q$ in the entire family, including $c_*$ and $d_*$. The new third addition is exactly the one requested. The induced fourth change is $\partial c_*\lambda$. The seventh change is $\partial Z_6\lambda$, with zero projection because $U^TZ_6=0$ **identically**. This does not differentiate along a root branch or invert the critical Hessian.
3. The remaining fourth freedom is $K\mu$ and changes the seventh row by $(DF_4-D^2p[b,-])K\mu$. Its projection is zero. The fifth addition contributes $-Je$, also killed. Higher coefficients have no projected contribution at seven because the reduced map starts in degree three. Regular exact changes are gauge choices. See [verify6.py](verify6.py).

The [tensor calculation](project7.py) substitutes the three solved active variables and works modulo the **monic cubic** $z^3+p_0 z+27/2$. It verifies $Z_6=0$ there. Polynomial remainder preserves multiplicity. It never inverts the cubic discriminant.

## Direct obstruction

In the order of coordinates above, use subscripts for paired rows, not partial derivatives of a posited potential. [The computed rows](project7.log) give
$$
\boxed{v M_v-W M_W=-\frac8{27}r x^4 v^3.}
$$
Both $v$ and $W$ are genuine chart coordinates. For instance $M_v$ includes the dependent slot $20$ and $M_W$ includes the negative of slot $9$. On $xyrv\ne0$ this already contradicts $R_7=0$. No assumption of cyclicity on intermediate products enters. The independent row $M_{u_6}=-36 x^2 y^4 u_6/5$ gives the same necessary zero as the reciprocal shape test.

Even on the closure with $xy\ne0$, there is no survivor. If $r=0$, one has $M_W=-16 x^3 y^3 v/3$, forcing $v=0$. Whenever $v=0$,
$$
x M_r+y M_{u_8}=-2x^2 y^6\ne0.
$$
This includes the mixed tangent $x=y=1$ with the other coordinates zero. In the original logs the last combination is $R_{12}+R_8-R_{10}=7+159/2-177/2=-2$. [Two full-row comparisons](audit7.log) also give $a^TR_7=-162\theta^2$. The results assume the published complex, pairing, quotient chart and exact cochain reductions. Neither $x=0$ nor $y=0$ is a rank-seven point of these charts. The formulas do not classify other tangents there.

## Scalar calculation including its constant

Put $R=r/x$, $I=u_8/y$, $K_0=k/y$, $D_0=u_6/y$, $A=Wxv/y^3$, $V=xv/y^2$. In these coordinates
$$
\begin{aligned}
p_0&=23AR/18-(R-I)^2/4+K_0^2/2,\\
C&=p_0^2-16A-8RV^3/27+21R-6K_0-27I-54D_0^2/5,\\
F(z)&=z^4+2p_0 z^2+54z+C,\qquad P=x^2y^6 F(z)/3.
\end{aligned}
$$

Integration of the sixth gradient fixes the nonconstant part. Subtraction of eight times the integrated polynomial from $a^TR_7$ modulo the cubic leaves a remainder independent of $z$ and all nine flat additions. Dividing this remainder by eight fixes the constant in $P$. On that quotient ring the computation separately checks $8P=a^TR_7$ and **all nine** $M_i=\partial_i P$ with $z$ fixed. A derivative of the change in $z$ would be multiplied by $F'=0$. These are exact finite identities. Interpreting $P$ as a coefficient of a smooth cyclic action still needs the comparison in the original review. We use no degree-eight bundle equation.

For the monic polynomial the full discriminant is
$$
\Delta=256C(C-p_0^2)^2+839808Cp_0-93312p_0^3-229582512 .
$$
This rational expression with the displayed $p_0,C$ is the pullback on each chart. For $P$ in $z$ multiply by $(x^2y^6/3)^6$ for its discriminant and by $(x^2y^6/3)^7$ for its resultant with the derivative. In $H$ additionally divide by $(xy)^{12}$ and $(xy)^{16}$ respectively. At the mixed point $p_0=C=0$ and the resultant is $-104976$.

## Exceptional set

A common root $w$ must be nonzero. Exactly the following parameterization gives the entire zero set of $\Delta$,
$$
p_0=-w^2-27/(2w),\qquad C=w^4-27w.
$$
It follows by eliminating $p_0$ with $F'(w)=0$. Then $F''(w)=2(4w^3-27)/w$. There are no quadruple roots or two double roots, since a monic square with no cubic term has no linear term. On the rank-seven open set the coefficient map has rank two. Indeed $\partial_W p_0\ne0$, while $v\partial_v-W\partial_W$ kills $p_0$ and has nonzero action on $C$. Thus the double locus is a hypersurface, and its triple-root singular locus has codimension two.

| Stratum | Scalar behavior | Seventh bundle test |
|---|---|---|
| $\Delta\ne0$ | No common root | Fails |
| $\Delta=0$, $16p_0^3+19683\ne0$ | One double root | Fails even at the double root |
| $p_0=-3s^2$, $4s^3=27$, $C=-3s^4$ | Triple root $s$, simple root $-3s$ | Fails at the triple root |
| Same $p_0,s$, $C=24s^4$ | Double root $-2s$, other stationary point $s$ is degenerate and off the zero set | Fails at the double root |

Indeed on this last critical-cubic stratum the discriminant factors as $256(C+3s^4)^2(C-24s^4)$. Every other $C$ there is covered by the first row.

These exceptional cases are attained. Set $x=y=r=u_8=1$, $k=u_6=u_0=0$, $Wv=18p_0/23$ and $v^3=27(p_0^2-C-16Wv-6)/8$. For $w=1$ one gets $p_0=-29/2$, $C=-26$, $v^3=1022949/736$ and the obstruction is $-37887/92$. The same construction with each exceptional $s,C$ above has $v\ne0$ by exact reduction modulo $4s^3-27$. See [the examples and controls](normal.log). They meet the scalar and fourth-order shape conditions, so dropping the other seventh rows would produce false positives.
