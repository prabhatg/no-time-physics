# A bulk event made of two elementary records

[Protocol](protocol.md) · [Generator and instruments](experiment.py) · [Results](experiment.log) · [Record draws](records.csv.gz) · [Geometry draws](geometry.csv) · [Ranging protocol](ruler-plan.md) · [Reader](ranging.py) · [Ranging results](ranging.log) · [Raw counts](ranging.csv.gz)

## A common mechanism and its cost

Attach a two-component complex amplitude a to a primary record. Forget its overall phase to obtain $u=aa^\dagger$. For each unordered distinct pair form $X=u+v$. The primitive relation is $X\preceq Y$ when $Y-X$ is positive semidefinite. Store parent identities. Supply a Poisson stream with intensity $\kappa\,dE$ on rank-one matrices. The choice of a positive cone, root, dimension, complex amplitudes, independent records, rate and reuse of every pair are postulates. The observer has incidences and counts. The generator has more information.

In the [Pauli correspondence](https://arxiv.org/pdf/1605.07070#page=7), write $X=tI+\mathbf x\cdot\boldsymbol\sigma$. Then $\det X=t^2-|\mathbf x|^2$ and PSD is precisely the future cone. Flat spinor measure modulo phase induces, up to normalization, $dE=r\,dr\,d\Omega/(4\pi)$ with $r=\operatorname{tr}u/2$, equivalently $\theta(t)\delta(t^2-|\mathbf x|^2)d^4x/(2\pi)$. Congruences of determinant one preserve this measure. [Lean detPair](Pairs.lean) checks $\det X=|\det[a,b]|^2$ in real components. Lorentz geometry is encoded in the mark space. This is a conditional reconstruction, not a derivation of spacetime from a bare order.

To grow complete windows, reveal primaries in increasing top eigenvalue. After all marks with $u\preceq TI$ have arrived, release every pair with $u+v\preceq TI$. Any parent of an earlier event satisfies that same bound by positivity. No future draw can revise that window. A trace-based revealing frame is supplied, while the incidence rule within a completed window is frame covariant. Almost surely there are finitely many marks per bounded window and no exact ties. A foliation with hidden fundamental time and a metric point process can both generate identical records. This is classical marked growth. The signs used later do not define a quantum measure on histories.

### Why two complex amplitudes?

Within the family of full-dimensional Hermitian matrix cones over the reals, complexes and quaternions, two outer products give rank at most two. Excluding the one-dimensional case forces rank two. With real field dimension b, scaling X by c scales two flat column measures by $c^{2b}$, but bulk Lebesgue measure by $c^{b+2}$. Constant nonzero density forces b=2. Sufficiency follows directly. At a timelike X in its rest frame the two null delta functions give
$$
(dE*dE)(X)=1/(8\pi).
$$
Indeed the angular integral is uniform and the second delta fixes $r=\sqrt{\det X}/2$. Hence the mean bulk intensity is $\rho=\kappa^2/(16\pi)$ after dividing by two for unordered pairs. Two records **plus flat nonzero bulk density** select 3+1 within this class. Three real columns or a nonconstant pair weight evade the premise. Neither the number of columns nor that density criterion follows from the order action.

## Why the mean succeeds and the fluctuations differ

Let $\mu=\kappa T^2/8$, the expected number of eligible primaries in the interval with tips 0 and TI. A primary of radius r has expected eligible partners $h_T(u)=\mu(1-2r/T)_+$. Integrating the pair indicator gives
$$
 EN_T=\tfrac12\int h_T\,\kappa dE=\mu^2/6=\rho\pi T^4/24,
\qquad \mathrm{Var}(N_T)=EN_T+\int h_T^2\,\kappa dE=EN_T(1+\mu).
$$
The extra term counts pairs sharing one parent. Disjoint parent sets factor by the Poisson factorial moment law, as in [Poisson U-statistics](https://arxiv.org/abs/1104.1039). For $T\le S$ the covariance is $EN_T+\kappa^3 T^4 S^2(2-T/S)/3072$. The unsigned fractional SD falls as $T^{-1}$ at large T. Independent bulk counts would give $T^{-2}$. Independent preparation trials confirm both mean and variance predictions within the frozen five empirical standard errors. There is no independent detector-efficiency or absolute action calibration.

Away from the diagonal the excess normalized density of two bulk events is
$$
 g(X,Y)-1=\frac{8\,{\bf1}_{(X-Y)^2<0}}{\kappa\sqrt{(X\cdot Y)^2-X^2Y^2}} .
$$
Here dot products have signature +−−−. Integrate the three cone measures over the common ray. In the rest frame $X=(a,0)$, $Y=(b,\mathbf y)$ the first two constraints leave a uniform sphere at r=a/2 with total weight $1/(8\pi)$. The third gives $1/(4\pi a|\mathbf y|)$ precisely for spacelike separation. Dividing by the squared mean yields the formula. At equal coordinate age s and symmetric separation d it gives $8/(\kappa s d)$. This violates translation invariance. Identical first-moment geometry can hide an origin observable in correlations. Access to this density requires repeated windows and finite bins.

**A rival even to every bulk two-point reading.** Double the primary rate, color rays independently with probabilities $a,b=(1\pm1/\sqrt2)/2$ and use only unlike colors. If the primary records are hidden, the relative factors for edges and shared-parent wedges are $8ab=1$ and $8ab(a+b)=1$. The factor on a connected three-edge path with four distinct vertices is $32a^2b^2=1/2$. Probe three disjoint small bulk windows X,Y,Z with X strictly timelike to Z and Y spacelike to both. The first and third cannot share a mark. The only connected motif is a path with Y in the middle. The rival halves the connected third count cumulant. This is attainable with nulls
$u=(1,1,0,0),v=(1,-1,0,0),w=(2,-7/4,\sqrt{15}/4,0),t=(1,1/4,\sqrt{15}/4,0)$
and $X=u+w,Y=u+v,Z=v+t$. Small open neighborhoods preserve the strict separations. The prediction is exact in this model class and exploratory. Visible parent counts already distinguish the two rates.

## Height, intervals and the previous obstruction

Two distinct events sharing a parent differ by a difference of null vectors, hence are spacelike almost surely. Any chain uses disjoint primaries. Consequently every chain factorial moment equals that of an independent bulk Poisson process of intensity ρ, although unrelated events are correlated. In particular the expected ordered h-chain count is at most $(8\pi\rho T^4)^h/(4h)!$ by integrating each forward displacement in a spatial ball of volume $4\pi(\Delta t)^3/3$ and imposing total time ≤T. The height is $O(\rho^{1/4}T)$ with high probability at large dose.

A matching lower bound follows from consecutive small axial diamonds of duration $\ell=\rho^{-1/4}$. Their primary supports are disjoint up to measure-zero boundaries by the same spacelike observation. A fixed parent can find partners in a spatial ball of diameter ℓ over a radial interval of width ℓ. For $r\le2\ell$ the full radial integral is $O(\ell^2)$. For larger r the cap fraction is $O(\ell^2/r^2)$, again giving a bound by a universal constant times $\ell^2$. Thus the maximal expected partner count is $O(\kappa\ell^2)=O(1)$ uniformly in the location. Each diamond has constant positive mean bulk count and bounded second moment. Cauchy–Schwarz bounds its nonempty probability below. Independence gives a positive fraction occupied with high probability. One point from each gives a chain. This escapes the [percolation obstruction](../LAW-0347/growth.md) at the cost of structured primary marks.

Counts concentrate in relative terms. Subdividing into a fixed finite mesh, then refining, gives the uniform empirical volume law on the rescaled diamond, since each cell variance is bounded by the whole-window variance. The comparison boundary is null in product volume, so the related fraction tends to 1/10. This does not establish Poisson interval abundances at microscopic scales.

|μ|Usable of 64|Mean height in edges|Related fraction|Mean MM dimension|Mean absolute error|Mean abundance TV|Flat-radius rejects|
|---:|---:|---:|---:|---:|---:|---:|---:|
|24|61|4.95|.0776|4.341|.358|.105|0|
|48|64|7.42|.0876|4.167|.181|.069|0|
|96|64|11.02|.0919|4.108|.133|.040|0|

Use the [previous binning and dimension inverse](../LAW-0347/growth.md) and matched binomial flat controls at the same n. Only 48 and 96 clear all primary geometry gates. The small percolation control has 58/64 usable with mean absolute error 1.455. The 1% simultaneous triangle bound is calibrated for independent positions only. Zero pair rejections are descriptive. The upper and lower link counts differ substantially because of rooting. No claim of a homogeneous Poisson sprinkling follows.

## Duration and distance are separate experiments

Set T=1 for evaluation. A calibrated κ permits the duration estimates $(384N/\kappa^2)^{1/4}$ and $\sqrt{8M/\kappa}$ from bulk and primary counts. M and N reuse the same information. At μ=96 their RMS errors are 6.33% and 5.07%. At μ=24 they are 13.09% and 10.19%. Absolute duration does not follow from bare precedence or from either count without the rate. There is no demonstrated stable periodic atomic clock.

For simultaneous symmetric tips at $(s,\pm R,0,0)$, the marginal expected counts are $L_0=R_0=\kappa(s^2-R^2)/8$. The common count uses radial maximum $(s^2-R^2)/(2(s+R|\cos\theta|))$. Angular integration gives $C_0/L_0=1-R/s$. The first reader knows $2s/T=1$ and returns $1-2C/(L+R)$ for d/T. It fails at all doses with RMS 63.46%, 39.89% and 26.92%. There are four undefined trials at 24. [Full scores](experiment.log) retain all denominators. Calibrated time alone did not deliver length.

### Unequal ages with no synchronization supplied to the reader

[Exploratory follow-up](ruler-plan.md). Convert each expected primary count to a squared length with $8/\kappa$. Write A,B for the two marginals and H for the intersection. In the rest frame of the first tip, the second has time $\sqrt B\cosh\eta$ and radius $\sqrt B\sinh\eta$. A ray is cut by the smaller of the two radial bounds. With $z=e^\eta$ and spacelike-separated tips the angular limits straddle the switch, giving
$$
 H=\frac{2\sqrt{AB}z-A-B}{z^2-1},\qquad
 z=\frac{\sqrt{AB}+\sqrt{(A-H)(B-H)}}{H},\qquad
 d^2=\sqrt{AB}(z+z^{-1})-A-B .
$$
Explicitly integrate $\min(A,B/u^2)$ for u uniform on $[1/z,z]$, split at $u=\sqrt{B/A}$. The increasing root satisfies $z>\max(\sqrt{A/B},\sqrt{B/A})$. [Lean overlapRoot](Pairs.lean) checks the quadratic identity after multiplying by H. At a nested or null case H equals the smaller marginal and the spacelike inference is unavailable. Missing common records also invalidate it.

Fresh tips (.44,−.18) and (.61,.09) have true separation .20976177 in T units. Only the three counts and κ reach the reader. No signed spatial direction or individual ages enter it.

|μ|Defined of 4096|Fractional RMS on defined|Within 15% of all attempts|
|---:|---:|---:|---:|
|96|1836|43.03%|12.21%|
|384|3689|19.96%|44.51%|
|1536|4096|11.71%|81.27%|
|6144|4096|5.66%|99.05%|

The two high doses pass the added test. They use more primaries and a different target than the first ruler. No simultaneity assumption is needed in this inversion, but common parent identities, common root, unsaturated detection, flat cone geometry and the intensity are essential. The earlier [periodic 15.7% ambiguity](../LAW-0346/transfer.md) uses other records and remains open there. A fundamental metric with this same sampling law is an exact rival.
