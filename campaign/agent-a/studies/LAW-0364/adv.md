# Which flat measurements determine the finite Einstein coefficient?

[Independent design](advplan.md) · [Exact construction and interval calculation](adv.py) · [Output](adv.log)

**The normalized spinor filter and mode count alone allow either sign.** Even a finite set of exact vector readings can be identical at opposite signs. A second calculation below challenges the alternative marginal log determinant. Both challenges use the stipulated spin and ghost weights. A specific order dynamics could impose additional relations that eliminate the ambiguity.

## Stronger challenge for the normalized filter rule

This extension was developed **after** reading the primary [protocol](protocol.md). It concerns the heat filters themselves. The marginal log determinant challenge below is a different prescription.

### Same one-factor laws, either sign

Write $J(u)^2=E[e^{-uX}]$. Thus X is the sum of two independent copies of the [0361 mixing variable](../LAW-0361/gravity.md). X has a continuous strictly positive density on every compact subinterval of the positive ray. Indeed the single factor is a ratio of independent positive square-root exponential and gamma variables with smooth positive densities, and convolution preserves strict positivity. It has density of order t near zero by the change of variables $Y=4Ut$, so the sum has density of order $t^3$. Set
$$
 A=E[X^{-1}],\qquad B=E[X^{-2}],\qquad K=16\pi^2.
$$
Both are finite. Normalize the one-pair filter by $b_f=\sqrt{B/K}$. Then $\int u f_f(u)du=K$ and $M_f=\sqrt K A/\sqrt B$ by nonnegative integration. Make a vector from two pair resolutions X,Y **with the same marginal law**, leaving their dependence open. Use $W=(X+Y)/2$ and $f_v(u)=E[e^{-b_v u W}]$ with $b_v=\sqrt{E[W^{-2}]/K}$. The factor two is absorbed in the argument. Independent X,Y give precisely the primary four-factor model after normalization. Taking Y=X gives zero signed coefficient.

Now resample Y independently from the conditional X law inside $[a,2a]$ when X lands there, and leave Y=X otherwise. This coupling has unchanged marginals. Let $D=A-E[1/W]$, $E_2=B-E[1/W^2]$. Both are strictly positive by strict convexity. For each unequal pair the ratio of the two Jensen losses is
$$
 \frac{(x^{-2}+y^{-2})/2-W^{-2}}{(x^{-1}+y^{-1})/2-W^{-1}}
 =\frac1x+\frac1y+\frac2{x+y}.
$$
Thus $3/(2a)\le E_2/D\le3/a$ by averaging with the first losses as weights. Squaring positive moments gives
$$
 M_v<M_f\quad\Longleftrightarrow\quad
 E_2/D < (B/A)(2-D/A).
$$
Taking $a=4A/B$ yields $M_v<M_f$ and positive stiffness. Taking $a=A/(2B)$ yields $M_v>M_f$ and negative stiffness. Each rival uses the **same J** without adjusting the one-factor amplitude. For either shuffle, mixing with the diagonal coupling scales both losses by its mixing probability. Use a common nonzero $E_2$ smaller than the two unmixed losses. Both signs persist, now with the **same vector argument scale** and the same vector slope at zero. The joint rule costs the choice of coupling. The independence hypothesis cannot be inferred from the marginals. No claim is made that independent Markov increments or Lorentzian spin transport realize these alternative joint laws.

### Finite sampling of both profiles still leaves the sign free

In this mathematical class one can impose arbitrarily many, but finitely many, common positive-axis measurements of $f_v$ and its derivatives. Mix the preceding equal-$E_2$ rivals until $M_v=M_f$. This works because the raw inverse first moment is linear in the joint law and the normalization stays fixed. On an interior square of either shuffled interval the resulting joint distribution has a density component bounded below by a positive number. Preserve any singular diagonal part.

On a smaller square take a nonnegative smooth symmetric bump χ supported inside, positive on an open set, and put $w=(x+y)/2$. For a smooth symmetric h with support there, perturb the joint density by $\pm\delta\partial_x\partial_y h$. Both marginals are unchanged by integration. Small enough δ preserves positivity. Integrating by parts twice shows that the variation in the mean of $\phi(W)$ is
$$
 \pm\frac\delta4\int h(x,y)\phi''(w)\,dx\,dy.
$$
Take h to be χ times the residual of $w^{-3}$ after its orthogonal projection with weight χ onto the span of $w^{-4}$ and the second w-derivatives of the desired anchor functions $w^j e^{-b_v u_i w}$. The residual is nonzero. Otherwise analytic continuation on the positive ray would express a third-order pole as a fourth-order pole plus functions regular at zero. Consequently the inverse second moment stays fixed, which validates using the same $b_v$ in all anchors, while the inverse first moment moves strictly in opposite directions by the squared norm of that residual times $\delta/2$. The curves differ somewhere by their distinct integrals.

This is an existence theorem for ambiguous common calibration data. It does **not** say any given data, for instance the complete independent J⁴ curve, have opposite-sign extensions. Requiring the full distribution of W or a microscopic law for the coupling could rule the attack out. The joint density is an extra functional input. The theorem uses a calibrated Euclidean spectral measure, with no physical time or length generated by the latent variables.

### Finite illustration of the shuffle

[Exact fractions and Arb](adv.py) check a separate four-point law, uniform on 1, 2, 16 and 32. Use the identity permutation except for a possible exchange within one pair. Swap 1 and 2 with probability 1/512, or in the rival swap 16 and 32 with probability 1/2. Both have $A=51/128$, $B=1285/4096$ and raw vector second inverse moment 23117/73728. They agree on the complete fermion filter, both marginal laws, vector scale, vector normalization and vector slope at zero. They do not use the primary J law.

|Exchanged pair|Enclosed $48(M_f-M_v)$|Vector reading at $u=1$|
|---|---:|---:|
|1 and 2|[−.0329676332,−.0329676330]|.65041047|
|16 and 32|[1.2819896589,1.2819896591]|.64490113|

A reading of the normalized vector filter at 1 with absolute error below .00275 separates **these** two cases. The finite-anchor construction above is a stronger rival to this test.

## A finite difference of divergent integrals

Use the [0361 prescription](../LAW-0361/gravity.md) in four dimensions with contact set to one, dimensionless squared Euclidean momentum z, and scalar profiles $G_i=1/F_i$ of the squared kinetic operators. Take 48 Weyl fermions and twelve gauge vectors with matched ghosts. At scalar coupling $1/6$ and a common upper integration limit, the signed coefficient is
$$
 B=48\int_0^\infty\log\frac{G_f(z)}{G_v(z)}\,dz .
$$
The convention is that B positive gives positive Einstein stiffness. Each profile below is a constant plus a Stieltjes transform of a nonnegative discrete measure. A massless pole and positive contact force each **individual** log moment to diverge. Only the combined subtraction can be finite. If $G_i=1+b_i/z+O(z^{-2})$, the divergent part of B at upper limit Z is $48(b_f-b_v)\log Z$. Identifying the common ultraviolet coefficient is an extra constraint. Different relative upper limits can shift even the common-coefficient finite part by $48b\log(Z_f/Z_v)$ in the limit. Use the same cutoff throughout this test.

This calculation treats the positive scalar functions in the spectral ansatz as given. It does not construct a positive spinor or vector Hilbert space, enforce a gauge Ward identity or count the determinants of microscopic auxiliaries. The [0361 auxiliary-field attack](../LAW-0361/gravity.md#a-measure-counterexample-to-the-cancellation) applies even if the entire flat Gaussian response is known. The statistical weight for the volume term differs from the Einstein weight. Cancellation of B's divergence says nothing by itself about the volume term.

## A general family of ambiguous calibrations

Let $x_1,\dots,x_n$ be distinct positive calibration points. Choose $J=2n+5$ distinct positive squared masses $t_j$. Put
$$
 G_0(z)=1+\frac1z+\sum_{j=1}^J\frac{r_j}{z+t_j},\qquad
 D(z)=\kappa\,\frac{z^2\prod_{i=1}^n(z-x_i)^2}{\prod_{j=1}^J(z+t_j)}
     =\sum_{j=1}^J\frac{d_j}{z+t_j},\quad \kappa>0 .
$$
The $d_j$ are obtained by evaluating the numerator at $-t_j$ and dividing by $\prod_{k\ne j}(t_k-t_j)$. Choose any strictly positive $r_j$ and any nonzero $|\lambda|<\min_j r_j/|d_j|$. Compare $G_v=G_0$ with $G_f=G_0+\lambda D$. Both signs of λ give strictly positive residues on **the same masses**. The two profiles share

* contact, massless residue, regular part and slope at the origin,
* value and slope at every $x_i$,
* heavy spectral mass and first squared-mass moment, since $D=O(z^{-3})$ implies $\sum d_j=\sum t_jd_j=0$.

Every positive z away from the anchors has $D(z)>0$. Thus the integrand has exactly the sign of λ there. It is integrable at both endpoints. The size of the coefficient increases strictly with λ by positivity of $D/G_f$. Taking λ=0 gives precisely zero. Pointwise ordering supplies the sign without any numerical integration.

The same direction also works for a larger fixed spectrum by leaving other residues alone. One can impose more high-frequency coefficients by adding more poles to the denominator. The claim is about calibrations with an interior feasible spectrum and enough independently adjustable residues. It does not assert nonuniqueness at an extremal dataset such as a pure contact plus a single massless pole with no additional positive residue.

**A sharp calibration budget for fixed poles.** Given the positions and common first two ultraviolet coefficients, any difference of two profiles has numerator degree at most $J-3$ over the common massive denominator. The regular-part constraints at zero and the n anchors require a factor of degree $2n+2$. Hence for $J\le2n+4$ there is no nonzero difference. For $J=2n+5$ there is exactly one direction. A single additional value away from all anchors fixes it. This is an application of rational interpolation. [Multipoint approximation of Stieltjes functions](https://arxiv.org/pdf/1311.3229#page=7) and [0362's separate stress-cut interpolation](../LAW-0362/disp.md) are precedents. No priority claim is made.

## Explicit test with equal resources

Set $x_i=1/8,1/2,2$, $t_j=2^{j-1}$ for $j=1,\dots,11$. Normalize $\sum|d_j|=1$ and set $r_j=|d_j|$. The common total spectral weight is two including the unit massless pole. The heavy first moment is about 338.5143 in the stipulated units. The two sign rivals have the same number of adjustable parameters.

|λ|Enclosed B|Relative change of $G_f$ at 64|
|---:|---:|---:|
|−1/2|[−.3235119937,−.3235119935]|−3.314731 ppm|
|0|0|0|
|1/4|[.1617554328,.1617554330]|+1.657365 ppm|
|1/2|[.3235104899,.3235104901]|+3.314731 ppm|

The two extremes are distinguishable by a reading of $G_f/G_v$ at 64 with absolute error below $3.31\times10^{-6}$ in that ratio. A calibration which knows every heavy residue also distinguishes them. A finite resolution may miss an arbitrarily small λ.

**Attack on that additional reading.** In a second class allow thirteen heavy poles by continuing the same progression, and include 64 among the anchors. This changes the reference data relative to the eleven-pole example. Within the thirteen-pole class, hold its reference fixed. Removing the factor $(z-64)^2$ and rescaling produces a direction which changes the reading at 64 by ±.0222 ppm while preserving the other anchors. Keeping the factor gives a second direction that evades the new reading and its slope at that same reference. The latter gives B in [−.2597112494,−.2597112492] or [.2597110183,.2597110185]. Measuring at 512 separates these two specific profiles by about 2.53 ppm. Allowing yet another pole pair repeats the ambiguity. The [log](adv.log) records both tests. The shared-reference extension was exploratory.

## Certification and moving thresholds

For each profile write $G(z)=\prod_j(z+u_j)/\prod_j(z+t_j)$, including $t_0=0$. The function $G(-u)$ increases strictly between successive poles, diverging at their endpoints with opposite signs. There is one further root above the largest pole and no later root because the function increases towards 1. The upper bracket $t_{\max}+\sum r$ includes that last root, with the massless residue included in the sum. Thus the product has only real negative zeros, with one in each gap and one beyond. No unstable off-axis poles arise in this rational ansatz.

The sum of the u's equals the sum of the t's plus total spectral weight. It is identical across the pair. Integrating the finite log ratio by elementary antiderivatives gives
$$
 B=48\left(\sum_j u_{v,j}\log u_{v,j}-\sum_j u_{f,j}\log u_{f,j}\right).
$$
[Code](adv.py) checks all cancellations by rational arithmetic, bisects each root 170 times over rational endpoints and propagates the brackets through 260-bit Arb logarithms. A direct floating-point quadrature of the log ratio agrees within $10^{-8}$. It uses the same spectral inputs and a different integration method.

For independent lower limits $0\le m_i^2 L^2\le X$ in the marginal heat prescription, each missing integral lies between zero and $X[1+\log(1+2/X)]$ by $G_i(z)\le1+2/z$. The two groups have equal absolute weight 48 and are subtracted, so the absolute shift in B is at most $48X[1+\log(1+2/X)]$. At $X=10^{-6}$ this is below .000745. All displayed nonzero signs survive. Exact cancellation at λ=0 is fragile. In particular, for a strictly common profile and massless vectors, moving even one fermion threshold up shifts B **negative**. Arbitrary vector masses may also require extra longitudinal fields and changed ghost bookkeeping. The bound assumes the original weights stay valid.

The fixed poles, residues, Euclidean momentum unit, spin completions and common regularization are supplied inputs. This calculation derives neither the spectrum nor the density. It uses externally calibrated momentum and mass scales, with no new duration or length estimator. A fundamental metric with identical records remains admissible.
