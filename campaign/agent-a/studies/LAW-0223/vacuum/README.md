# The causal past changes the vacuum test

[Freeze](plan.md) · [Closure extension](density-plan.md) · [Lean](PastVolume.lean) · [Axioms](PastVolume.log) · [Solver and interval code](check.py) · [Results](check.log)

**Decision.** [Agent B #481](https://github.com/prabhatg/no-time-physics/pull/481) is right about the volume correction. With one independent Poisson event per Planck four-volume and the positive signed fluctuation model below, the target is .721 rms and the one-sided tail probability is .23545. This supersedes the [Hubble-cell comparison](../../LAW-0222/fano/README.md) for that model. Exact equality to the rms is a different hypothesis and fails. The physical coupling, rate and spacetime history remain inputs.

## Past volume

**A, analytical.** Adopt [B's parameters](https://github.com/prabhatg/no-time-physics/blob/main/campaign/agent-b/drafts/review-2026-12-14/pr480/lambda_b.py) as supplied benchmarks. Flat dust plus constant vacuum, no radiation, l=ΩΛ=.685, Ωₘ=.315, H=H₀tP=1.1776×10⁻⁶¹, positive Λ target d=2.85×10⁻¹²² in Planck units. This reference history already assumes the vacuum component. There is no independent cosmological fit here.

Normalize a=1 today and write E(a)=√[(1−l)/a³+l]. The comoving radius to here-now in Hubble units is ∫ₐ¹ db/(b² E(b)). With x=√a this is c(x)=∫ₓ¹ g(u)du, g(u)=2/√(1−l+l u⁶). Physical radius is a c/H₀ and H₀dt=x²g dx. Thus

    H₀ t₀ = ∫₀¹ x²g dx,
    V = H₀⁴ Vol(past) = (4π/3)∫₀¹ x⁸ g c³ dx = (8π/3)∫₀¹ x⁷ c⁴ dx.

**P, proved.** PastVolume.reduction derives the second integral by integrating the derivative of x⁸c⁴ with c′=−g and c(1)=0. **C, certified.** Divide into m equal cells, expand the inverse square root about each center using r=(D(x)−D(center))/D(center), D=1−l+l x⁶. Its absolute maximum is bounded by the right-end increase by convexity. Binomial coefficients in magnitude are at most one. After degree n the g error is bounded by g(center)·max|r|^(n+1)/(1−max|r|). Let ε be the largest cell bound. Integrate all polynomial pieces exactly in Arb balls including the radius from preceding cells. Error in c is at most ε. With B=2/√(1−l)+ε, error in the second integral before 8π/3 is at most 4B³ε/8. The age error is at most ε.

The independent (m,n)=(32,18) and (64,16) grids give overlapping enclosures. V=.1230803430709 ± 4×10⁻¹⁴, H₀t₀=.9509854899517 ± 2×10⁻¹⁴. These are integration bounds holding inputs fixed.

## Probabilities for one preparation

**A.** Let N=V/H⁴ be the mean count, K the draw and F=Var(K)/N. Hypothesize Λ_draw=(K−N)/N with the indicated sign and unit coupling. Then σ=√(F/N). This centers on the supplied geometry. Taking F/√N directly is a different amplitude prescription. Neither an rms by itself nor a deterministic positive inverse square root gives a signed probability distribution.

**C under a Gaussian law.** Φ denotes the unit normal CDF. For z=d/σ, P(positive)=1/2, P(Λ≥d)=Φ(−z), P(|Λ|≥d)=2Φ(−z), and P(.9d≤Λ≤1.1d)=Φ(−.9z)−Φ(−1.1z). The exact point probability is zero. The band is a forecast convention, unrelated to measurement errors.

| Volume | N | σ at F=1 | z | Upper | Two-sided | Signed 10% band |
|---|---:|---:|---:|---:|---:|---:|
| Hubble cell | 5.20007×10²⁴³ | 1.38674×10⁻¹²² | 2.05518 | .019931 | .039862 | .020292 |
| Causal past | 6.40026×10²⁴² | 3.95277×10⁻¹²² | .721014 | .235450 | .470901 | .044342 |

Only the Hubble-cell two-sided comparison crosses the .05 tension threshold. **Fano caveat.** The [prior chart bound](../../LAW-0222/fano/README.md) |F−1|<.00005605 was for certain large flat diamonds. Transport to an expanding light cone is a separate hypothesis. If transported with a Gaussian approximation, the upper probability lies within .23545±.000007. The Poisson value F=1 holds directly in the curved past under the independent process assumption. No Gaussian assumption follows for the primitive chart.

**A/C, independent Poisson comparison.** For K Poisson of mean N, the same rounded numbers follow without imposing a Gaussian law. Put h=1/√N, k=⌊N⌋, θ=N−k, J=⌊50/h⌋. The log ratio of masses at k+j and k is minus the oriented sum from i=1 through j of log(1+(i−θ)/N), reversing the sum over j+1 through 0 for j<0. For |j|≤J, each argument perturbation has magnitude at most 51h. Replacing log(1+u) by u costs ≤u² for |u|≤1/2 by integrating the derivative. The linear sum differs from (jh)²/2 by ≤25h. Thus the weight relative to exp(−(jh)²/2) differs multiplicatively from one by factors between exp(±10⁶h).

Outside the grid the Poisson tail is ≤2exp(−49²/3) by exponential Markov with the quadratic Chernoff bound. The normal tail is smaller. On the grid the rectangular integral error for exp(−x²/2) over any interval is ≤4h by monotonicity on the two half axes and endpoint cells. Shifting by θh costs another 2h. Normalizing by the sum, whose h-scaled value exceeds 2, gives a conservative probability error ≤4·10⁶h+100h+20exp(−49²/3)<10⁻¹¹⁰ by Arb. This covers sign, both tails and band. An exact atom requires N(1+d) integer, and even then its probability is below h by the same normalization. The target is supplied rounded, so no exact atom is inferred.

## Third moments and histories

**A/P/C.** An infinite third moment of K survives in the positive tail of the centered linear proxy, since K−N≥K/2 when K≥2N. It precludes an exact Gaussian on that finite window. This statement transports to a curved model only if the third moment does. Poisson itself has finite moments. Even specifying divergent third and F=1 leaves sign and target probabilities open. Here are two explicit nonnegative integer count rivals.

Let Y have mass 1/(8j⁴) at each positive integer j, mass ζ(3)/8 at −1 and the balance at zero. Its mean is zero and variance (ζ(2)+ζ(3))/8. Let Z have mass 1/3 at 2 and 2/3 at −1. Mix Y with Z or with −Z equally to form U. Both have zero mean, common variance v≈1.177937 and infinite third moment. Set b=⌈√N⌉ and draw independent Bernoulli variables B of mean θ and I of mean p=(N−θ(1−θ))/(b²v). Then K=k+B+b I U has mean N and variance N, with nonnegative support at the given N. Since h<10⁻¹²⁰, |pv−1|<10⁻¹¹⁰. Its upper tail at d equals p P(U>0), yielding .198917 and .340407 respectively by Arb. These examples establish single-window ambiguity. They do not construct two stationary causal processes. PastVolume.rival also verifies the general two-point mean and variance identity.

Nested Poisson pasts at two epochs, means m≤n, share the earlier count. Independent increments give covariance m/(mn)=1/n for the two signed proxies (P for simplification), correlation √(m/n). A draw today is not a sequence of independent epoch draws. The calculation omits stress conservation, compensating energy exchange, backreaction, conditional observer selection and the stochastic evolution of the geometry.

## Dimensionless closure test

**Exploratory A/C.** If one instead requires the observed background Λ=3l H² to equal **one** rms at F=1, the dimensionless condition is

    3 l √V(l) = 1.

H cancels by Z3. The left side increases strictly on 0≤l<1 since g increases pointwise for x<1. Continuity follows on every compact subinterval by uniform boundedness. At .685 the ratio is .7209517, with the small difference from .721014 due to rounding of d. Arb bracketing gives a unique solution in (.787014,.787089). This excludes the deterministic closure at the benchmark while leaving a stochastic realization plausible. A free intensity or fluctuation amplitude changes the equation.

Both cosmic duration and spatial length are background inputs here. Counts probe four-volume under the specified calibration. A fundamental metric remains possible. See [replay](replay.sh) for verification with the parent Lean and Python environment.
