# Does spin choose attractive gravity?

[Pre-score mechanism](protocol.md) · [Numerical certificate](moment.py) · [Enclosures](moment.log) · [Spin and measure challenge](spin.md) · [Matched rivals](adv.md) · [Counting experiment](reader.log)

## Separate the measure from the equation of motion

The [0361 transform](../LAW-0361/gravity.md) of the normalized off-diagonal layer average is $J(z)=E\exp(-zT)$ with $T=\sqrt{V/c}/(4U)$, $c=\pi/24$, $V\sim\mathrm{Exp}(1)$, $U\sim\Gamma(2,1)$ independent and $ET=\sqrt6/4$. On the positive axis the signed layer symbol in smoothing units is $-4(1-J)/\sqrt6$. T is dimensionless. The order fixes this mean for a particular layer prescription. It does not prescribe how to count vacuum modes. A strictly retarded link matrix is singular and the unmodified finite triangular layer determinant is independent of its lower triangle.

Postulate one independent resolution factor on an amplitude for each spinor index, then square it. A Weyl spinor has one index, a Lorentz vector two. Ghosts share the gauge filter. Assign a scalar the Weyl filter even though it has no spinor index, a separate choice. Representations do not require statistical independence. For instance the two indices may sample exactly the same environment. Compare these hypotheses with no retuning. [Johnston](https://arxiv.org/abs/1010.5514) and [0188](../LAW-0188/spin/README.md) motivate seeking a spin operator. Neither establishes this filter rule.

Supply a covariant Euclidean kinetic operator D for each field, reduced Planck convention, signed heat trace, Feynman gauge including a complex minimal ghost, and no bare Einstein term. For $u=\ell^2 p_E^2$ use $f_k(u)=J(b_k u)^k$ in $g_k(u)=\int_u^\infty f_k(v)dv/v$ with action $-\tfrac12\mathrm{STr}\,g_k(\ell^2 D)$. This is a prescription for an ultraviolet trace. Promoting $f_k(u)/u$ to a positive scalar propagator with unit massless residue and no contact already fails, since a positive spectral integral would be at least $1/u$. Euclidean positivity of f does not establish reflection positivity or a stable Lorentzian theory.

Let $S_k$ sum k independent copies of T. By positive integration,
$$
 A_k=\int J^k dz=E S_k^{-1},\quad B_k=\int zJ^k dz=E S_k^{-2},\quad
 b_k=\sqrt{B_k}/(4\pi),\quad M_k=\int f_k du=4\pi A_k/\sqrt{B_k}.
$$
The [0173 rule](../LAW-0173/induction.md) gives $\int u f_k du=16\pi^2$, one resolved mode per real component per volume $\ell^4$. The leading volume and curvature integrals of g are half that second integral and $M_k$ respectively. With s real scalars at ξ, w Weyl components and v generators, the [spin trace](spin.md) yields
$$
 \ell^2 M_{\mathrm{ind}}^2=\Sigma/(96\pi^2),\quad
 \Sigma=[s(1-6\xi)+w]M_f-4vM_v,\quad
 \ell^4{\cal L}_0=-(s+2v-2w)/4 .
$$
At (4,48,12) the volume rank is −68. Fixed total volume removes a uniform variation. It leaves the cosmological integration constant unspecified. A mass threshold $d=m^2\ell^2$ on the same completed operator replaces M by $\int_d^\infty f$ and loses between 0 and d. Small fermion masses alone cannot rescue the sign. Heavy thresholds, changed symmetry and bare terms require new matching.

## A sign for the entire independent family

The [integer convolution](moment.py) follows [0361](../LAW-0361/moment.md). On geometric grids at 400 bins per decade it bounds the conditional gamma transform by convex chords and extrapolations, includes omitted probability, uses outward fixed-point rounding with carry bounds, and spot checks five direct sums. Powers of J are Laplace transforms. On each z bin their chord bounds from above and the preceding chord extrapolated to the right bounds from below. For $z+qt$ the integrated linear increment coefficient against this weight is $q(z/2+q/3)$. Outside $[10^{-6},10^6]$ use $J\le1$ and $J\le 8\pi/z^2$ respectively. The latter follows by dropping $\exp(-cy^2)$ from the density $2cy\exp(-cy^2)$ and averaging $2c(4U)^2/z^2$. Arb precision is 224 bits.

|Rule at ξ=1/6|Fermion M|Vector M|Σ|Vector modes per component relative to count|
|---|---|---|---|---|
|Shared normalized|9.513783–9.515308|Same|0|1|
|Independent normalized|9.513783–9.515308|10.787644–10.789046|−61.212552 to −61.072168|1|
|Independent, common argument $b_2$|9.513783–9.515308|$A_4/b_2$|279.221496–279.287122|.117396–.117437|

The independent rule fails even with minimal scalars (Σ between −23.158 and −23.010) and more strongly with ξ=1/2 (−137.323 to −137.194). Stretching the normalized vector argument by a free factor above $M_4/M_2$ (1.133714–1.134044) rescues the conformal sign at the expense of the mode count. One fitted real costs two penalty units. A sign alone supplies no likelihood.

**All integer powers k≥3 fail against k=2.** The intervals cover 3 through 12. For the rest, average the k+1 leave-one-out sample means to obtain the full mean. Convexity of inverse square and equal marginals give $(k+1)^2B_{k+1}\le k^2B_k$. Jensen gives $k A_k\ge1/ET$. Thus for k≥12,
$$
 M_k\ge 4\pi/(ET\sqrt{144 B_{12}})\ge 9.642956>9.515308 .
$$
This proves a comparison to two factors. It does not assume the sequence is monotone.

## What an independent measurement of the slope buys

For any joint law of X,Y with both marginals $S_2$, set $W=(X+Y)/2$, $B=B_2$, $r=\sqrt{E[W^{-2}]/B}$. This r is the vector to fermion ratio of the absolute zero-momentum filter slopes after mode matching, since $EW=EX$. For each pair let $d_j=(x^{-j}+y^{-j})/2-W^{-j}$ and $\delta_j=E d_j$. [Lean](Balance.lean) checks the factorization and inequality
$$
 d_2=d_1(1/x+1/y+2/(x+y))\ge 2d_1^2,\qquad d_1=(x-y)^2/[2xy(x+y)].
$$
Consequently $0<r\le1$, with equality only for X=Y almost surely, forcing zero Σ. By Cauchy, $\delta_1\le\sqrt{B(1-r^2)/2}$. Therefore
$$
 -M_f(1-r)/r\le M_f-M_v\le [4\pi\sqrt{(1-r^2)/2}-M_f(1-r)]/r .
$$
At r=.9999 the upper bound is .124722, implying $\ell^2 M_{\rm ind}^2<.00632$. Even far from equality, $M_f\le4\pi$ by Cauchy limits the conformal result to $2/\pi$ before subtracting vectors. A normalized Planck target of one fails. Filter slope is an additional measurement assumption. It is distinct from a photon speed. [Explicit couplings](adv.md) with the same r below one can have opposite signs, even with many common calibrated readings. [Alternative measures](spin.md) also defeat a sign inference based just on sources.

## A record test of the filters

[Plan](readerplan.md) · [Code](reader.py). With an ideal continuous exposure calibration, first and second Poisson arrival volumes give V,U. A separate zero-count gate has mean success f. For u uniform to 128, 128 times the hit rate estimates the truncated integral. For random effective scale Z, the missing part $E[e^{-128Z}/Z]$ is at most $E[1/Z^2]/(128e)$ by $xe^{-x}\le1/e$. Use the two endpoint b bounds to cover rounding, then rescale the entire moment by fixed b over true b. Common-argument vector mass obeys the same upper bound. The two binomial intervals share a 1% error budget per comparison. The independent ±.5% efficiencies refer to multiplicative rate calibration.

At 4,194,304 launches per arm, joint 99% bounds for the moment difference are [−1.966,−.664] for independent normalized, [−.619,.664] for shared, and [5.118,6.310] for common argument. No sign exclusion contradicts a design. An unmodeled 20% vector hit loss gives a **false positive** [.196,1.467]. At u=10, $f_2$ lies in [.284182,.285757] and $f_4$ in [.345397,.347188]. A supplied coherent rotation at their midpoints gives constructive and quadrature port probabilities .314885 and .157816 from $(p+q+2\sqrt{pq}\cos\phi)/4$. Dephasing yields .157816 for both. Scalar gains common to two amplitudes at fixed momentum cancel in normalized interference. Leg-dependent gains require calibration. These are synthetic checks of the rule. No experiment tying such a gate to the vacuum trace has been established.
