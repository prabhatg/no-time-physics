# A necessary quartic discriminant on the surviving rank-seven families

**Update after review — ordinary series, this tangent, fixed 0111, classical.** [The new ordered-row test](../LAW-0148-review/boundary/discriminant.md) directly excludes the mixed point and both separate rank-seven families through degree seven within the specified complex. The original cyclic proof, fractional-power argument and earlier dimension bound retain their conditional status.

**Scaling correction.** The determinant in the unscaled third coordinate at $x=1$ is $27y^6/275$. Using $y$ times that coordinate as variable gives the $27y^4/275$ printed in the original argument. The nonvanishing domain is unchanged.

**Scope — ordinary series, this tangent, fixed 0111, classical.** The tangent is $a_{16}+3a_{21}+a_{24}$. The all-corrections exclusion assumes the cyclic comparison. The fractional-power argument and the bound of at most eight affine dimensions on the separate rank-seven charts are conditional.

**Exploratory bound.** Assuming the regular cyclic slice and chart comparisons in the [ramification analysis](charts/puiseux.md), a proper algebraic subset of each nine-dimensional family contains every ordinary tangent that survives through degree seven. This gives an upper bound of eight affine dimensions for those survivors. It does not establish that the subset is nonempty.

## Why a boundary point can answer a generic question

Use the [fifth-order chart](charts/README.md) before imposing the two nonzero mass minors $u_{12}u_{18}\ne0$. Normalize $x=u_{16}=1$, let $y=u_{24}\ne0$ and let $f$ run over the remaining flat parameters including $y-1$. The closure contains the mixed tangent at $f=0$. Simply excluding that single point would be insufficient because compatible corrections could become unbounded on approach.

Instead eliminate the active corrections using a polynomial whose leading coefficient stays nonzero. Write $H=t h$ and $(S,B_1,J_1)=t L$ in the notation of the chart analysis. For an ordinary jet these divisibilities hold after centering the active coordinates at their zero leading values. Use the regular normal solutions to the required order. The reduced potential is

$$
t^7\Psi(f)+t^8 E_f(h,L)+O(t^9).
$$

For a jet through order seven the curvature is $O(t^8)$. Its scalar is $O(t^9)$ by differentiation. Each original transverse gradient is $O(t^8)$, hence differentiation in $f$ introduces at least one more factor of $t$, and differentiation in $h,L$ introduces two. Solving the normal equations exactly instead of through the jet order does not change these necessary terms. In the scaled variables the two normal blocks have leading Hessian orders four and five with invertible leading matrices. Their required further displacements are at least orders five and four, respectively, since their scaled gradients are $O(t^9)$. The change in scalar is of order greater than eight. Equivalently one can substitute the formal normal solutions into the jet modulo these orders. At the limiting flat coordinate $f_0$, we obtain

$$
\Psi(f_0)=0,\qquad d\Psi(f_0)=0,\qquad
E_{f_0}=0,\qquad \partial_{h,L}E_{f_0}=0.
$$

The $d\Psi$ condition removes dependence of the eighth coefficient on the first change of $f$. It is essential here.

## Elimination

At fixed $f_0$ the chart derivative calculations give

$$
E_{f_0}=\tfrac12 L^T QL+
(y^2 h^2+\alpha h+d_1,d_2,d_3)L+
\beta h^2+d_H h+c .
$$

The coefficients are regular near the mixed tangent. They are rational functions on the normalized chart. Indeed the finite Taylor coefficients of a fixed smooth slice are constant tensors on the 26 coordinates. Evaluation on the chart and solving finitely many normal equations use rational operations and pivots nonzero at the mixed point. No rationality of the constants themselves is needed. The block $Q$ has determinant $27y^4/275$. Denote the displayed linear row by $b^T$. Then $L=-Q^{-1}b$, and the remaining one-variable polynomial is

$$
P(h)=\beta h^2+d_Hh+c-\tfrac12 b^TQ^{-1}b.
$$

A solution requires $P=P'=0$. Its leading coefficient is $y^2/3$. At $f_0=0$, the mixed scalar gives $\alpha=\beta=c=d_1=d_2=d_3=0$ and $d_H=18$. Consequently

$$
P(h)=h^4/3+18h,\qquad
\operatorname{Res}(P,P')=-104976.
$$

In fact $(-4h^2/729)P+(h^3/729+1/18)P'=1$. This excludes a common complex root. The [exact computation](discriminant.py) also shows why the unknown constant cannot simply be dropped away from this point.

After clearing denominators the resultant is therefore a nonzero polynomial on the irreducible chart closure. Outside the domains of the chosen pivots include their zero loci in the exceptional set. A nonzero polynomial cuts a proper subset even after imposing both nonvanishing mass minors, a dense open condition. Restoring scale gives affine dimension at most eight. Factor exchange gives the same bound on the companion chart.

At the time of this bound the full discriminant as a function of $f$ was unknown. A zero discriminant is necessary only. Either an invalid normal comparison or a critical-value term absent from this expansion could invalidate the bound. The follow-up linked above computes $\Psi$, its flat derivatives and the remaining discriminant coefficients before pursuing an eighth-order example.
