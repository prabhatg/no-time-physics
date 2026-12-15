# Does the induced photon fix the neutral binding?

**Answer to #416, item 2.** At the symmetric LAW-0190 saddle put both bare kinetic coefficients exactly at zero at the same lattice cutoff. With the full face path prescription, two unit-charge complex scalars per replica and the unit auxiliary vertex, the determinant predicts a finite matching difference

$$
 0.633670164018 < D_*=\lim_{m\downarrow0}\{B_m(0)-24Z_m\}<0.633670164612 .
$$

This is a **rational series certificate** with a separate verifier and an analytic reduction given below. It meets the [.630,.640] target in [protocol.md](protocol.md). The two zeros alone leave the local coefficient $g^{-1}$ free. At identical leading photon response one can obtain either of two distinct stable pole masses, or no subthreshold pole. A stronger hypothesis, setting $g^{-1}=24 Z_m+D_*$ with no residual constant, predicts a pair **whose mass divided by the charge mass tends to zero**. It loses the old mass ratio near 1.50.

The distinction matters. The old .6652070628 was a fitted offset for the inverse **contact**. The present .633670164… is an offset for the static **bubble**. Terazawa, Akama and Chikashige and the Bardeen–Hill–Lindner construction provide prior context for induced fields and compositeness boundary conditions. Neither the concept nor the normalized one-loop log ratio 24 is a discovery here. This calculation concerns the finite part of this lattice determinant and the consequence of using it as a contact prescription. The electromagnetic convention is $e^2=1/(NZ_m)$ at this order.

## 1. Remove the logarithms before setting the mass to zero

Use the [LAW-0190 face determinant](../../LAW-0190/induced/README.md) with no tree Wilson term. The [bounded disk](../../LAW-0190/stability.md) has no auxiliary gradient. Its flavor symmetry excludes photon–auxiliary Hessian mixing at zero auxiliary field. All formulas are for the leading saddle in the infinite-volume vacuum, with $m>0$ until the subtraction has been performed.

Write $\langle\cdot\rangle$ for normalized four-torus integration, $X=\cos k_1,\ Y=\cos k_2$, and $a,b,c,d$ for $(2+\cos k_i)/3$ in axis order. Let $R=cd,\ P=abR,\ H=m^2+3(1-P)/2$. Subscripts denote momentum derivatives. The inherited acoustic curvature formula is

$$
 Z_m=2\left\langle W_2/H -2H_x V_2/H^2+
 H_x^2(H H_{yy}-H_y^2)/(4H^4)\right\rangle ,
$$

with $V_2=-R\sin k_1(1+Y)/96,\ W_2=-R S/48$, where $S=(1-X)[1-3(1+Y)/2]/2$.

Set $A=\langle H_x^2 H_{yy}/H^3\rangle$, $J=\langle H_x H_y H_{xy}/H^3\rangle$, $K=\langle H_x^2H_y^2/H^4\rangle$. Integrate the periodic derivative of $H_x^2H_y/H^3$ in the second direction to obtain $A+2J=3K$. Integrating the divergence of $(H_x H_{yy},-H_x H_{xy})/H^2$ gives $\langle(H_{xx}H_{yy}-H_{xy}^2)/H^2\rangle=2(A-J)=3(A-K)$. Thus the derivative term reduces to a Hessian minor. Since $B_m(0)=\langle H^{-2}\rangle$, the finite difference becomes

$$
 D(m)=\left\langle\frac{1-R^2 T}{H^2}+\frac{RS}{H}\right\rangle,\qquad
 T=XYab-\frac{(1-X^2)(1-Y^2)}{9}+(1-X^2)b(1+Y)/2 .
$$

The first numerator vanishes quadratically near zero. Each combined term is bounded there by a constant times $|k|^{-2}$, integrable in four dimensions. Dominated convergence allows the zero-mass limit. This is essential because the two original terms are separately divergent. Integrating the raw massless curvature by parts without a regulator could lose a surface contribution.

## 2. Exact enclosure and sign

Let $\ell=3/(3+2m^2)$. Expanding the geometric denominators gives

$$
 D(m)=\sum_{n\ge0}\big[A_n\ell^{n+2}+B_n\ell^{n+1}\big],\quad
 A_n=\tfrac49(n+1)\langle P^n(1-R^2T)\rangle,\quad
 B_n=\tfrac23\langle P^n R S\rangle .
$$

Absolute summability under the integral follows from the same bound with absolute numerators. Put $M_n=\langle a^n\rangle$. Each summand factors into four moments with indices $n,n+1,n+2$. Integrating the derivative of $\sin k_1\,a^n$ gives
$3(n+1)M_{n+1}=(4n+2)M_n-nM_{n-1}$ with $M_0=1, M_1=2/3$. The contact contribution is $B_n=(M_n-M_{n+1})(5M_n-9M_{n+1}) M_{n+1}^2/2<0$ by log-convexity of moments.

[Generator](moment.py) and [verifier](verify.py) use exact integer endpoints on a $10^{-30}$ grid. The former propagates $M_n$ and $M_n-M_{n-1}/3$ with positive coefficients and expands $T$. The latter independently propagates ratios $r_n=M_{n+1}/M_n$ and contracts the raw angular expression. Degree-four moment products change by at most four times the largest interval width on the unit cube. The checker uses the absolute polynomial coefficients to cover all rounding, independently encloses the partial sum, checks agreement and verifies $A_n+B_n>0$ term by term up to $N-1=99999$. The final interval uses the verifier's own bounds.

For the tail write $x=1/n$. Starting from the independently enclosed $r_N$, induction gives

$$
 1-x/2\le r_n\le 1-x/2+x^2,\qquad
 r_{n+1}=\frac{4+6x-(1+x)/r_n}{3+6x}.
$$

The map increases with its ratio argument. The verifier substitutes both endpoints, clears rational functions and bounds the nonconstant polynomial terms by absolute coefficients at $1/N$ after extracting leading powers. The same check gives $1-x\le M_{n+2}/M_n\le1-x+4x^2$. Substitution of $r_n=1-x/2+ux^2$ and $M_{n+2}/M_n=1-x+wx^2$ with $0\le u\le1,\ 0\le w\le4$ into the raw moment contraction yields

$$
 \left|(A_n+B_n)/M_n^4-4/3\right|<7/n .
$$

Thus positivity persists. For $L_n=n^2M_n^4$ the same endpoint method gives $1-3/n^2\le L_{n+1}/L_n\le1+5/n^2$. Multiplying gives $1-3/(N-1)\le L_n/L_N\le 1/[1-5/(N-1)]$ by the product lower bound $ \prod(1-x_i)\ge1-\sum x_i$ for $0\le x_i\le1$, applied also to reciprocals. Finally $1/N\le\sum_{n\ge N}1/n^2\le1/(N-1)$ by integral comparison. [Exact output](verify.log) encloses both the partial sum and the total.

In particular $D_* > D(m)$ for every positive mass since the difference per term is

$$
 (1-\ell^{n+2})(A_n+B_n)-\ell^{n+1}(1-\ell)B_n>0.
$$

## 3. A contact rival and a falsifiable stronger matching rule

For $M=2\,\mathrm{asinh}(m)$ and $0<r<2$ choose the local coefficient $g_r^{-1}=B_m(i r M,\mathbf0)$. The time-summed bubble below threshold is the spatial integral of
$R_p^2\sinh(2E_p)/[2\sinh^2 E_p-2\sinh^2(rM/2)]$ with $R_p=2/(b_p\sinh E_p)$, $b_p=\prod_{i=1}^3[(2+\cos p_i)/3]$, and $\sinh^2(E_p/2)=[m^2+1.5(1-b_p)]/b_p$. It increases strictly with $r$. Thus both $r=1/2$ and $3/2$ give positive margins $\kappa_r=g_r^{-1}-B_m(0)$ and distinct positive-residue poles. The LAW-0190 barrier at $\lambda=1$ keeps both zero saddles stable. A third choice above the finite threshold bubble excludes a pole. Finiteness follows from the integrable three-dimensional $1/|p|^2$ edge. None changes the leading photon determinant, both bare kinetic zeros or the input mass. Even the induced auxiliary kinetic coefficient is the same because the shift is constant. This construction defeats a unique charge-to-binding map under these hypotheses.

The finite offset itself is regulator and matter dependent. For instance adding a decoupled-from-auxiliary but charged heavy **pair** at fixed lattice mass contributes positive $Z_h$ by the original loop bound and shifts $D_*$ by $-24Z_h$ without altering the two bare zeros or the light log coefficient. This is a changed microscopic theory, used only to test universality.

If one instead **adds** $g^{-1}=24 Z_m+D_*$, then $\kappa=D_*-D(m)>0$ tends to zero. For $m\le1/4$ the cube $|p_i|\le m$ gives $b_p\ge1-m^2/2$, $2m\le\sinh E_p\le3m$, $M\ge m$. Its normalized volume is $m^3/\pi^3>m^3/64$. The bubble numerator is at least $16/(9m)$, the positive shift in the denominator is at least $r^2m^2/2$, and each denominator in the subtracted product is at most $18m^2$. Consequently

$$
 B_m(i r M,\mathbf0)-B_m(0)\ge r^2/23328.
$$

For sufficiently small $m$ the shift at $r=1$ exceeds $\kappa$. The pole exists by continuity and strict monotonicity, and $r_{\rm pole}^2\le23328\kappa\to0$. This argument is conditional on the saddle model. The precise $D_*$ matters asymptotically because a fixed rounding error is another contact input.

## 4. Numerical controls and proof scope

[Independent quadratures](numerical.py) use a squared-coordinate four-dimensional grid for $Z$ and $D$, and a cubed-coordinate spatial grid for the time-summed bubble. At positive mass the original and integrated-by-parts curvature terms must agree to $2\times10^{-6}$, as must the independent static bubbles. The 36-node run missed the static check at .003125. Its [partial output](failed-resolution.txt) is retained. Only that row uses 54 and 64 nodes in place of 36 and 48. The maximum change of reported columns must be below .0002. The zero-mass numerical check combines terms on a common grid after the integration-by-parts reduction. It gives .633670165. These are convergence diagnostics.

| m | Induced Z | D(m) | Locked pole / M | Margin for 0.5 M | Margin for 1.5 M |
|---|---:|---:|---:|---:|---:|
| .1 | .0197653 | .61454647 | 1.01878 | .004204 | .049780 |
| .05 | .0255858 | .62814833 | .56462 | .004299 | .050750 |
| .025 | .0314303 | .63211126 | .30272 | .004323 | .050999 |
| .0125 | .0372808 | .63323634 | .16011 | .004329 | .051061 |
| .00625 | .0431328 | .63355072 | .08408 | .004331 | .051077 |
| .003125 | .0489853 | .63363756 | .04394 | .004331 | .051081 |

The [first moment calculation](failed.txt) used twice the proper seagull contribution and gave an erroneous partial sum .516559… with denominator $9F^4$ for scale $F$. The discrepancy with direct integration exposed the factor of two. The correct denominator is $18F^4$ with the other numerator contribution doubled. The separate raw-moment check instead uses $162F^4$. Only the corrected result is used.

Run **bash replay.sh** in this directory with the parent dependencies and Lean 4.19 Std. It checks the protocol hash, replays [ten Lean lemmas](Offset.lean), [14 unsatisfiable negations and one satisfiable rival](guard.py), recomputes the integer certificate, runs the separate checker and reruns the numerical controls. The generator and checker use only exact arithmetic for the series. The reduction to the series, convergence, spectral interpretation, cube restriction and induction arguments are analytic with machine checks of their algebraic steps. There is no end-to-end formalization of the path integral.

This extension leaves the finite-N obstruction in place. The pole at fixed $N e^2$ in the large-N expansion gives no finite elementary coupling as $N$ increases. Time still uses a chosen transfer direction and external energy calibration. Distance still uses a spatial lattice unit and Fourier labels. The comparisons admit a fundamental metric with the same records.

