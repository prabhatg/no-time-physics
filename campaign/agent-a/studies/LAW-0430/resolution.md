# How efficiently can permanent records distinguish spacelike pairs?

Here we deliberately grant a 3+1 flat chart and its cone. This is a test of **encoding** that cone. It cannot count as a derivation of the chart. These results concern a second error, distinct from the [wrong genealogy even at infinite resolution](history.md).

## Budget and readout

At $P=(T,x)$ let $F_i(P)\ge0$ be measurable registers on a fixed space with σ-finite measure μ. Require $\int F_i(P)d\mu=T$ and pointwise nondecrease under every future causal displacement within the chart. Allow nonlinear registers, redundant records and arbitrary common labels. Work on the open forward cone or on charts containing the balls and translations used below. At a differentiable point the unit-speed inequalities in all directions imply

$$
m_i=\partial_T F_i\ \ge\ \|\nabla_x F_i\|,\qquad \int m_i\,d\mu=1.
$$

For an additive decoder $Y=\int v_i F_i\,d\mu$ in which one unit of any primitive record can move the output by at most one unit, $\|v_i\|\le1$, the divergence satisfies $\nabla\cdot Y\le1$. An isotropic response $Y=\eta x$ therefore has $\eta\le1/d$. Equality occurs for uniform unit n with $F_n=T+n\cdot x$ and $v_n=n$. The coordinates are still exactly recoverable by multiplying by d. That decoder permits an isolated primitive append to move the estimate by d. Coordinated encodings, gain, nonlinear inference or changing the primitive budget matter here. This bound is not a fundamental speed limit.

## A sharp worst-case bound

For a spacelike displacement $h=(t,rn)$ with $0\le t<r$ define

$$
L(P,h)=\int [F_i(P)-F_i(P+h)]_+\,d\mu,\qquad L_*=\frac{(r-t)^2}{4r}.
$$

L is the mass that witnesses failure of forward inclusion. **For every admissible encoding in three spatial dimensions the infimum of L over positions and directions is at most $L_*$ on arbitrarily large charts. The uniform affine encoding attains equality everywhere.**

1. For smooth registers integrate along the segment. Subadditivity of the positive part bounds L by the integral over $0\le s\le1$ and i of $[-t m_i-rn\cdot\nabla F_i]_+$ evaluated at $P+sh$.
2. Average the starting x over a ball of radius R at fixed T, and n uniformly on the unit sphere. At fixed n and s translate x to the evaluation point. Enlarge its integration domain to the ball of radius $R+r$ about the original center, using positivity. Assume that ball and the entire time slab are interior. Now the integration region is independent of n. This step is essential because the gradient seen on a segment can be correlated with its direction.
3. At each evaluation point put $b=\|\nabla F_i\|/m_i\le1$ when $m_i>0$ and $q=t/r$. The angular average is zero for $m_i=0$ or $b\le q$. Otherwise integrating a uniform directional cosine gives $r m_i(b-q)^2/(4b)\le m_i L_*$. The difference after clearing denominators has sign $(1-b)(b-q^2)\ge0$.
4. Integrating i and s bounds the mean by $(1+r/R)^3 L_*$. Taking R arbitrarily large proves the infimum statement. The start time may move out with R. No assertion about one privileged observer at a fixed point is needed.
5. For nonsmooth registers convolve in spacetime with a smooth, positive, centered unit kernel of bounded support, inside a slightly larger chart. This preserves monotonicity and total mass. Local integrability and differentiation under μ for the convolution follow from the mass condition and bounded kernel derivatives. Nearby profiles obey $\|F(P)-F(Q)\|_1\le |T_P-T_Q|+\|x_P-x_Q\|$ by comparison with a common future at the spatial midpoint and time $\max(T_P,T_Q)+\|x_P-x_Q\|/2$. Use sufficiently small neighborhoods. Thus the smoothed profiles converge locally in the register norm, and the same bound passes to L. Smoothing also preserves an affine decoded Y in the previous argument.
6. For $F_i=T+i\cdot x$ and i uniform on the unit sphere, integrate $[-t-ri\cdot n]_+$ directly to get $L_*$ at every placement. The opposite difference has mass $t+L_*$. The symmetric difference is $(r^2+t^2)/(2r)$, giving a second distance readout.

## Consequences for finite records

Generate one common Poisson process of thresholds $(i,z)$ with intensity $\rho\,d\mu\,dz$, $z>0$. The record at P contains precisely those with $z\le F_i(P)$. Inside one trial the same thresholds serve both events. The number of reverse witnesses is Poisson with mean $\rho L$. Thus the smallest achievable **worst-case** probability of apparent forward inclusion, counting ties, is $\exp(-\rho L_*)$ on an unbounded forward cone. This optimality applies to common Poisson sampling and the stated linear mass law.

Even drop Poisson independence. Consider any shared random sets of identifiable records nested on causal pairs with expected size $\rho T$. Include their common random seed in the integration space, using indicator profiles and dividing the measure by ρ. This assumes measurable labels with a counting representation, for example a common enumeration per realization. The same bound applies to the expected reverse count divided by ρ. Markov then gives a worst-case inclusion probability at least $\max(0,1-\rho L_*)$. This weaker bound still tends to one under large boosts at fixed spacelike length. It does not require every observer to see the same error. A vacuous constant inclusion probability of one is possible.

Write $u=e^y\ge1$ for a boost factor. At fixed $\ell=\sqrt{r^2-t^2}$, take $r=\ell(u+1/u)/2$ and $t=\ell(u-1/u)/2$. Then

$$
L_*=\frac{\ell}{2u(u^2+1)},\qquad \rho\ell\ge 2u(u^2+1)\log(1/\epsilon)
$$

for worst-case Poisson error at most ε. The cubic growth in u is a **resolution cost**, with no assumed joule conversion. For general random sets replace the log in the necessary condition by $1-\epsilon$. On finite domains retain the ball factor and check that the displacement fits. Lorentz-invariant sampling of spacetime volume, changing the budget law, collective records and inference from additional information are outside this comparison.

|u|Mean missing witnesses at ρℓ = 16¹|Predicted inclusion|Observed synthetic inclusions / 40,000|Ties|Required ρℓ at 1%|
|---:|---:|---:|---:|---:|---:|
|1|4.0000|.018316|708|14|18.42|
|2|.8000|.449329|17,741|1|92.10|
|4|.1176|.889010|35,543|0|626.30|

¹ The count is the number of sampled records present at the first event and missing at the second. [Direct generator](marks.py) samples random levels and angles, never a Bernoulli draw with the predicted answer. [Full log](marks.log). Lean checks the angular and algebraic reductions. The measure argument and optimality proof require human review.
