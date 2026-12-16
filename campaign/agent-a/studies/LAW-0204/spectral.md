# Which stress spectra can also be the causal wave response?

[Forecast](plan.md) · [Lean](Scales.lean) · [Algebra](algebra.py) · [Gravity certificate](gravity.py) · [Numerical enclosures](gravity.log) · [Independent band calculation](rival/README.md) · [Bridge challenge](bridge.py) · [Moment test](positive.py)

## Sign and scale

**Analytical assumptions.** Compare the conserved transverse traceless stress response to a weak external metric on flat four-dimensional spacetime. Use its spacelike Euclidean continuation, Q=k², c=ℏ=1. The free tower, conventions and improvement couplings come from [LAW-0203](../LAW-0203/stress/README.md). Write X(Q)=A(k)/A(0), with B₀=8π² A(0)=8 log(2)/3 in these units. For the generalization assume a positive Hilbert space, a Hermitian conserved stress operator, a stable translation-invariant vacuum, the relativistic spectrum condition, conventional analytic continuation and a dispersion relation with the stated subtractions. In a transverse traceless polarization the cut is a sum of squared vacuum-to-state amplitudes times positive phase space. Divide by positive powers of timelike invariant t to obtain the density ρ below. Distinct final states add. Interfering terms within one matrix element need not add positively. A change of interacting theory need not increase the old density.

If the high-energy density tends to a constant, that constant is nonnegative. It fixes the magnitude of the negative Q log Λ² term in 8π² A. At a conformal fixed point this is proportional to the stress norm and the Weyl anomaly c. See [Gillioz, Lu and Luty](https://arxiv.org/abs/1801.05807) for a related positive sum rule. Unitarity by itself does not guarantee a UV fixed point, a nonzero asymptotic constant or even the existence of a simple logarithm. The positive norm is an input to the algebra. **Proved** strictLog, positiveSum, cut, tower in Lean for finite common-denominator weights. **Certified** by Z3 for the real pointwise signs. Passing to a nonnegative measure uses ordinary integration outside Lean.

**Direct derivation.** Write x=m², a=v(1−v), u=(1−2v)², and g=(x+aQ)log(1+aQ/x)−aQ. The inherited integrand [S u+D(1−2u)]g has a Dirac weight of both signs. Positivity before the v integration would be incorrect. Twice subtracting gives

    g = ∫[x,∞) ds (s−x)(aQ)²/[s²(s+aQ)].

This follows by two derivatives and zero value and slope at Q=0. Put s=at, b=√(1−4x/t), z=|1−2v|. The inner moment is the integral on 0≤z≤b of (S z²+D(1−2z²)) (b²−z²)/4. [Exact checks](algebra.log) yield

    ρ(t)=Σ_{4x≤t} [S b⁵+D b³(5−2b²)]/30
    X(Q)=1+αQ+R(Q),   R(Q)=∫ ρ(t) Q²/[B₀ t(t+Q)] dt.

The limit is (ΣS+3ΣD)/30=25/2. This gives the 1:3 complex-scalar to Dirac ratio, twice their free c coefficients in these units. The **finite** difference depends on thresholds, not only on this limit. A gapped spectrum with finite moments gives

    p(k)=X(4Q)−4X(Q)+3=12Q² ∫ ρ(t)/[B₀(t+Q)(t+4Q)] dt.

This expression is finite also for a bounded gapless density at the origin, even if R needs an infrared subtraction at a nonzero reference. Z3 checks strict monotonicity per t>0. With fixed B₀ the addition of an independent positive cut cannot lower p. With a gap t≥g and ρ≤C, p≤4C Q log[(g+4Q)/(g+Q)]/B₀ by integration. At k=.25 the remaining .05 budget allows at most 342 extra unit-mass complex scalars or 68 Dirac fields separately with B₀ held fixed. At k=.5 one would need at least 8.87846 times the normalization just to dilute the original curvature. That changes measured G.

**Proved and certified minimax algebra.** At one pair the errors are R(Q)+αQ and R(4Q)+4αQ. Their largest absolute value is at least p/5, attained for α=−[R(Q)+R(4Q)]/(5Q). Hence the 1% gate is p=.05. The primary lower wave is .285300414267 in mass units, or .526011500859 in unreduced Planck units, with α≈−.175357. The upper wave is twice this. A literal p=.01 would instead give .35023209 Planck units, and the single-wave zero-slope convention .65113741. The [independent band test](rival/README.md) uses one pair of slopes over a continuous band and finds a different upper reach. None measures actual counterterms.

**Certified intervals.** The signed coefficient of Qⁿ for n≥2 in B₀R is

    (−1)ⁿ Beta(n+1,n+1) Σ [S+(2n+1)D] x^(1−n) / [n(n−1)(2n+3)].

This follows by integrating the log series. For Q≤1 successive magnitudes decrease by the factorial ratio, x≥1/2 and the displayed rational factors. The first omitted term bounds the tail. Arb brackets roots to 10⁻¹⁵ in k and independently integrates the original logarithm including the largest wave. Output decimals truncate downward. The small-k coefficient p/k⁴ tends to 7.79055322. The k=.5 result is .44392331348164 rounded. The k⁴ law is an infrared expansion.

## An obstruction to identifying the two kernels

**Exploratory analytical argument with certified finite tests.** Identify the normalized shear X with the minimal averaged causal inverse D(Z)/Z, Z=L²Q, at any finite L>0, allowing polynomial differences. This is a particular direct common-response hypothesis. The [Laplace representation](boost/README.md) determines D=h(1−I), h=4/√6. The [Mellin coefficients](wave/form.py) start with

    D(Z)/Z = 1 + [3h/(4π)] Z log(Z/4) + O(Z).

Thus the paired difference starts with (3h/π) Z log 4. It cannot equal the gapped tower's O(Q²) difference arbitrarily near zero. A gapless addition could change this infrared argument.

**Test independent of the mass gap.** Multiply X by Z². In rescaled spectral variables each cut contributes a positive factor times Z⁴/(t+Z), equal to a cubic plus t⁴/(t+Z). For equally spaced positive arguments Zᵢ=(1+i)d take the signed difference Σ(−1)ⁱ binom(m,i) Zᵢ²X(Zᵢ). For m≥4 greater than the polynomial degree in X plus two, this must be nonnegative. Indeed the corresponding difference on 1/(t+Z) is m! dᵐ/∏(t+Zᵢ), by successive subtraction. Apply the difference before removing the spectral cutoff. This avoids integrating individual divergent polynomial pieces. Equivalently one can start with a subtracted dispersion law at nonzero momentum.

For the proposed BD identification Z²X=ZD. Put w=4√C Y u/Z in the [positive representation](boost/README.md), C=π/24. The bounds 1−w²≤exp(−w²)≤1 give

    0 ≤ 8π/Z² − I ≤ 640π²/Z⁴,

using E Y²=6, E Y⁴=120. The linear term drops out. Since Σ(−1)ⁱ binom(m,i)/(1+i)=1/(m+1), the difference divided by h is at most

    −8π/[(m+1)d] + 640π² 2ᵐ/d³.

Every fixed finite polynomial cap therefore fails at sufficiently large d if equality extends to all spacelike momenta. For constant and linear freedoms a much lower finite witness suffices. [Arb results](bridge.log) at m=4 give a positive sign at d=.5,1,2,4,8 and **−.025541251545** at d=12. The five arguments are 12,24,36,48,60. Independent worst-case relative error in each unshifted X must be below 2.765×10⁻⁵ to preserve that sign. Choosing a larger local polynomial changes this particular five-wave test. A finite effective band, several different matter responses with one shared scale, nonlocal counterterms or a different coupling to stress are still open.

## Can a positive mixture work instead?

**Exploratory follow-up, proved finite variance inequality and certified coefficients.** Suppose X=E[t/(t+Q)] with a probability measure on positive t, permitting t=∞, no Q² or Q⁴ contact, finite inverse moments. Then R₂=E[t⁻²] and R₄=E[t⁻⁴] in the expansion in Q. A gap t≥2 gives R₂≤.25. Even dropping the gap, the mean squared deviation gives R₄≥R₂². Lean centered checks the finite cleared inequality. The tower needs R₂=.6492127684 and R₄=.0071565558, far below .4214772187. This stricter normalization is **additional** to positive stress dispersion.

The extremal single pole t=1/√R₂ gives mass 1.11404629. It matches the first curvature, predicts the minimum possible fourth coefficient, and gives a paired shear difference reaching .05 at .56826595 Planck units. With its own fixed slope the single-wave 1% reach is only .20643269. Its QX is increasing and concave, so the [strip obstruction](boost/README.md) still applies. This alternative changes the ultraviolet log. It cannot keep the complete spectrum. [Certificate](positive.log).
