# How sharp was the visibility bound?

[Review extension](extension.md) · [Candidate search](sharp.py) · [Primal and dual vectors](dual.dat) · [Arb verifier](certify.py) · [Certificate](certify.log)

The [0358 interval](../LAW-0358/probes.md) was conservative. For its exact reference generator the **minimum fraction lies in [.4522957549,.4522957610] and the maximum in [.4569446636,.4569446697]**. The old [.451653,.457596] endpoints cannot be attained. These are certificates under an analytical matrix argument, using interval arithmetic for its numerical inequalities. They concern irreducible gapped exchange with a clamped parent. They imply no finite accuracy guarantee after opening a light cut.

## From Pick positivity to a constrained moment problem

For $C(s)=\sum_j v_jv_j^t t_j/(t_j-s)$ the divided-difference block between $s_i$ and $\bar s_k$ is a sum of outer products of $\sqrt{t_j} v_j/(t_j-s_i)$ with their adjoints at k. Real confluent entries use the derivative. This is the positive Pick kernel. [Lean](Returns.lean) verifies the real scalar divided difference and the arbitrary finite quadratic form including mixed source labels. Real derivative blocks require data or completion. Positivity of an unconstrained Pick matrix alone would miss the mass support and the extra qubit functional.

Use $y=(t-4)/(t+4)\in[a,b]=[3/5,15/17]$, $dM$ the matrix weights, $g(y)=\sqrt{1-y^2}/4$, and $g_c$ its endpoint chord. The fixed moments are $B=\int dM$, $A=2C(-4)-B=\int y\,dM$ and $\delta=\int(g-g_c)dM_{00}$. The last comes from $-\log V/4$ minus the chord reading. The synthetic ideal V here is computed before decimal display rounding. The target is $Y=C(4)=\int(1+1/y)dM/2$. The [earlier complete moment construction](../LAW-0358/comp.md) gives
$$
 L=(B+BA^{-1}B)/2,\qquad U=(B+((a+b)B-A)/(ab))/2,\qquad
 0\preceq E=U-Y\preceq W=U-L.
$$
All inverses below are positive definite for these data. Atomwise $E=\int h\,dM$ with $h=(y-a)(b-y)/(2aby)$. The branching slope is $Y_{02}/Y_{01}$. Both entries are positive even at the crude bound $U_{0i}-\sqrt{W_{00}W_{ii}}$. Its conversion to a fraction is monotone, $B_{\rm mix}=\tau r^2/(1+\tau r^2)$ with $\tau=2p_{LH}/p_{LL}$ at mass 2. Use the stated decimal charged masses and the unrounded 0358 source matrices.

## A matrix lower bound with equality witnesses

Put $N=bB-A$, $K=2bN^{-1}$ and normalize $(b-y)dM$ by congruence with $N^{-1/2}$. This new positive matrix measure sums to identity. Its mean of $1/y$ is $X=I/a-2b N^{-1/2} E N^{-1/2}$. Define
$$
 H(x)=\frac{g(1/x)-g(b)}{b-1/x}
 =\frac14\int_{-1}^1 \frac{b+1/(x-u)}{1-ub}
                  \frac{\sqrt{1-u^2}}{\pi}\,du .
$$
For example integrate $y^2/(1-uy)$ against this semicircle weight to obtain $1-\sqrt{1-y^2}$, then take the divided difference. Compression of the inverse of a positive matrix dominates the inverse of its compression by the Schur complement. Equivalently average the positive blocks with diagonal entries $x-u,1/(x-u)$ and off-diagonal 1 against the normalized measure. It follows that
$$
 \delta\ge\phi(E)= e^t N^{1/2}[H(X)-H(I/a)]N^{1/2}e,\qquad e=e_0 .
$$
This convex, order-increasing scalar function retains the full calibration matrix. Those properties follow termwise from the inverse and $X$ decreasing with E. The extremum calculation requires this inequality only, so sufficiency for all possible $\delta$ is unnecessary.

For $E=qq^t$ put $t=q^tKq$, $y_*=1/(1/a-t)$ and
$$
 \rho(t)=\frac{g(y_*)-g_c(y_*)}{h(y_*)}
 =\frac{2ab(1/16+g_c'^2)y_*}{g(y_*)+g_c(y_*)}.
$$
Then $\phi(qq^t)=q_0^2\rho(t)$. An explicit realizing spectrum is
$$
 M_* = qq^t/h(y_*),\quad M_a=(N-(b-y_*)M_*)/(b-a),\quad M_b=B-M_a-M_*.
$$
Indeed $(b-y_*)/h=2b/t$, so $M_a$ is positive semidefinite by Cauchy–Schwarz. For $P=A-aB$, direct multiplication and $q^tW^{-1}q ≤ 1$ give
$$
 W^{-1}=\frac{2ab}{b-a}(bN^{-1}+aP^{-1}),\qquad
 2a q^tP^{-1}q\le 1/a-1/b-t .
$$
This is precisely the condition for $M_b\succeq0$ since $(y_*-a)/h=2a/(1/y_*-1/b)$. The matching of B,A,Y and the qubit follows by substitution. Factor each weight into rank-one columns for ordinary scalar mediators. The endpoint masses are 4 and 8 and the interior mass is about 5.30839 or 5.36965. No dark relic follows from these auxiliary poles.

## Global exclusion, including many interior directions

For sign $\sigma=\pm1$ and test ratio r let $w=\sigma(r e_1-e_2)$ and $J=(ew^t+we^t)/2$. We want to bound $\sigma(Y_{02}-rY_{01})=\sigma(U_{02}-rU_{01})+\mathrm{tr}(JE)$. At the trial matrix $Q=qq^t$ set $j=q_0 Kq$, $d=(\rho(t)-\rho(0))/t$. The gradient is
$$
 G=\rho(0)ee^t+d(ej^t+je^t)+\frac{\rho'(t)-d}{t}jj^t.
$$
To see this, expand $\phi(E)=e^t E\rho(KE)e$ by the resolvent integral. Differentiating each product at Q leaves either no Q, Q on one side of the differentiated factor, or Q on both sides. Their coefficients are the three displayed divided differences. The series converges for $t<1/a-1$, which includes both witnesses. Equivalently differentiate the integral with the rank-one inverse formula. In particular $G\succeq0$.

For $\lambda>0$, $J-\lambda G$ has at most one positive eigenvalue by inertia. If $\mu W^{-1}-J+\lambda G\succ0$ with $\mu>0$, the sum of positive eigenvalues after congruence by $W^{1/2}$ is at most $\mu$. Therefore **every** feasible measure, of arbitrary rank, satisfies
$$
 \sigma(Y_{02}-rY_{01})\le
 \sigma(U_{02}-rU_{01})+\mu+\lambda(\delta-\phi(Q)+\mathrm{tr}(GQ)).
$$
Both recorded upper bounds are strictly negative. This excludes an endpoint outside each bracket. A rank-one optimum was a search strategy only. It was never imposed on rivals.

[Search](sharp.py) uses constrained optimization and stationary equations. An early optimization step sampled an invalid square root outside the feasible set. The search now uses a finite penalty extension there. The verifier is separate. It constructs the exact synthetic constants in 256-bit Arb balls, checks the two definite matrix tests by leading minors and uses a small pull toward $We/W_{00}$ followed by scalar bisection to ensure exact attainable visibility by continuity. The formula above reconstructs the weights from this adjusted q. The endpoints are bracketed to under $7\times10^{-9}$ each. [Z3](gates.py) checks the rounded interior scalar equation and the elementary single-mass benchmark independently. The matrix certificate uses Arb. Neither solver verifies the entire analytical proof.
