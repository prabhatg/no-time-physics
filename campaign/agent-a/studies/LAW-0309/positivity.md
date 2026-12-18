# A mean pole is not a quantum state

[Small sample](sprinkle.log) · [Finite kinetic controls](singular.log) · [Adversarial projection](projection.log) · [Code](projection.py) · [Scaling protocol](smear-plan.md)

## Canonical anticommutation relations

Use the dagger convention $S_R=-iR$ with R the real chiral retarded matrix. The anticommutator $C=i(S_R-S_R^\dagger)=R+R^\dagger$ must be positive and admit a two-point matrix $0\le W\le C$. These are different conditions from the scalar [Sorkin–Johnston spectral prescription](https://arxiv.org/abs/0909.0944). Every nonzero link gives a two-by-two principal determinant $-|R_{ij}|^2$ because both diagonal entries vanish. The original kernel has **no positive fermionic state of this kind**, at any density when a link is present.

[Computation](sprinkle.py) uses both spins on the same 48 square sprinklings. All 96 channel tests fail the original CAR. Directly taking the positive part $C_+$ leaves $C-C_+$ negative. For comparison, change the CAR to $C_+$ and inside its square roots insert the positive spectral projector of $i(R-R^T)$ with half filling of zero modes. This SJ-inspired construction gives $W\ge0$, $C_+-W\ge0$ and $W+\bar W=C_+$ within relative matrix tolerance. Neither the projection nor the zero mode rule follows from the field equation. This is a different algebra. No covariance or vacuum selection is inferred.

Even adaptive diagonal counterterms cost a finite smooth signal. Sort N points by v. Each disjoint consecutive pair with increasing normalized u has a cover. In units of the gap matrix below, positivity on this pair forces the two diagonal repairs to sum to at least twice the positive gap. Each positive part has mean 1/6 by elementary integration. Thus the average contact per event has asymptotic lower bound 1/6 in these units, by independent pairs. A common contact tending to zero cannot fix the problem.

## One source and two kinds of averaging

Use a null square of side L, expected count $m=\rho L^2/2$. Let x=u/L. In ascending v the x values are iid uniform. A signal from a pinned lower corner, divided by the continuum normalization, is $Y=\sum_{\rm links}x$. These are precisely the successive lower records. Infinitely many draws give $D=U(1+D')$ in distribution with independent uniform U and independent copy D′. Iteration gives first, second, third and fourth moments $1,3/2,17/6,19/3$. The remaining sum after N draws is the current minimum times an independent D′. Poissonization gives

$$E Y=1-(1-e^{-m})/m,\quad
\|D-Y\|_2^2=3[1-(1+m)e^{-m}]/m^2.$$

Hence the variance tends to **1/2**. An exponential probe gives the same qualitative failure. Rescale to unit intensity on the infinite quadrant. The sum of $x e^{-x-zv}$ on minimal points has mean $H_2(z)$. At $z\downarrow0$ its diagonal second moment tends to $\int x e^{-2x}dx=1/4$. In the pair term take $x<y$ and $v>w$. The joint empty area is $xv+(y-x)w$. Integrating its exponential at zero z gives $1/(xy)$, leaving pair moment one after the two orderings. Monotone convergence therefore gives variance 1/4. The finite exponential diagnostic uses $0<x<8,0<v<m/8,z=1/m$ after rescaling. It has a small fixed x cutoff.

Now sum over both endpoints, $Z=2S/m$ where $S=\sum_{i\prec\!\cdot j}(x_j-x_i)$ over covers. Conditional on N the expected gap contribution at lag k is $\int_0^1 t(1-t)^kdt=1/[(k+1)(k+2)]$, so $F(N)=E[S\mid N]=N/2+1-H_{N+1}$ with H harmonic. The exact mean is $1-2[\gamma+\log m+E_1(m)-1+(1-e^{-m})/m]/m$. The disorder now shrinks.

**Analytic bounds with explicit constants.** At fixed N group lags into dyadic blocks $b\le k<2b$. For one source the block sum is bounded by a remaining record process $M D'$, where M is the distance to the nearest higher x in the first b−1 successors or to 1 if none. Averaging over the source gives $P(M>t)=(1-t)^b$ on the unit interval. Thus its second moment bound is $3/[(b+1)(b+2)]$. Pad the sequence by independent future points for this upper bound. For each residue of the source index modulo 2b the blocks use disjoint input windows. Center, sum variances in each residue and use Cauchy across residues. The conditional standard deviation per block sum is at most $\sqrt{6N/b}$. Summing gives $C\sqrt N$, $C=\sqrt6/(1-1/\sqrt2)$. Also F is 1/2-Lipschitz, hence $\mathrm{Var} F(N)\le m/4$ by independent copies. Bias in S is bounded by $\log(1+m)$ by concavity. The shift identity for the Poisson law gives $\mathrm{Cov}(S,N)=m E[1/2-1/(N+2)]\ge m/2-1$. Together, for m≥2,

$$\frac{1-2/m}{\sqrt m}\le\sqrt{E[(Z-1)^2]}\le
\frac{2\sqrt{C^2+1/4}}{\sqrt m}+\frac{2\log(1+m)}m
\le\frac{19}{\sqrt m}.$$

The last inequality uses $\log(1+m)\le\sqrt m$. This is $\Theta(\ell/L)$ for $\ell=\rho^{-1/2}$. The lower bound uses the known ensemble normalization. It need not apply to a sample-normalized estimator. Conditioning on the two total ranks replaces each gap by its rank difference divided by N+1, preserving the mean and lowering variance. This is an estimator from the two supplied orders. The simpler strict-interior rank gap divided by m is biased by the empty interval and is retained separately.

| Mean m | Pinned variance | Both-end variance | Conditional-rank variance |
|---:|---:|---:|---:|
|16|.49095|.08866|.08321|
|64|.46967|.02761|.02673|
|256|.52027|.00692|.00645|
|1024|.61692|.00181|.00162|
|4096|.48632|.0005115|.0005019|

Numerical sample variances from 256 independent trials per size. The exact bounds, rather than a fit across these estimates, give the power. This is convergence of a response integral. It is insufficient to conclude convergence of the quantum state.

## Projection and coarse graining do not commute

After dividing C by $\rho L/2$, write A for the symmetric matrix of positive link gaps. Let $f_i=2x_i-1$ and $m_k=f^T A^k f/N$. The continuum chiral anticommutator in these units integrates along the x direction, so f is a null test. The following derivation is analytic, with scalar consequences in [Lean](Fermion.lean) and [Z3](gates.log).

* At an interior site conditioned on x, the outgoing record distances r have mean intensity $dr/r$ in $(0,1-x)$. The density for a record at lag k is $(1-r)^{k-1}$. The corresponding two-record density at $k<j,r>s$ is $(1-r)^{k-1}(1-s)^{j-k-1}$. Summation gives $1/(rs)$, so distinct-pair terms cancel against the square of the mean. Incoming records on $(0,x)$ are independent of outgoing ones. With both infinite tails, $E[(Af)_i\mid x]=\int_0^1 f(y)dy=0$. The variance is $\int_0^1 |x-y| f(y)^2dy$, whose average is 2/15.
* With $r_i=\sum_j A_{ij}$, $f^T A^4 f\le\sum_i(Ar)_i^2\le\sum_{ij} A_{ij}r_i r_j^2\le\sum_i r_i^4$. The last inequality uses weighted arithmetic–geometric mean and symmetry. Infinite row sums have the conditional form $xD_1+(1-x)D_2$, so the mean fourth power is at most 19/3.
* For a common bi-infinite iid sequence, the infinite sums are stationary ergodic functions of the shifts. Truncate to K neighbours on each side. Interior omissions are bounded by positive record tails whose squared means vanish as K grows. For fixed K the at most 2K boundary terms divided by N vanish almost surely by integrability of the corresponding infinite row powers and the tail-sum bound. Apply the ergodic theorem first at fixed K, then let K increase. This yields $m_1\to0,m_2\to2/15,\limsup m_4\le19/3$ on this coupling, hence the corresponding probability statements for fixed-size random orders.
* Hölder on the spectral measure weighted by f gives $f^T |A|f/N\ge m_2^{3/2}/\sqrt{m_4}$. Consequently

$$\liminf f^T A_+ f/N\ \ge\ \frac{(2/15)^{3/2}}{2\sqrt{19/3}}=0.009673016668\ldots.$$

In the other order, compress first with the fixed columns (1,f). The same record calculation gives the limiting two-by-two matrix diag(1,0). Projection to the positive cone is continuous there. Even the centered error has an $O(N^{-1/2})$ bound by the dyadic argument with bounded endpoint factors (at most twice each gap), and the missing-tail bias is $O(\log N/N)$. This escape depends on the chosen finite observable space. Compatibility under changing the space is open.

| N | Mean m₁ | Mean m₂ | Mean m₄ | Clip first | Average first |
|---:|---:|---:|---:|---:|---:|
|32|−.04498|.15019|.21951|.05843|.00328|
|128|−.03240|.14042|.20407|.06493|.00437|
|512|.00009|.11863|.16838|.07464|.00503|
|1024|.00346|.12295|.15206|.07948|.00530|

Eight trials per row in [projection.log](projection.log). The smaller column is noisy and not monotone. No extrapolated plateau is claimed. The theorem excludes this microscopic clipping as a universal vanishing correction. It does not exclude all positive constructions.

## Positive construction with all events

Use the mathematical reviewer's externally partitioned alternative. Take $N=M^5$ distinct points with two supplied total ranks, normalized to [0,1). Bin the longitudinal rank into M cells i and transverse rank into $M^2$ cells k. Within each cell use the longitudinal rank order to give ordinal r. Give one fermionic mode to each pair $(k-i,r)$ and identify the fields of the chain with this mode. Two events sharing it have increasing i and k, hence are comparable. Distinct labels give vanishing anticommutator. This Gram is positive with unit diagonal and exact spacelike silence. Reverse axes for the other chirality. Half occupancy is possible. A frequency, vacuum and gauge action remain to be chosen.

Test with $1/(NM)$ times the same-chain double sum of bounded unit Lipschitz functions. A full chain would contribute M partners per event. Each matched pair of cells contributes the minimum of their two occupancy counts. Their means equal $M^2$ and their individual variances are at most $M^2$ by sampling without replacement. The expected absolute deviation of a minimum from $M^2$ is at most 2M regardless of correlations. There are at most $M^4$ cell pairs. The missing-boundary fraction is $(M^2-1)/(3M^3)$. Within a cell pair the transverse drift is at most $1/M$, and the longitudinal error at each endpoint is at most $1/M$. Comparing to the Riemann integral in normalized rank coordinates therefore has mean absolute error ≤ $8/M$ by adding these errors. In true coordinates the expected uniform empirical-rank displacement is $O(\sqrt{\log N/N})$ by binomial concentration on an N-point grid. The limit is $\int dv\,du\,du'\,f(u,v)\overline{g(u',v)}$.

At M=16 the [two tests](projection.log) retain all 1,048,576 events, with 76,736 and 76,491 distinct modes. Constant-test responses are .94804 and .94853 against one. Longitudinal null-test responses are .00579 and .00587 against zero. This method uses full-box ranks and a prescribed partition. It cannot preserve all prefixes. The mode count and weak propagation do not prove a one-species spectrum.

## Is a second mode hidden by averaging?

[Finite transfer scan](singular.py) · [All samples](singular.log). Let $T=R/\rho+b\ell I$ in a physical square. At b>0 define the open-box kinetic operator by $T^{-1}$. Its small singular values are reciprocals of T's large singular values. We project incoming static probes onto the right singular space of T for $\sigma(T)>L/4$. These are the **left** low singular vectors of the inverse. A contact changes the model and need not ensure CAR positivity. At b=0 only T is scored.

| ρ | L | Mean number below 4/L at b=.5 | Random phase floor | k=0 | π/ℓ | 2π/ℓ |
|---:|---:|---:|---:|---:|---:|---:|
|128|1|13|.223|.555|.216|.208|
|128|2|51.75|.186|.486|.176|.180|
|256|1|21.75|.182|.487|.160|.160|
|256|2|93.50|.178|.478|.166|.169|
|512|1|42.75|.178|.498|.162|.163|
|512|2|186.50|.181|.476|.177|.180|

Four independent samples per density and volume, full-window weights, no significance inference. The raw columns are ρ, L, trial, N, b, window flag, low count, phase floor, three overlaps and the first six reciprocal values multiplied by L. The central-half window is a second probe on each sample. At 512 and L=2 it gives .154 floor and .159 at π/ℓ. High momentum overlaps are substantial and close to random phase weights. No sharp lattice-like second peak is resolved by these probes. This test leaves a growing space of low singular modes, boundary sensitivity and species content unresolved.
