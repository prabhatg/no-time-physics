# The common signed response and the source experiment

Use the [LAW-0311 definition](../LAW-0311/records.md) of $G=DI+X+c\log(I+UX)$ with $r=4$, $D=\sqrt6/4$, $c=\sqrt6/(2\pi)$ and $U\simeq .3440434108371$ fixed by the prior rule. Here U denotes the scalar coefficient. X weights zero and one interior point by p and −q, respectively 3 and −4 divided by $2\pi\sqrt6 r^2$. All other entries vanish. Use the unique two-link parallel transport for the one-interior term. This is a separate charged-scalar attempt to induce flux from a kernel already used for geometry. There is no backreaction calculation.

## Charging the signed kernel

With Gaussian noise ξ, $\phi=G\xi$ alone is a normalized preparation at each gauge field. Integrating it induces nothing. Adding an observation penalty $e^{-t\|\phi\|^2}$ for t>0 gives a complex Gaussian integral proportional to $\det(I+tG^\dagger G)^{-1}$. This biases earlier fields by later data. It is an additional statistical ensemble. For $K=G^{-1}$ the determinant before inversion equals $t^N|\det G|^2\det(I+t^{-1}K^\dagger K)$. Since $\det G=D^N$, neither the zero-penalty limit nor the massless K limit at infinite penalty retains relative flux contrast. A singular D=0 model would need separate treatment.

**Analytical challenge from the physical reviewer.** On disjoint arms m,n≥2 place all phase on one final edge. Rephase each interior site by $(-1)^j$ from the source. Before the sink the rectangular restriction to earlier rows and columns is $R=DI-T$. The positive lag coefficients of T on either arm come from
$a(z)=pz+qz^2-c\log(1-U(pz+qz^2))$.
Write $\alpha=Up,\beta=Uq$. For log coefficients $b_j=[z^j](-\log(1-\alpha z-\beta z^2))$,
$(j+1)b_{j+1}=j\alpha b_j+(j-1)\beta b_{j-1}$.
It follows that ratios are bounded by $\alpha+\beta/\alpha<2$, also for $b_2/b_1$. The direct coefficients obey the same factor-two bound. Set $u=a(2)=.10151102\ldots<D$.

The matrix $H=I+tR^\dagger R$ has nonpositive off-diagonals. On the same arm at lag k the positive overlap is bounded by $ta_k\sum_l2^l a_l$, dominated by the direct $-tDa_k$. Distinct arms have no common later row before the sink. H is positive definite and connected, so its inverse is strictly entrywise positive by expanding around a sufficiently large scalar identity. The last row has earlier parts l and $e^{i\varphi}r'$ of signs $(-1)^{m+1},(-1)^{n+1}$ respectively. When an arm has length two, remove the direct second-layer term from its source-to-sink entry since the interval has at least two interior events. The coefficient becomes $c\alpha^2/2$ with the same sign.

The rank-one determinant lemma gives $\det H(C+E\cos\varphi)$ with
$C=1+t(D^2+lH^{-1}l^T+r'H^{-1}r'^T)$ and $E=2t lH^{-1}r'^T$.
Thus the inverse weight disfavors flat even cycles and favors flat odd cycles. For the tree before the sink use the maximum absolute row sum weighted by $2^{\text{tree distance}}$, a submultiplicative norm. T and its transpose have norms at most u and 2u. A Neumann estimate gives $\|H^{-1}\|\le[1+t(D^2-3Du-2u^2)]^{-1}\le1$. Along a cross term the two remaining lengths to the sink plus tree distance equal m+n. Hence $|E|/C\le2(u/D)^2 2^{-m-n}$ for all t. This proof is specific to isolated arms and this signed prescription.

[Arb and direct matrices](induced.py) · [Values](induced.log). All 363 tests with arm lengths 2…12 and t=.01,1,100 confirm the sign and bound. 247 contrasts below $10^{-13}$ would be poorly resolved by double precision. Columns are arm lengths, t, Arb contrast, bound, direct G and K checks and the tiny-signal indicator. The numerical direct check uses absolute tolerance $10^{-10}$. A positive control with mass squared one uses the ordinary covariant graph Laplacian on cycles of lengths 4,5,9,24. Opposite minus flat determinant is four from the two windings, numerically reproduced. The alternating preference is avoidable.

## Source chosen before the host

[Code](source.py) · [Trials](source.log) · [310–311 readout argument](../LAW-0311/records.md). Use the uncharged real field on a finite order with $J=16(G-G^T)$, $V=|J|/2$, $O=J|J|^+$. Supply a unique planted minimum 0 and choose the drive $f=e_0$ before generating any future data. Take the receiving algebra on **every other point**. On the active support O is orthogonal and commutes with V. Its diagonal is zero by skew symmetry, so $g=Of$ is a legal receiving observable. If $a=f^TVf>0$ then $g^TVg=a$ and $g^TJf=2a$. Hence

$$\eta=\frac{(g^TJf)^2}{4a\,g^TVg}=1.$$

A nonempty finite host with that minimum has at least one cover with nonzero response, so the drive is active. The same argument works for a one-site port with access to its entire complement, but the complement may then include spacelike or earlier events. The planted minimum makes the receiving region causal. This resolves the existence question for that boundary condition. It does not provide a bounded receiver, a future-independent decoder, a fixed interior source far from the boundary or a way to prepare the global SJ state causally. A reader supported on spacelike events alone sees zero displacement. Collecting results at a later sink is an extra physical operation. A choice to add such a sink to the state itself changes the host.

At unit source norm, mean costs rise from .692 to 1.410. At fixed action, rescaling f preserves η but generally requires knowing V. Even at η=1 a finite fixed action has nonzero one-use error. The overlap modulus for the pure comparison is $e^{-2\eta a}$ under 311 conventions. On a separate point raised by B, the $e^{-bS^2}S^{-5}$ behavior of the Gaussian detector includes the momentum shell. The negative invariant spectral weight starts linearly in $t-b$ in [311](../LAW-0311/scaling.md), yielding $S^{-4}$ from the Laplace endpoint and a further $S^{-1}$ from the shell relative to the pole. Reading a 3/2 density exponent directly from the final power would miss that factor.

## Independent clock and ruler checks

Flat 3+1 Lorentzian diamond, signature +−−−, unit light speed. Plant the past tip at (−1,0,0,0), future boundary at time 1, Poisson mean M for interior points, eight independent trials per M with seed 312662. Rows include realized population, subcounts, intersection, η and a. All 32 satisfy $|1-\eta|<10^{-7}$. No fit or asymptotic inference from sample means. The reader above uses order alone after host and state selection.

| M | Count duration / nominal | Pooled overlap | Inferred d/T | Mean a |
|---:|---:|---:|---:|---:|
| 64 | 1.00146 | .47191 | .28363 | .69207 |
| 128 | 1.00533 | .47273 | .28312 | .86485 |
| 256 | .99520 | .53232 | .24706 | 1.11207 |
| 512 | 1.00431 | .52206 | .25314 | 1.41042 |

**Duration.** The interval estimator is $(24N/\pi\rho)^{1/4}$ with supplied density ρ. The table takes the fourth root after pooling and dividing by expected count. Retaining 1/16 uniformly halves the inferred duration in the mean-count limit if calibration is held fixed. Doubling true duration and reducing retention by 16 leaves the count distribution unchanged.

**Length.** Simultaneous subdiamonds of unit duration T with centers at ±.125 give d/T=.25. Integrating spatial ball intersections gives $q=(1-z)^3(1+z)$ for z=d/T. Lean checks strict monotonicity. Pool twice the shared records divided by both counts combined. Uniform loss keeps the limiting fraction 135/256 while retaining only half of shared points changes it to 135/377 and biases distance upward. The table inverts the pooled ratio independently of the outer duration estimate. Neither record supplies alignment, the dimension, the flat shape or an absolute length scale. A calibrated fundamental time with a relational ruler and a fundamental metric with matched joint records remain possible. There is no distinguishing observable between identical joint laws. A thermodynamic arrow was not inferred.
