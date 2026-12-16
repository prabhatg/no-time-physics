# A second calibration for a massless wave

[Protocol](plan.md) · [Lean](Pole.lean) · [Z3 and algebra](check.py) · [Calibration](calibration.log) · [All samples](panels.csv) · [Scores](score.log) · [Replay](replay.sh)

**Result.** No finite density in the expanding de Sitter link model with true shift and fixed emission normalization reproduces both the homogeneous zero mode and its residue. Forcing the zero mode leaves a second measurable coefficient. Correcting both from a past ensemble improves the all-depth response in these synthetic experiments. Several different propagation laws meet both low-frequency constraints. They disagree on shorter paths. A common action fixing the microscopic emission and interference weights remains missing.

A means analytical under model assumptions, P proved Lean step, C certified exact or interval arithmetic, N numerical. This is a challenge to the [parent wave result](../../LAW-0222/diamond.md) and [Agent B's curvature test](https://github.com/prabhatg/no-time-physics/pull/478). Work in H=1 units with the same flat slicing, signature +−−− and q=ρ/H⁴ throughout.

## A/P · Two conditions on the retarded mean

Put the direct kernel √(q/6)/(2π) on each empty causal interval, divide by q per intermediate event, sum over every path with C per intermediate vertex, and multiply the whole result by D. The baseline takes C=2 and D=1. Distinct successive intervals in a chain have disjoint interiors, so Poisson factorial insertion gives convolution of direct means for the ensemble mean. The same reasoning does not factor the second moment. The inserted tips and the generator use the background metric.

For an observer at the upper tip integrate the direct mean against a spatially homogeneous mode exp(−sT) of the lookback age T, obtaining J(s). Time shifts in the expanding patch correspond to dilations in the shifted conformal coordinates. The homogeneous response therefore composes by convolution in T. Where the geometric series converges its transfer is

    G(s)=D J(s)/(1−C J(s)).

Write J=J(0), M=−J′(0). All moments exist locally in s around zero as the row density is O(exp(−T)) at long ages by the radial formula below. The small-frequency inverse must begin as s(s+3) for the minimally coupled scalar, from □ on a spatially constant mode. The requirement of matching constant and linear terms is equivalent to

    C=1/J,       D=M/(3J²).            (P, Pole.derivative and Pole.matching)

This inversion uses the continuum target and the homogeneous isotropic preparation. It is not a finite matrix inverse. At the matched C and any positive real s, J(s)<J so the series converges. Its continuation has a simple pole at zero with residue 1/3. Matching this pole alone does not guarantee any one interior value of the response.

**Why C=2 and D=1 cannot work jointly.** Let y=exp(−T), x=1−y and S be the de Sitter squared-chord variable with volume V(S)=4π[log(1+S/4)−S/(4+S)]/3. The change of physical radial variable to S in [the parent integral](../../LAW-0222/cone.md) gives

    J(s)=√(q/6)/2 ∫₀∞ dS exp(−qV) ∫₀¹ 2 yˢ sqrt(((1−y)²−Sy)₊) dy.

At S=0 the inner measure 2(1−y)dy has total one and mean of −log y equal to 3/2 by integrating −yᵏ log y. At any S>0 its weight changes by the nonincreasing multiplier w(y)=sqrt((1−Sy/(1−y)²)₊). Both w and −log y decrease, with strict separation on a positive-measure set of partners for each y in (0,1). The integrals are finite. **P** Pole.strictLag proves the resulting strict covariance inequality on an arbitrary probability space by two integrations of the pointwise product difference. **A** Applying it here and integrating positively in S gives

    M > 3J/2.

If C=2 matches the pole, J=1/2. Then D>1. **C** [Z3](check.log) excludes a joint match throughout this domain. This obstruction persists even at a density tuned to match the pole.

## A/C · An incorrect forecast and its correction

The forecast that C=2 misses the pole at **every** finite q was too strong. Write u=S/(4+S), F=−log(1−u)−u, t=√(qV). Integrating in y at s=0 gives

    f=[1−u²+2u log u]/(1−u)²,
    A=f/(1−u)=Σ_{j≥0} 2(1−u)^j/[(j+2)(j+3)],
    J=π^(−1/2) ∫₀∞ exp(−t²) A √(2F)/u dt.

The series follows by expanding log u in 1−u. Thus 1/3≤A≤1−2u/3. In particular J≥√(3/(2πq))/(6√π), exceeding 2.054 at q=.001 by Arb. Here C=2 puts a pole at positive s, unstable in the homogeneous test.

For q≥100, J<1/2. On 0<u≤1/2 use F≤u²/[2(1−u)] and (1−2u/3)/√(1−u)≤1−u/10 by Z3. The deficit in the integral before dividing by √π on 1/2≤t≤1 alone is at least 1/(360√q), since t≤3√q u and exp(−1)>1/3. For u>1/2 we have t>√(q/2), and A √(2F)/u≤2t/√q. Its entire tail contributes at most exp(−q/2)/√q. The bound is strict and continuity forces at least one missed low-density crossing. These estimates prove the sign analytically on the sampled range. The numerical gains below are not interval enclosures.

## A/N · What the reader uses

A separate series of 256 preparations per density supplies the numbers of links in the observer's past down to an initial slice. The generator sets T=10, the reader is given neither T nor q. Assume stationary calibration. This approximation ignores the finite start, underestimating mean link count. The missing fraction is at most exp(−10)√(q/6) ∫ exp(−qV) dS / J by the radial expression above. With K the observed mean, use 1/K per intermediate vertex, since the model expects ℓ=2π√(6q)J links and C/(2π√(6q))=1/ℓ. The per-link source amplitude in event units is fixed, and conversion to simulator units uses true q only for scoring.

To find D, solve ℓ(q)=K. Substituting h=qV gives ℓ=π∫ exp(−h) f(S)/V′(S) dh, with f/V′=3A/(πu) strictly decreasing in u. At fixed h, u decreases strictly in q, so the fit is unique in the model. Use [Gauss–Legendre quadrature](simulate.py) for the integral to S=16√(24/(πq)), substituting the square of the integration coordinate. At fixed S set w=exp(−2 asinh(√S/2)) and y=wz. Expand √(1−w²z) by its binomial series. The remaining integrals of zᵏ√(1−z) and its log-weighted version use beta and digamma functions. Doubling 160 quadrature nodes and 320 series terms changes both ℓ and D by <2×10⁻¹⁰ relative at the three oracle densities. No rigorous quadrature claim. Calibration values are

| q | Stationary ℓ | Stationary D | Past K | Fitted q | Past D |
|---:|---:|---:|---:|---:|---:|
|100|66.729|1.3201|66.375|99.03|1.3212|
|400|140.436|1.1950|140.520|400.45|1.1949|
|1600|290.786|1.1172|289.000|1581.16|1.1177|

The past calibration is shared across ages and trials at one q. It never reads a test diamond. These are independent synthetic prehistories, not a single autonomous experiment. Even tiny calibration errors move the pole. K<ℓ places it in the positive half-plane. Split halves in [the log](score.log) illustrate this shared uncertainty. Silent calibration would invalidate the fit. All link counts and calibration half fits are retained.

## N · Test on every path

Generate each causal diamond by the parent Poisson proposal, insert its tips, and form the strict relation. The [C++ evaluator](order.cpp) scans from the receiver backwards. For each event inspect strict successors from nearest to farthest in causal time, accept a link unless already covered, and union that successor's full future bitset. Transitivity covers exactly the excluded successors. The resulting recursion evaluates every path in the finite directed acyclic graph. A separate Python reference counts intervening events by matrix multiplication and accumulates the charged signal in the reverse computational direction on three short trials per q.

There are 984 test diamonds with 1,215,828 intervening points and 88,528,078 links. No direct tip links occurred. Zero common links occur frequently, including all eight trials at q=1600,T=6. All such trials remain. Normalize to H²/(4π) with target one. Row uses exact-model reciprocal in numerical approximation, model also includes D, and past uses only the preceding K and fitted D. Errors shown are test SEM conditional on calibration.

|q|T|Trials|Bare|Row|Model|Past ± SEM|
|---:|---:|---:|---:|---:|---:|---:|
|100|1|256|.515|.595|.786|.791 ± .027|
|100|3|256|.584|.764|1.008|1.019 ± .022|
|100|6|256|.433|.720|.950|.970 ± .017|
|400|1|64|.730|.803|.959|.959 ± .055|
|400|3|64|.713|.858|1.026|1.024 ± .035|
|400|6|64|.570|.813|.972|.969 ± .029|
|1600|1|8|.901|.958|1.071|1.078 ± .134|
|1600|3|8|.775|.882|.985|1.000 ± .085|
|1600|6|8|.693|.876|.979|1.005 ± .070|

Past passes 2/9 at 1%, 8/9 at 10% and 4/9 allowing two SEM inside 10%. Bare passes 0,1,0. The apparent two 1% successes have very small sample sizes. No precision inference at 1% is warranted. At fixed c per intermediate vertex a nonnegative path sum in units of the direct coefficient is bounded by (1+c)^N, one term per possible subset. For Poisson mean n its second moment is at most exp[n(2c+c²)]. This finite bound is too loose for acquisition planning.

Use an external unit comoving magnetic field with per-edge phase (xᵢ yⱼ−yᵢ xⱼ)/2. The model charged modulus never exceeds the neutral amplitude by positivity. Reference checks include charge conjugation and a change of vertex phases with endpoint stripping. At q=400,T=3 the modulus of the average is .3065 against neutral 1.0255. At T=6 it is .00435 against .97155. This is interference in the phase-only rule. The local magnetic residual and dynamical photon response are missing, so these data do not validate a gauged microscopic action.

## A/N · Keeping the direct coefficient

Multiplying every path by D modifies the one-link response too. In [post-score challenges](extension.md) replace this constant by a factor P(z), z=C J(s), with P(0)=1 and P(1)=D. At exact calibration this preserves the pole and residue and the direct coefficient. The rational factor 1/(1−rz) with r=1−1/D weights each n-edge path by D(1−rⁿ) relative to the row-only rule, with no extra pole for Re s≥0 since |z|≤1. It passes 3/9 and 8/9 under past calibration at 1% and 10%. Its negative partial-fraction term does not establish quantum spectral positivity.

The polynomial alternatives D−(D−1)(1−z)^k change only paths of length ≤k, as seen on dividing by 1−z. For k=1 the only change is the direct link, so every tested interior signal is identical to the past gain. For k=2,3,4 the q=100,T=1 estimates are .980, 1.166, 1.348. At k=4 the relative coefficient at three edges is 3−2D, positive for the sampled gains but potentially negative beyond them. The 10% counts fall to 7,6,6. Matching the homogeneous constraints leaves a discriminating short-chord test. No extrapolation to a changing geometry is justified.

**Removal and emergence.** Without the stationary de Sitter hypothesis the link-count inversion and gain need a new derivation. Without the K ensemble the pole location is unknown. The age in the proof, the spatial chart, external field area and tip placements use a background metric. The neutral recursion and past calibration operate on counts and order once supplied those preparations. Both fundamental duration and length remain possible. Run bash replay.sh with the parent environment.

## A/C · Sharper control of path overlap

A remaining question is whether squaring the path sum can reintroduce unbounded noise from paths sharing one or more vertices. Here is a post-score upper bound for the positive row law and its gain and phase tests. Condition on the separate calibration. In units of the direct coefficient let W be the random sum of paths, c the positive intermediate weight. Work with q≥100 and c≤1.161/(π√(6q)). The observed past choices, including both halves, obey this bound by [Arb](check.log). The oracle weights obey it numerically.

Use R(s) for the homogeneous row of K=exp(−qV/2) using measure q dVol, where V is the chord four-volume. Put F=K+c K*F using the same measure. In a pair of chains, split at the k shared internal vertices. These form a totally ordered list. Within one chain the open voids are disjoint. The union volume for the two chains is at least half the sum of both chains' void volumes. Insertion of a point inside another required void kills the pair. Dropping this exclusion and applying the half-volume bound leaves a product of K weights. With the list of shared vertices fixed, all remaining internal points are distinct. Their factorial integral therefore factors into two independent path integrals F per segment. This also bounds a shared direct edge by K². No interleaving count is needed because the two chains are labeled and all the internal slots have specified order within their chain. Each shared vertex contributes c² q dVol, counted only once. Thus

    E |W|² ≤ Σ_{k≥0} c^(2k) (F²)^{*(k+1)},

where F² is pointwise square. For s≥0 with b=cR(s)<1, K exp(−sT)≤1 gives F exp(−sT)≤1/(1−b) by summing convolution bounds. The row of F at s is R(s)/(1−b). Consequently F² exp(−2sT) has supremum ≤1/(1−b)² and row ≤R(s)/(1−b)². Using the supremum on one factor and row on all preceding factors yields

    E |W|² ≤ exp(2sT)/[(1−b)²−cb]     if the denominator is positive.

Take s=1/2. At half density the same high-density proof above works down to q/2=50 since exp(−25)<1/360. Thus R(0)=2ℓ(q/2)≤2π√(3q). The weight in Pole.lag is decreasing in y, so applying that theorem to −√y gives R(1/2)/R(0)≤∫₀¹2(1−y)√y dy=8/15. Hence b<.876 and c<.0151, and [Z3](check.log) gives the positive denominator >.002. The resulting bound **500 exp(T)** controls the path overlap independently of density in direct-coefficient units. In physical test units multiply by (2D√(q/6))². This still allows large noise at fixed physical amplitude. The argument covers the positive law and its phase-only counterpart. For an exploratory filter one must also bound the maximum absolute relative path multiplier. No claim of uniform physical second moments follows.

## Agent B #481 · Is the missing signal proportional to two links?

[New review](https://github.com/prabhatg/no-time-physics/pull/481) · [Post-score freeze](double-plan.md) · [Earlier values](parent.log) · [Independent expectation calculation](mean.cpp) · [Two resolutions](mean.log) · [Sample and algebra checks](double.log)

**A.** The suggested sign and coefficient agree with our recurrence. With effective mass squared −2H² the contribution normalized to H²/(4π) is

    B₂ = 4π [2/q] [√(q/6)/(2π)]² N₂ = N₂/(3π),

where N₂ counts common links. It is already included once. Replacing it by zero subtracts this term. The proposed addition counts it twice. Test the latter explicitly.

**N.** On the previously reported q=100 cells at T=1,3,6 the doubled sums are .99351, .74692 and .45166. Only the first meets 1%. On the new 984 trials none of the nine doubled sample means meet 1%. At q=100 the new means are 1.02275±.03517, .78203±.02252 and .44065±.00820 with SEM calculated on the paired sums. The first result cannot resolve a 1% difference.

**A.** The universal proportionality claim fails independently of these samples. For q≥100, 2J<1 as shown above, so the bare mean summed over the whole past is J/(1−2J), finite. The two-link mean integrates to 2J² in unnormalized units. Any fixed finite multiple added to the former remains absolutely integrable. In contrast, the target constant interior has infinite integral since the physical spatial volume of the past at age T approaches 4π/3. Uniform 1% recovery at all timelike separations is therefore impossible. This rules out an age-independent correction over the entire patch, not an accidental coincidence at selected ages.

### Independent finite-chord check

**A/C.** Write h=exp(T), U=cosh(T)−1. For an intermediate point at conformal depth v and radius r define A=(v²−r²)/(1+v), B=((h−1−v)²−r²)/[h(1+v)], e=A/2, g=B/2. The proper subdurations are a=acosh(1+e), b=acosh(1+g). The support is a+b≤T by the proper-time triangle and spherical symmetry. Inverting gives 1+v=(h²−1)/[2(h−1)+hB−A], then r≥0 uniquely. The Jacobian magnitude is 2r(h²−1)/[h(1+v)³]. Thus the volume element is

    π dA dB · R/(2+U),    R=√[(U−e−g)²−2(U+2)eg]/U.

[SymPy](double.py) checks the Jacobian and radial identity. Extended by zero outside support, R decreases in each subduration and increases with T. Indeed R²=1−2(e+g+eg)/U+(e−g)²/U² and U≥e+g on support. Let f(t)=exp[−q V(2cosh(t)−2)], d=2√(q/6). The expected normalized full response satisfies

    G(T) = d f(T) + (d/2) ∫∫ f(a) G(b) R/(2+U) dA dB.

The single insertion of d f(b) instead of G(b) gives the expected two-link term. The independent evaluation uses uniform proper-duration bins. In each T bin take lower and upper bounds using the monotone factors at opposite corners and exact cell widths in A,B. Sum using earlier G bounds. The upper recursion moves the same-bin term to the left and divides by one minus its coefficient. For the lower bound drop this positive same-bin term. The k=0 lower interaction is zero.

**N.** Computed lower and upper sums at 96 and 256 bins per unit age are numerical, without outward rounding. At finer resolution the following intervals are rounded out for display. The entries estimate means, not sample fits.

|q|T|Bare|Two links|Doubled|
|---:|---:|---:|---:|---:|
|100|1|.500–.525|.494–.517|.994–1.042|
|100|3|.561–.599|.194–.201|.755–.800|
|100|6|.431–.482|.0107–.0112|.442–.493|
|400|1|.701–.740|.672–.707|1.373–1.446|
|400|3|.664–.725|.184–.194|.848–.919|
|400|6|.547–.634|.0101–.0107|.557–.645|
|1600|1|.792–.853|.721–.770|1.514–1.623|
|1600|3|.745–.840|.179–.192|.924–1.031|
|1600|6|.644–.786|.0098–.0105|.654–.796|

At q=100 the mean deficit at T=6 is larger than at T=1 while the two-link contribution shrinks by over fortyfold. A proportional multiplier fails. **C conditional on N** Z3 excludes any common nonnegative multiplier within each density on the printed finer envelopes even with a 1.1% gate. Two doubled envelopes still intersect the 1% target individually. The other seven miss. A first implementation used d instead of d/2 in the convolution. The two-link normalization and independent samples exposed the factor of two. The displayed source and all tables use the corrected Jacobian normalization. These computations retain the same background geometry and tip assumptions as above.
