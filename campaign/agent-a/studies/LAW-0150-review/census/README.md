# Rank-seven coverage on the invariant quotient

**VERIFIED (computer algebra, fixed 0111).** Every complex point of the stored cubic zero set with combined first-order charged rank at least seven belongs to 17-1, 21-1, 34-1 or 42-1. Its rank is exactly $(3,2,2)$. This test checks support directly, including intersections and specializations, without using the component table or assuming irreducibility. It uses the same torus weights as [the earlier census](https://github.com/prabhatg/no-time-physics/blob/d6afbff780e314cbe4c1a22db10099c6f2579c46/campaign/agent-a/studies/LAW-0147/charts.py). The invariant cubic and charged matrices are copied from [the chart archive](https://github.com/prabhatg/no-time-physics/tree/afb2b05b1b65e001d9275a62b1d7a29e5af14cee/campaign/agent-a/studies/LAW-0148/charts). The separate mixed-tangent LAW-0148 result has scope **ordinary series, this tangent, fixed 0111, classical**.

**VERIFIED.** Write $[i]$ for $u_i\ne0$ and $[i,j]$ for their disjunction. The charged matrices give
$$
Q=Q^c=[16,25]+[23,24],\qquad
L\le2+[13][17]+[19][22]+[24,25].
$$
In particular the seemingly possible $(5,1,1)$ requires a test too. Bits low to high are $(16,23,17,22,24,25)$. Allowing 13 and 19 to be nonzero leaves 39 of 64 supports. Z3 checks that the only ones left after the exclusions below are $17,21,34,42$. Omitting any one exclusion admits an extra Boolean support. Such a Boolean model makes no claim to solve the polynomial equations.

**VERIFIED (CAS output).** Reconstruct $W=u\cdot p/4$, check $\partial W=p$, then change the pairs $(3,5),(9,11)$ to sums and differences. All monomials have weight $(4,0,0)$ under the three integer weights in [census.py](census.py). Thus the critical set is torus invariant. Differentiate before setting any variables. In each row the nonzero weights are independent, so complex torus scaling sets those variables to one. Roots exist over $\mathbb C$ and uniqueness is unnecessary. The factor exchange preserves the cubic equations and rank bounds. Each row also excludes its exchange.

| Nonzero indices | Zero indices | All other variables | msolve basis |
|---|---|---|---|
|16,23|24,25|free|1|
|24,16,23|25|free|1|
|24,16,22|25|free|1|
|24,25,17|16,23|free|1|
|24,25|16,23,17,22|free|1|
|17,22,24|16,25|free|1|
|24,25,16|none|free|1|

**VERIFIED.** On 17 or 21, write $x=u_{16}$, $y=u_{24}$ and $q=u_{21}$. Here $xy\ne0$ and $u_{22}=u_{23}=u_{25}=0$. Eight linear pivots recover the chart. The last residual at $q=0$ is $-2x^2y$, so no exceptional point is lost by inverting $q$. All remaining equations vanish identically. The pivots give $u_{13}=0$, hence $L\le3$. Exchange gives 34 and 42. Four rational witnesses attain the bound at cubic order.

**CONDITIONAL (ramification).** In the fixed reduced equations after normal elimination, put $m=\operatorname{ord}(t)$, $h=\operatorname{ord}(H)$ and $s=\operatorname{ord}(S)$. The $S$ row has unit multiples of $H^2,tS$ plus $(tH,t^2)$. The $H$ row has a unit multiple of $HS$ plus $(tS,tH,t^2)$. For $h<m$ cancellation demands $2h=m+s$. Then $h+s$ strictly precedes all three errors, impossible. Thus $H,S=O(t)$. If either variable vanishes identically the first row alone gives the same bound. [Orders.lean](Orders.lean) verifies the finite valuation inequalities. Z3 allows $h<m$ if the second row is discarded. This handles a possible fractional correction in these two coordinates. Extending the exclusion to arcs uses the additional normal elimination and projected row identities supplied separately.

**UNRESOLVED by this test.** The first-order moving-shape problem may change the leading cubic equations. Higher-order charged masses can also raise the finite mass rank. These support tests alone do not classify either case or physical vacua.

## Replay

**VERIFIED.** Run `bash replay.sh full` with Python 3.12, SymPy 1.14, z3-solver 4.15.4, Lean 4.19 and msolve 0.7.5 on PATH. Run `bash replay.sh` without msolve for the stored-output check. [unit.log](unit.log) binds each generated characteristic-zero input by SHA-256 to the corresponding basis output. The full check trusts msolve's characteristic-zero calculation, including modular algorithms. The stored check verifies the input hashes and reported outputs only. Neither is a kernel-checked Nullstellensatz certificate.
