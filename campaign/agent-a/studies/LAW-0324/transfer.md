# Does the quantum response survive on the order?

[Initial protocol](plan.md) · [Spacelike extension](spacelike-plan.md) · [Agent B extension](B-plan.md)

## A short pulse can pass while a longer-range moment fails

On a unit null square with metric −2 du dv and n fixed, sort one null rank. Put Cᵢⱼ=1 for strict causal precedence. At m=2 use K=C(I+m²C/(2n))⁻¹/2 and W the positive part of i(K−Kᵀ). For a real profile f the weak pair probability coefficient is the sum of 2m⁴fᵢfⱼ Re(Wᵢⱼ²)/n². This uses a quadratic vacuum insertion on a fixed order. The continuum reference integrates the squared Fourier profile over two rapidities with measure dθ/(4π) per particle. Use the full Gaussian for the reference, a square truncated at five marginal standard deviations on the samples. The sharp boundary and finite SJ state are differences from infinite Minkowski vacuum.

[24 independent trials per size](order.log) give retarded RMS against ½J₀(mτ) of .02354 at 100 and .00840 at 800. At 800 the four pulse responses divided by their continuum references are

| Pulse | Embedding | Ranks only | Diagonal contribution |
|---|---:|---:|---:|
| Gaussian | .944 ± .032 | .964 | .173 |
| Temporal 8 | .984 ± .039 | 1.003 | .176 |
| Spatial 8 | .992 ± .038 | 1.018 | .222 |
| Temporal 16 | 1.142 ± .062 | 1.148 | .272 |

The forecast of a mean failure above 20% at 800 was wrong. The highest frequency gave 1.677 at 100. The high-to-low temporal ratio at 800 is still 16.1% above target. The rank comparison knows both axes and a fixed total volume. Removing the diagonal would change the estimator substantially and lacks a justification here. Reweighting by the unscaled all-success law reduces the four readings by .16–.27 of target with ESS only 2.84 of 24, barely above the frozen floor. The scaled version has ESS near 24 with shifts below .00005. Neither is an intervention on the vacuum.

For a rotationally continued invariant vacuum the radial trace sum is

$$3\pi\int d^2x\,r^2\langle O(x)O(0)\rangle_c=12\pi^2\int dr\,r^3m^4 W(r)^2.$$

With continuum W=K₀(mr)/(2π), the window mr≤2 captures .741586 of the unit sum. On a finite order this is a diagnostic requiring spacelike positions, a vacuum hypothesis and an embedding. Pool real W by separation in two disjoint halves of ten hosts each and multiply their means to reduce sampling variance bias. This discards genuine between-host covariance too. All 20 bins populated. [Results](spatial.log) at 800 events use delete-one errors within halves.

| m | Sampled continuum | SJ split | SJ direct square | SJ split with continuum retarded K |
|---|---:|---:|---:|---:|
| 2 | .746 | .311 ± .007 | .369 | .310 |
| 4 | .742 | .890 ± .015 | .961 | .846 |
| 6 | .742 | .829 ± .011 | .927 | .762 |

At m=2 changing K hardly moves the discrepancy. At m=6 it matters. A finite diamond state, boundaries and resolution remain confounded. The missing tail is never filled from the target.

## One quantum entropy, two measurements

Apply [double spectral truncation](https://arxiv.org/abs/1611.10281) to the central half-side diamond. Use massless W and thresholds √N/(4π) globally and regionally, with N the relevant count. Compare [complex diagonalization](direct.py) against [real skew square](weyl.py), which uses W=(√(DᵀD)+iD)/2 for D=(C−Cᵀ)/2. They agree. The two reflected conformal profiles have F=1+.9 sin²(πu)sin²(πv)cos(6π(u±v)). At the entangling endpoints (.25,.75) and (.75,.25) one has F=1±.225. The [Weyl benchmark](https://arxiv.org/abs/2211.16430) at fixed physical cutoff predicts the shift c log(1.225/.775)/6=.076306c. The count-dependent truncation is a hypothesis for implementing this cutoff.

| n | Independent sets per profile | Flat S | Endpoint shift | Flat log d/n | Flat log b/n |
|---|---:|---:|---:|---:|---:|
| 200 | 20 | 1.541 ± .030 | −.001 ± .030 | .3843 | .6447 |
| 400 | 16 | 1.717 ± .028 | −.018 ± .026 | .3931 | .7170 |
| 800 | 12 | 1.926 ± .024 | +.001 ± .018 | .3984 | .7895 |
| 1600 | 8 | 2.066 ± .020 | −.030 ± .015 | .4014 | .8596 |

[Fit](comparison.log) uses independent flat sets and paired orientation differences. Successive c values are 1.53±.35, 1.81±.32 and 1.22±.27. The frozen inverse-square-root drift extrapolation gives 1.13±.65 propagating covariance of adjacent slopes. The drift has not stabilized. Weighted least squares with eight means and their estimated SEs treated as fixed gives common c=.904±.077 with χ²=119.53, AIC=123.53. Two coefficients give 1.526±.097 and −.213±.129, χ²=3.49, AIC=9.49. Both models include a flat intercept. The shared model fails badly. A negative estimated shift here does not establish a negative physical central charge. Only eight pairs at the largest size and the cutoff choice limit extrapolation.

An independent identical light field doubles entropy on each geometry. If the unit endpoint shift held, the 1600-event variance would suggest 11 independent pairs for a three-standard-error one-vs-two comparison using doubled noise. The observed shift fails that premise. No credible required n for a mirror detection follows. At β=1 the infinite-line CFT thermal benchmark on the same flat length 1/√2 adds .2394 nats above vacuum and has extensive thermal entropy .7405 for c=1. This is an external comparison, without a derived thermal SJ state.

Curved massless real W has an infrared additive ambiguity. Compare differences of spacelike averages at distances .05–.10 and .20–.25 inside the same coordinate region. The conformal vacuum benchmark uses −log(r)/(2π) up to a constant. At n=1600 the two orientations give .16768 and .17226 versus .17544 and .17603. Agreement in this difference cannot establish agreement in entropy.

## Which determinant?

Use the [smeared 2D operator](https://arxiv.org/abs/1403.1622) up to transpose with ℓₖ=(nε)⁻¹ᐟ². For l interior events its off-diagonal kernel is

$$B=2n\epsilon(-I+2\epsilon A),\quad
 A_{ij}=C_{ij}(1-\epsilon)^l[1-2\epsilon l/(1-\epsilon)+\epsilon^2 l(l-1)/(2(1-\epsilon)^2)].$$

Triangularity fixes ½ log|det B|/n=½ log(2nε) at every geometry. Its signed response is exactly zero. A real scalar quadratic form only sees H=(B+Bᵀ)/2. Define the damped Fresnel integral with exponent iφᵀHφ/2−δ(2nε)φᵀφ/2. Its negative log modulus up to constants uses ¼Σlog(μ²+δ²) for eigenvalues μ of H/(2nε), plus the stated extensive offset. This is a regulated Gaussian prescription, distinct from a purely retarded determinant. It changes the causal inverse.

[Tests](action.log) with 32 mirrored pairs per size give signed half-differences at n=400 and δ=.05 of −.332±.051, +.091±.075 and +.507±.164 at ε=.1,.2,.4. The inherited Liouville sign convention gives −.211806. At ε=.2 the flat additional cost per event is −.0853, −.0861, −.0872 as n rises 100→400. At δ=.25 the three n=400 contrasts change to −.095, +.091 and +.357. There is no stable common response here. The survival weights d and b themselves have no smearing length. Their intercepts are selection costs whose gravitational interpretation remains open.
