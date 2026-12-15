# Can the same smeared response improve the ruler?

**REFUTED in this test.** Smoothing the LAW-0173 thickness test worsens conditional RMS in all four samples. The network value gives 38.58% for T=10, d=4. **VERIFIED finite control.** A different spatial statistic gives 7.86% on those records while the count clock retains 1.42%. The gain requires a centered pair in a flat diamond and holds even without smearing.

## What is preserved

**CONDITIONAL.** Regenerate the [64 records](prior.dat) with the LAW-0173 generator and permutation convention (PCG64 173379, polarization/ruler/read.py). Supply four labels for the two test events and two time marks. The outer tips are distinguished by order alone. The evaluator keeps the actual T and d. At each size 16 preparations share their time marks and random background between d=2 and 4. The two separations are not independent samples. [Code](audit.py) checks all event and link counts, clock counts, original anchor counts and original estimates against the saved records.

**VERIFIED finite decoding.** Hypothesize access to signed linear response with normalized unit direct hop. For m interior points the oriented response is
$$b_m(e)=\sum_{j=0}^{\min(3,m)}w_j\binom mj e^j(1-e)^{m-j},\quad w=(1,-9,16,-8).$$
In its antisymmetric part the entry +1 identifies an oriented cover. For each tested e and every $1\le m\le1373$, the largest record size, $||b_m|-1|>.011$. This follows by integer evaluation for the reciprocal fractions and Arb arithmetic for the [post-score network value](extension.md). Hence the same binary cover matrix is decoded in every case. Its transitive closure on shuffled labels agrees exactly with the generated order. The physical observable must access this kernel with its sign, including a known normalization. A measured nonlinear gate sine, a propagator inverse or an unknown real covariance need not provide that information. No readout noise was added.

**VERIFIED counts.** Conditional mean survival in a fixed interval of m points is em. Dividing by e restores m, so the exact order clock $(24m/(\pi\rho))^{1/4}$ is unchanged at unit density. A single Bernoulli deletion instead adds variance $m(1-e)/e$ to the corrected count. We do not claim unchanged precision for that experiment.

## Anchor challenge and alternative

**CONDITIONAL.** For a common past anchor, the two intervals to the pair contain m and n points, with j in their intersection. Let $p_k=P(\mathrm{Bin}(k,e)\le1)$. Under a common thinning the probability of passing the thickness test is
$$
(1-e)^j p_{m-j} p_{n-j} + j e(1-e)^{m+n-j-1}
$$
when $j\ge1$, reducing to $p_mp_n$ when $j=0$. Use the analogous future expression. Score the weighted mean of full-count minimum enclosing durations, retaining every original anchor candidate as a potential voter. This is a ratio of expected votes, not the expected output of a freshly thinned order. The opposite-side minimum remains fixed. Positive soft weights allow thick and distant anchors that fail the original rule.

**VERIFIED correction.** [Original output](initial.log) and [network extension](independent.log) assumed independent thinning of the two intervals at each anchor. This gives 38.45% for the network on T=10,d=4. [Common-set correction](common.md) accounts for intersection j, giving 38.58%. All losses, all anchors and both versions appear in [data](raw.dat) and [scores](score.log).

**VERIFIED analytic alternative.** Normalize the radius of the outer diamond to one. Let $a=d/T$. The two marks at opposite equatorial positions ±a are both in the past of a point at time t with axial coordinate $r\ge0$ when the transverse radius squared is below $t^2-(r+a)^2$. Staying inside the outer diamond imposes the second cap $(1-t)^2-r^2$. Integrate the lesser cap over $r+a<t<1-r$, $0<r<(1-a)/2$. The switch occurs at $t=(1+2ar+a^2)/2$. Multiply by π and double twice for signs and past/future, then divide by the volume $2\pi/3$. The fraction is

$$F(a)=(1-a)^4(1+2a)/8,\qquad F'(a)=-(1-a)^3(1+5a)/4.$$

Remove the six marked insertions, count C background points in the union of common past and common future and count all n background points. Estimate $d=(n/c_4)^{1/4}F^{-1}(C/n)$ at unit density, $c_4=\pi/24$. Use the conditional mean of the thinned counts, whose ratio is unchanged. Given n, C is binomial with probability F. The fractional variance of the inferred a is approximately $F(1-F)/(n a^2 F'^2)$ away from the endpoints. Inversion is nonlinear and the count estimate of T adds noise. Clipping was never needed.

| T | d | Clock RMS | Original ruler RMS given reply | Original misses | Penalized original | Common network | Whole diamond |
|---:|---:|---:|---:|---:|---:|---:|---:|
|8|2|2.08%|71.12%|0/16|71.12%|90.24%|20.45%|
|8|4|2.08%|27.58%|1/16|36.58%|33.78%|10.85%|
|10|2|1.42%|65.45%|0/16|65.45%|95.52%|15.09%|
|10|4|1.42%|24.92%|1/16|34.74%|38.58%|7.86%|

**VERIFIED scope.** Neither new estimate was missing. The whole-diamond estimator adds strong placement and boundary information. For coincident marks displaced by b from the center the same fraction is $(1-b^2)^2/8$, matching any centered separation for suitable b. Thus this count alone cannot identify general distances. **UNRESOLVED** arbitrary orientation, unknown boundary, curvature and finite field readout. A displacement sweep at fixed separation tests the centering premise. [Protocol](protocol.md) and bash replay.sh in this directory reproduce both variants.
