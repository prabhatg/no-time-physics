# Inferring curvature from a diamond of unknown duration

[Exploratory plan](diamond-plan.md) · [Calculus proofs](weyl/Ratio.lean) · [Simulated observations](sprinkle.csv) · [Fit and uncertainty](score.log) · [Path tests](paths.log)

The reader gets two ordered tips and the counts N of intervening events and L of those linked to the upper tip. The background hypothesis is a homogeneous 3+1 de Sitter Poisson order, complete visibility and repeated equivalent tips. Use expectations n and ℓ. The inferred variables are dimensionless age T and H²/√ρ. A rescaling of all lengths by λ with ρ→ρ/λ⁴ and H→H/λ preserves both. The Poisson intensity is the missing absolute conversion. Neither a Planck calibration nor the selection of de Sitter among all geometries follows.

## Continuum calibration · A with P and C steps

Put Y=tanh²(T/2). Then n=4πq F(Y)/3, F(Y)=−log(1−Y)−Y. From the [row at half depth](cone.md), ℓ∼π√(6q)Y. Hence

    ℓ²/n → (9π/2) Y²/F(Y),     H²/√ρ ≈ π√6 Y/ℓ.

**P** [Cone.volume and identify](Cone.lean) integrate F(Y)/Y²=∫₀¹ t/(1−Yt)dt and bound its increase by at least ΔY/3. The ratio ranges from 9π down to zero. A ratio outside this interval is flagged. The small-Y limit is ill-conditioned in *relative* curvature. In [finite.log](finite.log) the continuum reader applied to exact finite expectations misses 1% at all three ages for q=100 or 10000. At q=10⁶ the ratios of inferred to true H² are 1.26089, 1.01103, 1.00505. The minimal tail H²/(4π) has the same relative error. This is a coefficient forecast, separate from measuring the whole wave.

## Exact finite-density identification · post-score extension

**A/C** Introduce a=S(total)/4=sinh²(T/2), b=S(event to top)/4, J(x)=log(1+x)−x/(1+x). The dimensionless volumes are 4π J/3. For a uniformly selected volume element, put Y=a/(1+a), u=b/(1+b). The radial primitive in [cone.md](cone.md) gives

    f(a,b)=[Y−u²/Y−2u log(Y/u)]/(1−u)²,
    dP(b)=3 f(a,b) db/J(a)   for 0<b<a.

At a=b the numerator vanishes. Its derivative in a, including the denominator, reduces to (1−b/a)²/(1+a)² by [Z3](shape.py). Integrate up from b. This yields a useful mixture. Draw independent U uniform on (0,1) and W with density 3(1−w)² on (0,1), set J(x)=U J(a), b=xW. Indeed x has density x/[(1+x)² J(a)] on (0,a), and at fixed x multiply by 3(1−b/x)²/x. By Poisson insertion the fraction of means is exactly

    ℓ/n = E exp[−n U J(xW)/J(x)].

**P** [Diamond.jmono, gmono, hanti, ratio, link_fraction](weyl/Ratio.lean) prove the increasing J, strictly decreasing log elasticity h=xJ′/J, strictly increasing J(xw)/J(x) for 0<w<1 and strict decrease of the mean fraction for any such coupled integrable variables at fixed positive n. The key gap x²/[2(1+x)]−J(x) vanishes at zero and has derivative x²/[2(1+x)²]. The proof of strictness in expectation does not require independent draws. Independence enters the density representation above.

**A** At a→0 the fraction tends to E exp(−nUW²) and at infinity to (1−exp(−n))/n by dominated convergence. Thus admissible means determine a uniquely and q=3n/[4πJ(a)]. The age is 2 asinh √a. Unknown homogeneous thinning replaces ρ by its retained value and leaves inferred T unchanged. Unknown selective losses, mixed ages or missing tips defeat the inference. The count pair cannot identify an arbitrary expansion law. This is an identifiability result for ensemble means.

## N · Synthetic samples with C arithmetic on the observed integers

[Sampling](sprinkle.py) uses Poisson proposals uniform in dimensionless lookback s, intensity 4πq/3, thinning by (1−exp(−s))³. A uniform ball at conformal depth exp(s)−1 gives the proper four-volume density. [C++](layers.cpp) keeps only points with fewer than four blockers, because any removed blocker has at least four nearer ones also blocking by transitivity. A slower unpruned scan agrees in the first four low-density trials per age. A passive γ=2 boost of all 8,061,443 events gives zero layer changes. The diamond restricts r+v<d. Every blocker of a diamond member lies inside. Parent count columns were compared exactly after adding the diamond. All 864 trials remain. No empty past or diamond occurred. Absolute comparisons use q only to convert event units to the simulator's true H².

| q | T | trials | Row / target | Local / target ± SEM | Continuum diamond | Finite fit bracket |
|---:|---:|---:|---:|---:|---:|---:|
|100|1|256|4.018|−4.0 ± 6.9|10.037|1.5540–1.5543|
|100|3|256|1.319|8.6 ± 17.0|1.372|1.0090–1.0094|
|100|6|256|1.173|13.7 ± 17.4|1.177|1.0105–1.0108|
|10000|1|32|2.796|−210 ± 1288|2.959|1.3552–1.3555|
|10000|3|32|1.125|−515 ± 1460|1.037|.9671–.9674|
|10000|6|32|1.057|−481 ± 1395|1.055|1.0215–1.0218|

[Code](score.py) evaluates first half, second half and pooled continuum estimates. For example the last cell gives 1.02154 and 1.08926 separately. The finite fit uses n equal to the pooled observed mean, solves J(a)=3n/(4πq′) at trial q′ and brackets the predicted link residual. Each interval bounds a fitted number, **not** sampling uncertainty. Binary comparisons fail closed on ambiguous residual signs. Only one fitted value passes 1%, four pass 10%. The predeclared continuum estimator passes 0/6 and 2/6 respectively. The design and modified estimator used the same cells.

For the past-link sum with mean m(q), the second factorial moment is bounded by [2m(q/2)]². Two simultaneous links require a void union whose volume is at least half the sum, and mutually blocking points only reduce the probability. Thus E L²≤m(q)+4m(q/2)². The log reports this conservative exposure control. Apply Chebyshev after division of variance by independent trial count. It is much too loose for a 1% guarantee. Empirical SEM values assume independent preparations, without assuming independent counts inside one. Even an unbiased row estimate has a biased reciprocal, and silent records invalidate a sample reciprocal.

## N · Propagation and reversal

[Separate plan](paths-plan.md) · [Code](paths.py) · [Recursion](paths.cpp)

Use the true C=2H² as a favorable control. The two-link term normalized to the interior tail is the number of common links divided by 3π. At q=100 and T=1,3,6 it gives .4932, .1828, .00953 against continuum .78645, .18071, .00987. Of 256 trials per cell, 4, 50, 234 have no such paths. At q=10000 the means are .8090, .2487, .01326, with 0, 2, 28 silent out of 32. The longest-age resemblance of means at low density hides a sparse estimator. The signed two-link correction reverses for C→−C, and vanishes for the conformal massless control.

At q=100 compute every path recursively with factor 1/(π√(6q)) per link and final multiplier 2πq, including a direct link when present. This is the finite discrete resolvent series divided by H²/(4π). Target one is a continuum interior comparison. The three full means are .50030±.01643, .56414±.01336 and .44213±.00809 (sample SEM). All fail both thresholds. Exchanging the tips and reversing the order changes none by more than 9×10⁻¹⁶. Reversal is a paired algebra check. It is not a source of fresh trials or an arrow of time.

Using the reciprocal of each top row instead for the two-link coefficient multiplies each realization by π√(6q)/L_past. At q=100, T=1 the result is 1.961 versus 2.090 for a cyclic exchange with another trial. Neither is calibrated. The expectations of the latter factorize, but trials coupled by the cycle do not give independent product errors. At finite density one must test calibration and propagation jointly. No quantum probabilities or bound-state poles follow from the classical response.
