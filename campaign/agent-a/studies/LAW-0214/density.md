# A density obstruction and a sharp cost of approximation

[Initial plan](plan.md) · [Cost extension](cost-plan.md) · [Scale.lean](Scale.lean) · [Cost.lean](Cost.lean) · [Arb](cost.log)

Use the [order and gravity symbols](calibration.md) and drop the photon constraint, the rate postulate, the fitted masses and the budget in physical units. This section asks about equality as functions on positive squared momentum Q. Only the spacelike inverse is compared. Write λ=1/s, so λ² is the retained event density. All averages are positive and normalized.

## An obstruction for any finite mean density

**Analytical reduction with continuum steps proved in Lean.** For H(Q)=QX(Q), gravity obeys

    H(Q)² ≤ 2Q[H(2Q)−H(Q)].

Indeed X_g(2Q)≥X_g(Q)/(2−X_g(Q)) by the [integrated tangent](Scale.lean), and x²≤2[2x/(2−x)−x] on [0,1]. This uses no stress moments. [Two readings](score.log) at sQ=16,32 of the single order response already violate it by .000407859 in the form divided by Q². The [independent four-node certificate](shape/README.md) works at much smaller momenta.

For the order H(Q)=h E λ−h E[λ L(Q/λ)] with L(z)=E exp(−zR). Conditional on y, replacing exp(−w²) by 1 bounds the w integral by 2k²y²/z². Therefore L(z)≤min(1,12k²/z²). If E λ²<∞ then 0<M=h E λ<∞ and H(Q)→M by domination. Moreover

    Q[H(2Q)−H(Q)] ≤ h E[Qλ L(Q/λ)] → 0.

The integrand is bounded by min(Qλ,12k²λ³/Q)≤√12 k λ² and tends pointwise to zero. [Scale.envelope, mixed and obstruction](Scale.lean) prove this dominated convergence and contradiction along Q=n+1 for integer n, with f=QλL, k in that theorem equal to √12 times the physical k, and e=h∫f. The positive lower bound would instead tend to M²/2. This excludes a shared exact inverse for *every* finite mean retained density. It includes every mixture of thinnings from a fixed finite density, with no need for a sharp cutoff on the stress measure.

## A constructive exception and a failed guess

The initial shape 3/2 proposal fails. For s=b√U with U gamma of that shape and unit rate, E λ²=2/b² is finite. Correcting for the inverse-scale weight in H suggests U exponential with mean one, hence divergent E λ². The following is an exploratory construction after the first tests.

Set s=2k√U, in units where the target squared mass has mean one. Then h E λ=1. Tilting the U law by λ/E λ makes U gamma of shape 1/2. With w² independently exponential, Z=2w√U under this tilt is exactly exponential. Its integer moments are

    E Zⁿ=2ⁿ Γ(1+n/2) Γ((n+1)/2)/√π=n!

by the gamma recurrence for even and odd n. Monotone summation gives the exponential moment generating function for arguments in [0,1), determining the law. Consequently

    H(Q)=1−E exp(−Q Z/y)=1−E[y/(y+Q)],
    X(Q)=E[1/(y+Q)]=∫₀^∞ t exp(−t)/(t+Q) dt.

The last expectation uses y of density y exp(−y). This exact positive gravity measure is exponential. It is not the fitted tower. Rescale s by 1/μ for mean μ. Matching the reference infrared coefficient alone gives μ=B/P, but X(4)=.4672464, far above the historical .1255113. The predicted 1% and paired momenta are .179243 and .427371 M_P. [Arb](cost.py) evaluates the closed form 1+q exp(q) Ei(−q), q=Q/μ. This counterexample needs arbitrarily high event densities and cannot be made by thinning a single locally finite homogeneous order of fixed density.

## Sharp leading cost of a finite approximation

Let C(δ) be the infimum of E λ² for order mixtures with uniform absolute X error ≤δ on Q>0 from the mean-one exponential target. The unit of density is the square of the target mean squared mass. **Analytical theorem with Lean integral inequalities**

    C(δ) = log(1/δ)/(4k²) + O(1) as δ↓0,     1/(4k²)=3/(8π).

For the lower bound integrate H(2Q)−H(Q) from 0 to T. For the order its nonnegative integral even to infinity is

    h E[λ²/(2R)] = 2k² E λ²

by Tonelli, E y=2, E[1/w]=√π. For a single gravity mass t the integral to T is

    t²[log(1+T/t)−½ log(1+2T/t)].

Since (1+z)²/(1+2z)≥z/2 and log(t/3)≤t/3−1, this is at least t²[log(T/6)−(t/3−1)]/2. The mean-one exponential second and third moments are 2 and 6, giving the lower bound log(T/6). See [Cost.primitive and lower](Cost.lean). Integrability follows for example from the original gap being at most t. The initial looser bound log(T/2)−2 also appears in the log.

The integrated difference equals half the integral of QX on [T,2T] minus half that on [0,T]. The uniform error therefore costs at most δT², improving a preliminary 1.5δT² by retaining overlap. [Cost.cost and change](Cost.lean) prove the weighted error estimate. Substitution T=1/√δ gives

    2k² C(δ) ≥ ½ log(1/δ)−log 6−1.

For the upper bound clip U to max(U,δ). This affects mass 1−exp(−δ)≤δ and both inverses lie in [0,1]. [Cost.clip](Cost.lean) proves the corresponding integral error bound. The clipped mean is

    [(1−exp(−δ))/δ + ∫_δ^∞ exp(−u) du/u]/(4k²)
    ≤ [log(1/δ)+2]/(4k²),    0<δ≤1.

The peak density for this implementation is 1/(4k²δ). This is a feasible microscopic intensity for a single thinned process, not a proved minimum peak. Negative lower bounds are replaced by zero. [Arb intervals](cost.log) at the frozen tolerances give rounded values.

| Absolute error δ | Lower mean bound | Clipped mean | Clipped peak |
|---:|---:|---:|---:|
| 10⁻² | 0 | .601 | 11.94 |
| 10⁻⁴ | .433 | 1.150 | 1,194 |
| 10⁻⁸ | 1.532 | 2.249 | 1.19×10⁷ |
| 10⁻¹⁶ | 3.731 | 4.448 | 1.19×10¹⁵ |
| 10⁻³² | 8.129 | 8.846 | 1.19×10³¹ |

The displayed rounded endpoints are descriptive. Use the interval log for inequalities. The asymptotic law concerns ideal uniform accuracy all the way to arbitrarily high momenta. It is not an experimental resolution bound or a count of directly observed events. The transform reduction, Tonelli specialization, exponential law, clipping construction and asymptotics are analytical steps outside Lean.
