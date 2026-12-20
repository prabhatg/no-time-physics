# Entropy, dimension and the cost of an independent ruler

## Does the area coefficient remove the spacing?

Use [Sorkin and Yazdi](https://arxiv.org/abs/1611.10281) and the [higher-dimensional study](https://arxiv.org/abs/2008.07697) as motivation for a **specified** two-cut prescription. The particular factors are choices. In units $c=\hbar=1$ equating $\eta A/\ell^2$ to $A/(4G)$ gives $\ell/\ell_P=2\sqrt{\eta}$, $\ell_P^2=G$. The old 1/3 requires $\eta=1/36$. This is a held-out internal benchmark, with no observed entropy or spacing input.

[Direct calculation](entropy.py) · [432 restricted calculations](entropy.csv) · [All slopes and intervals](entropy.log) · [Independent implementation](reviewer.py) · [Independent values](reviewer.log)

Sprinkle n independent points, conditional on count, in a four-dimensional Minkowski diamond of half-height 1 and volume $2\pi/3$. Use $D=i(L-L^\top)$ for causal links L. Common Green function factors cancel. Retain the largest $K=\lfloor c_g n^{3/4}\rfloor$ positive eigenvalues and their partners, capped by numerical rank. Form $W=D_+$ on these modes. For each central diamond with radius r=.5,.6,.7 restrict W by sites and then project onto the largest $k=\lfloor c_l n_r^{3/4}\rfloor$ mode pairs of the restricted $W-\bar W$, again capped. Threshold $10^{-9}$ with checked spectral separation. Solve $Wv=\lambda Dv$ on that support and sum $\lambda\log|\lambda|$ in nats with the continuous zero convention. Check conjugate pairing and reality. A real scalar contributes the recorded S. A free complex scalar contributes 2S. The explicit four-copy proxy adds 2S for two scalar-like radiation modes. No dynamic Maxwell algebra was specified by the candidate.

Fit 4S against $4\pi r^2\sqrt{n/(2\pi/3)}$ with intercept separately on each host. Share the host across cuts and radii. Use 12 independent hosts per size and marginal 95% Student intervals across hosts, with no Gaussian or multiple-comparison guarantee. Arb encloses slope arithmetic on the rounded entropy values only. Numerical eigensystems and sampling errors are outside that enclosure.

|Global / local|Mean at 256|Mean at 512|Mean at 1024|95% interval at 1024|
|---|---:|---:|---:|---:|
|.5 / .5|.02012|.06424|.06005|.03483 to .08528|
|.5 / 1|−.47837|−.40032|−.35442|−.40531 to −.30352|
|1 / .5|.05651|.14302|.12261|.09136 to .15386|
|1 / 1|−.24405|.03378|.15589|.07152 to .24027|

The two diagonal cuts alone fail positivity at 512 and stability at 1024. At 1024 the three positive proxy slopes give .490, .700 and .790 for the implied ratio. Negative slopes describe differences between regions, with no negative-entropy inference. None satisfies the joint gate. For just the complex scalar divide the slopes by two. Its first 1024 slope then happens to be near the target, still failing stability. These three nested radii test a finite coefficient and do not establish a scaling exponent or infinite-density limit.

### Exact obstruction to interpreting the cuts

The independent mathematical reviewer found the following mechanism. The compressed W has rank at most K. For k nondegenerate pairs, rank loss forces at least $\max(0,2k-K)$ generalized zeros. Complex conjugation sends λ to $1-\lambda$, so each zero has a pure partner at one. At most $\min(k,K-k)$ pairs can contribute. If all K pairs are retained locally the entropy is zero even for a proper subregion. With $n_r/n\approx r^4$ the mixed-pair capacity starts falling when $r>(c_g/2c_l)^{1/3}$, about .630 for .5/1. This explains a constraint, without assuming any bound on entropy per mixed pair or proving a negative slope. Lean checks the last integer implication.

The reviewer generated a separate point stream at 256 with the same seed rule, used real skew SVD and the reciprocal Hermitian pencil, and found −.455 [−.695,−.214] for .5/1. The global truncated commutator carries 28.5% and 12.0% of its Frobenius norm at spacelike entries for the two global cuts. On the natural common-site embedding, regional commutators disagree by 2.2–26.9% on average depending on cuts. This is a loss of exact local consistency in this prescription. A physical signalling channel has not been derived.

### Gauge and gravity controls

A photon requires a chosen local algebra. For example, retaining a central normal flux on boundary cells adds a classical entropy of its sectors to the conditional interior entropy. Even two opposing boundary fluxes can satisfy zero net Gauss charge while an equiprobable sign adds $\log 2$ compared with a fixed sector of the same conditional entropy. A set of order links alone specifies neither the boundary cells, transverse projection and state nor this choice of center. Consequently the proxy cannot give the Maxwell coefficient. A physical helicity computation remains open. See [edge modes](https://arxiv.org/abs/1412.1895) and [LAW-0346](../LAW-0346/species.md).

|Proposal|Extra free scales|Decision on the benchmark|
|---|---:|---|
|Universal fixed area coefficient|0|Fails the frozen stability and normalization conditions. Fitting either cut would add freedom.|
|Common induced regulator|0|In the earlier normalization $\ell^2/G=C A_1/(12\pi)$ with $A_1\le1$ at $A_0=.5$. A benchmark $C\le1$ misses $4\pi/3$. For the actual conformal complex scalar plus Maxwell including ghosts, $C=2(1-6\xi)-4=-4$. Wrong sign for positive G.|
|Independent spacing|1|Can set the target by hand, penalty +2 for one fitted number. No out-of-sample prediction.|

No likelihood for G follows from this experiment. The free model does not repair the equality of the four slopes. It abandons that equality. No single strongest bound on spacing follows without an interaction mapping to diffusion, Lorentz violation or collider data.

## Curvature and dimension with the same pair fraction

[Calculation](dimension.py) · [Original comparable counts](legacy.csv) · [3,072 finite-order summaries](intervals.csv) · [Populations, errors and classifications](dimension.log)

For the [legacy patch](../LAW-0350/geometry.md) write $z=H^2 y/4$ with y the squared tip separation in the conformal chart. Flat radial variable $x=(t^2-r^2)/y$ has the distribution of the product of independent Beta$(d/2,1)$ and Beta$(1,d-1)$ variables. Indeed in unit null coordinates $0<v<u<1$ the density is proportional to $(u-v)^{d-2}du\,dv$. Use $u^2,v/u$. This gives
$$
 f_d(x)=\tfrac d2(1-x)^{d-1}\,{}_2F_1(d/2,1;d;1-x),\quad
 U(z)=\int f_d(x)(1-zx)^{-d}dx={}_2F_1(1,d/2;1+d/2;z).
$$
For flat ordering $2\mathbb E[x^{d/2}]=\Gamma(d+1)\Gamma(d/2)/(2\Gamma(3d/2))$. Lean checks the gamma reduction. In the curved interval the first endpoint has density $f_d(x)/(U(z)(1-zx)^d)$ and its past occupies $x^{d/2}U(zx)/U(z)$. Conditional on this past, reverse the inner tips by symmetry to measure the interval between the two sampled endpoints. Draw a second analogous variable t with parameter zx. The subvolume fraction is
$$
 p=(xt)^{d/2} U(zxt)/U(z).
$$
Multiply the joint density by twice the past fraction for both orientations. Its integral is the comparable probability. For j=0,1,2 also integrate the binomial mass at j for $n-2$ trials of probability p. This accounts for the other events conditional on both endpoints. Pair statistics within one host are dependent. Use whole orders as replicates. Gauss quadrature 64 to 96 per transformed axis differs by less than $10^{-6}$ across the logged cases.

The positive integral continuation represents **mean** probabilities. It does not specify a fractional-dimensional manifold or joint law. For a concrete finite-order comparator, independently select an entire flat 3D or 4D host, with 3D probability $[P(3.76)-P(4)]/[P(3)-P(4)]$, then sprinkle at fixed n. This has the same pair mean and different intervals. At n=256 the empty-interval probabilities are .058319 for the continuation and .055390 for the mixture.

Use an exploratory nearest-mean estimator in the four raw probabilities over six hypotheses (A,B, their pair-matched flat continuations, flat 3.76 and the mixture). No thresholds were trained. The two positive singular values of the numerical moment Jacobian support local sensitivity, without a global uniqueness proof. At n=256 these are (.10658,.00641) and (.13252,.00960). Reproduced all 2,048 previous A/B comparable counts at 64 and 256 using [LAW-0350](../LAW-0350/order.csv), correcting the plan's #740 attribution. A and B population pair means equal those of flat d=3.977758 and 3.760908. Empty-interval means at 256 differ from their flat counterparts by .000258 and .003436. The ensemble means pick the right hypotheses at both sizes. Single-order six-way successes at 256 are only 148/512, 331/512 and 6/512 for A,B,mixture. A two-way comparison against just the matched continuation gives 264/512 and 341/512 for A,B. These are sensitivities under the curved generators. There is no finite fractional control specificity estimate. The analytic 1024 probabilities are logged separately.

## Time versus length

The original 1,024-point test lost 227 and 2 of 512 durations in A and B, with conditional RMS about 1.9%. Only 12 and 18 of 512 distances were within 15%. A new [sensitivity study](transfer.py) instead supplies true curvature and density calibration, samples the overlap binomially and the exterior independently by Poisson, and inverts the same volume equations. With 1,024 events, zero of 1,024 lengths met 2% on either branch. At 4,194,304 events, 998 and 974 did. This uses a small second interval of relative volume .01/5.76. More overlap counts and a curvature calibration can make ranging precise here. The price is explicit. A fundamental metric with identical record statistics remains possible.
