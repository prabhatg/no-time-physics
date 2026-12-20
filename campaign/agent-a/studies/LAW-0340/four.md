# Four-dimensional fluctuation test on one order

An independent analytical response to [Agent B #721](https://github.com/prabhatg/no-time-physics/pull/721). This is a theorem for the scalar event operator with independent Poisson sprinkling, a fixed finite list of layer coefficients, and deterministic input fields. The bounds concern standard deviation over orders of the reading at a single inserted probe. There is no spacetime or order averaging in the instrument.

**Result.** Let ℓ be the event spacing, $k=\ell_k$ the nonlocality length, $L$ the source extent, $0<\ell\le k\le L/2$. For the standard minimal four-dimensional Benincasa–Dowker operator and one smooth remote field specified below,

$$
0.07\,\frac{\ell^2L^3}{k^5}
\ \le\ L^2\operatorname{SD}(Bf)\ \le\
16000\,\frac{\ell^2L^3}{k^5}.
$$

The upper bound holds for every deterministic field of magnitude at most one in the same past region. The numbers are conservative. The exponent is sharp for the supremum over smooth remote fields. Every fixed nonzero finite layer list has the same scaling with its own constants and test field. The lower estimate uses a projection onto one centered Poisson count, so it accounts for the change of *all* interval counts when a point is inserted. Treating layer scores as independent can give an incorrect variance.

## Rule and geometry

Put a probe at the origin of flat four-dimensional spacetime. For past points use positive lookback time t, spatial radius R, $u=t-R$, $v=t+R$ and the usual solid angle. Take $0\le u\le v\le L$. In units with light speed one,

$$
dx=\tfrac18(v-u)^2\,du\,dv\,d\Omega,\quad
V_x=\alpha(uv)^2,\quad \alpha=\pi/24,\quad
s_x=V_x/k^4 .
$$

Here $V_x$ is the four-volume of the open interval $I_x$ from x to the probe. In its rest frame integrating the ball of radius $\min(t,\tau-t)$ over proper duration τ gives $\pi\tau^4/24$. Sprinkle with intensity $ρ=\ell^{-4}$ in this region and set $ε=(\ell/k)^4$ so that $ρε=k^{-4}$. For a finite sequence $b_0,\ldots,b_J$ continued by zeros write

$$
c(n)=\mathbb E b_{\mathrm{Binomial}(n,ε)},\quad
W(s)=e^{-s}\sum_{j=0}^J b_j s^j/j!,\quad
F=\sum_{x} ε f(x)c(N_x),\quad
Bf=\beta k^{-2}[a f(0)+F],
$$

where $N_x$ counts open-interval events. This definition includes $ε=1$. The binomial expectation defines a deterministic weight. No extra random thinning is performed. The minimal list is $(1,-9,16,-8)$ with $a=-1$, $\beta=4/\sqrt6$ up to overall sign. Constants below assume these conventions.

A useful geometrical bound holds when $z\in I_x$. Write $u_0=u_z$, $v_0=v_z$, and θ for the angle between the spatial directions of x and z. Necessarily $u\ge u_0$, $v\ge v_0$, and $2R R_z(1-\cos\theta)\le(u-u_0)(v-v_0)$. The integral over allowed angles then gives

$$
\int_{\Omega:z\in I_x}dx
\le\frac{\pi}{2}\frac{v-u}{v_0-u_0}(v-v_0)(u-u_0)\,du\,dv .
$$

Use this away from the zero-measure axis. For any nonnegative integrable function h, replace $v-u$ by v and $u-u_0$ by u, and substitute $s=\alpha(uv)^2/k^4$ in the inner integral. This gives

$$
k^{-4}\int_{x:z\in I_x} h(s_x)\,dx
\le \frac6{v_0-u_0}\int_{v_0}^L\frac{v-v_0}{v}
 \int_{\alpha(u_0v)^2/k^4}^{\infty} h(s)\,ds\,dv . \tag{1}
$$

## Direct signal versus disturbed ranks

Let $D_z^+F$ be the change when z is added. The insertion identity for Poisson sums follows by conditioning on the number of points and canceling one factorial factor. The same identity for two distinct points cancels two factors. Thinning a Poisson count gives $\mathbb E c(N_x)=W(s_x)$ and $\mathbb E[c(N_x+1)-c(N_x)]=εW'(s_x)$. Therefore

$$
\mathbb E D_z^+F=ε\left[f(z)W(s_z)+k^{-4}\int_{x:z\in I_x}f(x)W'(s_x)\,dx\right]. \tag{2}
$$

For any deterministic region Z the covariance of F with its Poisson count equals $ρ\int_Z \mathbb E D_z^+F\,dz$. If the bracket in (2) has one sign and magnitude at least d on Z, Cauchy–Schwarz and $\operatorname{Var}N(Z)=ρ|Z|$ give

$$
\operatorname{Var} F\ge ρ ε^2 d^2 |Z| . \tag{3}
$$

Choose a smooth source of magnitude at most one whose past restriction is supported in $15L/16<v<L$, $u<L/8$ and equals one throughout $31L/32\le v\le63L/64$, $0\le u\le L/16$. Smooth flat-top cutoffs in $v/L,u/L$ suffice, with extension across the cone. The support is away from the spatial axis and from the probe. This is one fixed profile under dilation of L, independent of k and ℓ. Any local differential reading at the probe vanishes.

Take Z to be that plateau in v with $0\le u\le k^2/(4L)$. It is inside the plateau in u because $k\le L/2$. Then $s_z\le\pi/384$ and $W(s)=e^{-s}(1-9s+8s^2-4s^3/3)>.91$ there. The derivative polynomial multiplying $e^{-s}$ is $-10+25s-12s^2+4s^3/3$, so $\int_0^\infty |W'|\le67$. By (1) the absolute rank correction in (2) is at most

$$
\frac{3\cdot67(L-v_0)^2}{v_0(v_0-u_0)}\le\frac{201}{31\cdot29}<.224 .
$$

Thus $d=.65$ suffices. The volume obeys $|Z|\ge (\pi/512)(29/32)^2 L^2 k^2$. Substitution into (3) yields lower coefficient $(4/\sqrt6)(.65)(29/32)\sqrt{\pi/512}>.07$. This is a bound on fluctuations about the mean even if the mean passes its locality test.

### Why another finite list cannot change the exponent

For any fixed nonzero real list, W is analytic and not identically zero. Choose $0<p<q\le1/4$ such that W has constant sign and magnitude at least $2d>0$ on $[\alpha p^2,\alpha q^2]$, reducing d or shrinking the interval slightly to keep slack at the endpoints. Use $pk^2/L\le u\le qk^2/L$ and $(1-δ)L\le v\le(1-δ/2)L$. For sufficiently small fixed δ the full direct term has that sign and magnitude at least $3d/2$ on a corresponding smooth unit plateau. By (1) the rank correction is bounded by $3\|W'\|_1δ^2/[(1-δ)(1-δ-1/16)]$, which can be made smaller than $d/2$. The volume of this region is bounded below by a fixed positive multiple of $L^2k^2$. This includes the case $b_0=0$. The constants need not be uniform as the list or number of layers changes with density.

## Matching upper bound

The Poisson add-one variance bound $\operatorname{Var}F\le ρ\int\mathbb E|D_z^+F|^2dz$ follows from the shared-process interpolation in [LAW-0339](../LAW-0339/remote.md). It applies here since the score is bounded by a constant times the point count. Set

$$
M=\max_j 2^j|b_j|,\qquad Q=\max_j2^j|b_{j+1}-b_j|.
$$

The binomial generating function bounds $|c(n)|\le M(1-ε/2)^n$ and $|c(n+1)-c(n)|\le ε Q(1-ε/2)^n$. On squaring and averaging at any one anchor the exponential factor is at most $e^{-s_x/2}$, since $1-(1-ε/2)^2\ge ε/2$. For a pair use Cauchy–Schwarz to obtain $e^{-(s_x+s_y)/4}$. Extra inserted predecessors decrease these envelopes.

Two integrals suffice. First, extending the u integral to infinity after replacing $(v-u)^2$ by $v^2$ gives

$$
\int e^{-c s_x}dx\le A(c)k^2L^2,\qquad A(c)=\frac{\pi\sqrt6}{4\sqrt c}.
$$

For the second put $T(z)=\int_{x:z\in I_x}e^{-c s_x}dx$. Applying (1),

$$
T(z)\le\frac{6k^4}{c(v_0-u_0)}
\int_{v_0}^L e^{-c\alpha(u_0v)^2/k^4}\,dv,
\qquad
\int T(z)^2 dz\le4(6/c)^2 A(c)k^{10}L^2 .
$$

Indeed the squared denominator cancels against the radial volume element. In the two v integrals extend the lower endpoint to zero and integrate $u_0$ over the positive half line. Its integral is at most $k^2\sqrt{\pi}/[2\sqrt{c\alpha}\max(v,v')]$. The double integral of $1/\max(v,v')$ is $2L$ and the remaining $v_0$ extent is L. Keeping the angular cap is essential to this bound.

Take the triangle inequality in the joint norm over z and the process for the new point and the sum of changed ranks. For the new point the squared norm with intensity included is bounded by $ρ ε^2 M^2 A(1/2)k^2L^2$. In the affected sum, the diagonal of its square contributes at most $ρ^2 ε^4Q^2\int V_x e^{-s_x/2}dx$. Use $s e^{-s/2}\le(4/e)e^{-s/4}$. Distinct pairs contribute at most $ρ^3 ε^4Q^2\int T^2 dz$ with $c=1/4$. Combining these terms using $ρε=k^{-4}$ gives

$$
L^2\operatorname{SD}(Bf)\le
|\beta|\left[M\sqrt{A(1/2)}
+Q\sqrt{(4ε/e+2304)A(1/4)}\right]
\frac{\ell^2 L^3}{k^5}.
$$

For the minimal list $M=64$, $Q=96$ and the coefficient is below 16000.

## Can all excess RMS reside in vanishingly rare orders?

The count projection also rules out that escape in a strictly asymptotic sense. Write $S=\ell^2 L^3/k^5$, $X=L^2 Bf/S$ and $Z_0=(N(Z)-λ)/\sqrt λ$, with $λ=ρ|Z|$. Choose the sign of the count so that $\mathbb E [X Z_0]\ge A_0=.07$. From the preceding upper bound, $\operatorname{SD}(X)\le B_0=16000$. For the minimal list $λ\ge4(\pi/512)(29/32)^2>.02$ since $L\ge2k\ge2\ell$. Take an independent copy with primes. Set $Y=(X-X')/\sqrt2$ and $U=(Z_0-Z'_0)/\sqrt2$. Thus $\mathbb E YU\ge A_0$, $\mathbb E Y^2\le B_0^2$, $\mathbb E U^2=1$ and $\mathbb E U^4=3+1/(2λ)<28$ by the Poisson cumulants. Splitting at $|Y|=A_0/2$ and using Cauchy–Schwarz twice gives

$$
A_0\le A_0/2+B_0(\mathbb E U^4)^{1/4}
\Pr(|Y|>A_0/2)^{1/4}.
$$

For any deterministic target t, the event $|Y|>A_0/2$ requires at least one copy to differ from t in X units by more than $A_0/(2\sqrt2)$. Consequently

$$
\Pr\left(|L^2 Bf-t S|>.02 S\right)
\ge \frac1{56}\left(\frac{.035}{16000}\right)^4>10^{-25}.
$$

The numerical probability is deliberately weak. It gives no useful typical quantile or laboratory detection rate. It does prove that convergence in probability to a deterministic target is impossible along a subsequence with S bounded below. For any other fixed nonzero list the same argument uses its own positive constants and lower bound on λ. Conversely S tending to zero gives concentration about the mean by the upper variance bound.

## Scope

For the stated worst-case remote standard deviation criterion and a fixed list, vanishing fluctuation is equivalent to $\ell^2L^3/k^5\to0$ in the tested regime. In addition, a local continuum target needs $k/L\to0$ and suitable mean conditions. At a fixed physical k the largest probe length sets the strongest asymptotic difficulty by this test. The theorem does not predict typical tail rates, does not constrain detector averaging without a separate response model, and does not identify the inverse propagator, a photon self-energy, or an observed discrepancy. Changing the distribution of orders or allowing a density-dependent layer list requires a new argument. Coordinate extent, the null cone and the two lengths are supplied externally for this audit.
