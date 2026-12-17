# A discrete error floor and a causal way to remove it in one coefficient

[Study](README.md) · [Design](tail.md) · [Simulator](tail.py) · [Fixed-tip scores](tail.log) · [Extension](thin.md) · [Charged scores](thin.log)

## One obstruction survives increasing density

Work in 3+1 with a flat connection, fixed timelike tips and n uniform interior events. Denote the link matrix by L, $c=1/(2\pi\sqrt 6)$ and the direct term by $A=c\sqrt\rho L$. At zero mass squared the derivative of $A(I+m^2A/\rho)^{-1}$ with respect to mass squared between these tips is
$$
 -(A^2)_{ij}/\rho=-H/(24\pi^2),\qquad H=(L^2)_{ij}.
$$
H counts elements that are both minimal and maximal in the open interval. The smooth continuum derivative is $-1/(8\pi)$ from the leading Bessel term. The required count is $a=3\pi$.

For **any** integer H, $(H-9)(H-10)\ge0$. Thus
$$
 E[(H-a)^2]\ge (19-2a)(E H-a)+(a-9)(10-a).
$$
An asymptotically unbiased sequence therefore has limiting inferior relative RMS at least **.05244784**. This rules out 5% accuracy per pair in this particular asymptotic coefficient. It does not bound the error of an average over many pairs or fields. The full finite-mass kernel has additional terms which need separate tests.

For the mean, rescale the tip duration to one. Use radial null coordinates $u=t-r,\ v=t+r$. The uniform probability measure on $0<u<v<1$ is $12(v-u)^2du\,dv$. A point excludes the two subintervals of volume fractions $(uv)^2$ and $[(1-u)(1-v)]^2$. Write their sum Q. A point retained independently with probability p is isolated in the retained interval with first moment summed over candidates
$$
 \mu(n,p)=12np\int (v-u)^2(1-pQ)^{n-1}du\,dv .
$$
Put $x=\sqrt{np}\,u,\ y=\sqrt{np}\,(1-v)$. As $np\to\infty$ the integrand including the Jacobian tends to $12e^{-x^2-y^2}$ in the first quadrant. Indeed $Q\ge[u^2+(1-v)^2]/8$ since the smaller of u and 1−v is at most one half. For $n\ge2$ the transformed integrand is bounded by $12e^{-(x^2+y^2)/16}$. Dominated convergence gives **3π**. The proof holds at p=1 and along thinning sequences.

## A consistency result for a smoothed causal response

Independently retain every interior event with probability p, keep both endpoints, and use density $p\rho$ in the retained physics. Average over the retention decisions **conditional on the original order**. For the derivative, this replaces H by
$$
 \widehat H=\sum_j p(1-p)^{h_{ij}+h_{jk}},
$$
where i,k are the tips and $h_{ab}$ counts the open interval. The two exponent sets are disjoint. The estimate need not be an integer.

**Claim.** For independent uniform positions, $p\to0$ and $np\to\infty$, $\widehat H\to3\pi$ in mean square.

1. Let F count the isolated retained points. Its mean is μ. To count two retained isolates the rest must avoid the union of their two excluded regions. This union has fraction at least $(Q_1+Q_2)/2$. Dropping the requirement that the two marks be incomparable only increases the bound. The probability for each other mark is at most $(1-pQ_1/2)(1-pQ_2/2)$. Thus $E[F(F-1)]\le4n\,\mu(n-1,p/2)^2/(n-1)$. The second moment is uniformly bounded in the stated limit.
2. Let $Z=\widehat H-EF$ depend only on the original independent positions. Reveal the mask and the retained coordinates as Y. Expand Z in orthogonal components indexed by nonempty subsets S of input points, each having zero conditional mean in each of its arguments. One construction applies the product of the operators $I-E_i$ for indices in S and $E_i$ on the complement, where $E_i$ integrates coordinate i. The projections commute by independence. A component survives conditioning on Y exactly when all its arguments are retained. Hence $E|E[Z|Y]|^2=\sum_{S\ne\varnothing}p^{|S|}\|Z_S\|^2\le pE|Z|^2$.
3. F is measurable in Y and $\widehat H=E[F\mid\text{all original positions}]$. Therefore $E Z^2=E[(F-EF)E[Z|Y]]$. Cauchy–Schwarz gives $\operatorname{Var}\widehat H\le p\operatorname{Var}F$. The variance vanishes and the mean limit is 3π.

This proof uses sampling independence and the **flat** observable. A path phase computed using deleted points generally makes the response depend on more than Y. No analogous convergence claim is made for such a connection, a fluctuating geometry or every term of the mass expansion.

## Averaging the full retarded series without sampling masks

Assign a covariant transport X on every comparable pair before averaging. Here X is the normalized sum over original saturated paths. Use that value on a newly exposed link. For a chain with j interior stops, retention contributes $p^j$ and the mass factors $(p\rho)^{-j}$. The powers cancel. The open intervals between successive stops are disjoint. Each hop therefore contributes a separate absence factor. The conditional mean is **exactly**
$$
 B_p(I+m^2B_p/\rho)^{-1},\qquad
 (B_p)_{ik}=c\sqrt{p\rho}\,R_{ik}X_{ik}(1-p)^{h_{ik}} .
$$
[Enumeration](thin.py) agrees on all 256 masks taken together at p=.37. The weighted sum is −.0061503815−.000361147i. Spacelike entries vanish, and each original cover is nonzero for positive p. Hence the [rank obstruction](rank.md) still applies. Transport on a newly exposed link is a prescription, not a unique inference.

## Tests and limits

With 128 fresh fixed-tip histories per n, the unthinned mean goes from 8.320±.315 at 128 to 9.305±.277 at 32768. The respective quadratures give 8.432 and 9.366. At 32768 relative RMS is **33.20%**. At 2048 the raw 34.32% falls to 16.27% for p=.25 and 12.69% for $p=n^{-1/3}$. The compiled extrema scan compares only earlier minima and later maxima, which suffices by transitivity. Through n=2048 it is checked against all exact pair relations computed numerically. Higher n use only the raw extrema scan and quadrature. The two quadrature orders 160 and 240 agree within $10^{-7}$.

The full **charged** test goes the other way. At N=512 the low/high rapidity RMS rises from 63.20/98.58% to 82.67/101.79% for p=.125. Conditioning reduces the effective sampling density and worsens finite-density bias here. This disagreement prevents promoting a consistency proof for one coefficient to a working charged theory.

[Lean](Hops.lean) and [Z3](checks.py) verify the integer inequality, cleared identities, finite powers, summation or variance implications and domination reduction. The integral limit and orthogonal decomposition are analytical. No solver inferred the sampling distribution.
