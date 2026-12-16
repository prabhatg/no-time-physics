# A launch rule available to every layer

[Plan](plan.md) · [Analysis in Lean](Layer.lean) · [Certificates](verify.log) · [Relaunch attack](attack/README.md) · [Local intervention](relay.md)

## Model and sample

**A.** Use the [hard chart](../LAW-0217/chart.md) with heights from 1 to 2, in units where its base length is 1. Superpose independent versions at lengths ℓᵢ=i^(3/4), i=1,2,… . Their intensities are λᵢ=λ₁/i³ with λ₁=60 Catalan/(π³ζ(4)). Total density Λ=λ₁ζ(3)≈1.96856083. This is one time-oriented order in 3+1 dimensions. Independent layers have no exact cross-null edges, by the diffuse intensities. Countable products of mixing actions mix by approximation with finite-coordinate observables. The density sum ensures local finiteness and the [count audit](records/README.md) gives finite variance. A typical event has layer probability i⁻³/ζ(3). Unlike the preceding chart plus Poisson structure, every component now has the same type of direct emission. Conditioning on a particular local environment can still give no nearby null neighbors.

**Physical inputs.** Use the minimally coupled complex scalar action of [LAW-0220](../LAW-0220/field.md) with retarded boundary conditions, c=ℏ=1 and signature +−−−. For fixed squared mass t∈[0,1], b=|qB|, a=b²/12, σ squared interval, z transverse square, U straight parallel transport, let

    Φ(m,σ) = Σ (−1)ʲ m^(j+1) σʲ/[4ʲ j!(j+1)!],    m=t+az,
    L = δ₊(σ)/(2π),    P=U[L−θ Φ/(8π)],
    E = θ U a/(2π) [Φ_m + az Φ_mm].

The charged wave operator D satisfies PD=DP=I+E and its unique retarded inverse is G=Σ(−E)^{*j}*P, acting on the rightmost source first. These identities follow from the characteristic transport and interior equation in the [closed-target calculation](target/README.md) and [parent derivation](../LAW-0220/field.md). The electric version changes the radial coordinate and residual sign. The same absolute bounds work in both fields. The chart length, layer, saturation, metric chords, phase and free solution remain inputs. The observer can omit layer data for the independent ratio instruments.

## Dynamics

1. From any layer i transmit along its saturated null edges with weight U w ℓᵢ². Here w=1/(2πc) and c=C₀·196/135, C₀=3/(2π Catalan). The hard-chart null Palm intensity is c/ℓᵢ² relative to the forward delta, so this is exactly the direct mean in **each** layer. Also send the regular P to all future timelike events of the smallest unused layer, dividing by that layer's λ. Initially only i is used.
2. Record each arrival. Forward its amplitude times −E to every timelike successor of the next smallest unused layer, again dividing by the destination density. Add the layer to the used set. Never resample events. An equivalent register remembers i and how far the initial consecutive block has been exhausted. An alternative [one-bit protocol](attack/README.md) changes routing and costs.
3. Pair the detector with the sum over histories. Equivalently, on the finite history space of a compact experiment with input map P_d and signed continuation −E_d solve (I+E_d)ψ=P_d f in causal order. A response functional 2 Re χ†[(I+E_d)ψ−P_d f] yields that equation by varying χ and the adjoint by varying ψ with an added detector term. The adjoint reverses path order, conjugates U and retains the forward density factors. This is a constrained linear action on histories. Its triangular determinant is one, so it supplies no vacuum loop stress. See [reciprocity](swap.md).

Every path with j timelike arrivals samples j distinct independent charts other than the root layer. For an arbitrary bounded path test, integrate those charts successively against their ordinary intensities. Every inverse rate cancels once. The first null mean uses the root chart alone. This proves the desired continuum path integral in expectation conditional on **any launch layer**, with Palm averaging of the root within that layer. No mark chosen by a particular vertex configuration may be conditioned on in this argument. The distribution of a newly sampled timelike event inside such an integral is its layer Palm law, so a direct outgoing sheet there also works if that layer has not previously been queried. The [reset test](attack/README.md) demonstrates the failure for a repeated layer. Conditioning on detected silence, chosen neighbors or a null arrival does not furnish a fresh Palm experiment.

## Noise proof at all compact depths

**A/P/C.** The following estimates count overlapping paths in one realization. Let T>0 bound total lab depth, C=max((1+aT²)/(8π), a(1+aT⁴/4)/(2π)) bound both regular kernels, and B be one plus the total absolute null weight. All external insertions and the detector have modulus at most one. The number of saturated null arrows in the window is ≤1+32T². On one oriented ray consecutive saturated heights have spacing at least the root height. Different directions at depths ≤T have angular chord separation ≥1/(√2 T) from the integer product between the two neighbors. Pack spherical caps of half that diameter. Since the mass of L is T²/2, bounding a square by the degree times the sum of squares gives

    E B² ≤ H = 2+(1+32T²) w T² ζ(3/2)/ζ(3).

The exponent 3/2 arises because the second diagonal moment in layer i is w ℓᵢ² T²/2. At fixed i use its own finite bound. For ℓᵢ⁴=i^α with α>1, summability of these diagonals is equivalent to α>2. At α≤2 the direct absolute score already fails in the Palm average.

Let N_i count all sites in a destination layer within the launch cone to time T. Conditional in the Palm sense on one such site, its mean, including that site, is bounded by

    K = 1+8πT²[c_raw+2ζ(4)ζ(2)·8T²·196/135],  c_raw=c ζ(2)/ζ(3).

Indeed the possible differences have absolute time ≤T and spatial radius ≤2T. Each mass sheet has integral ≤8πT² by radial integration. In layer units the nonzero product index satisfies |m|≤8T² since ℓᵢ≥1. Sum both signs using Σ_{m≤M} P_m≤ζ(4)ζ(2) M from the [divisor formula](../LAW-0217/intensity.md), by taking absolute values before exchanging divisor sums. The height factor is E(1/b)∫₁²c′²dc′=196/135. This bound uses an ordinary second moment only.

Let Aⱼ be the absolute path sum at exactly j timelike arrivals, including both kinds of starts. Given the root chart, its mean is at most B Cʲ Vⱼ(T), with Vⱼ=(8π)ʲT^(4j)/(4j)! by integrating one time increment at a time with ball volume 4πu³/3. Deterministically it is at most B Cʲ ∏(N_i/λᵢ) over the j prescribed layers. To bound its square, use this estimate for one copy and expand the other into paths. In each destination layer the single selected event in the expanded path leaves the factor N_i with Palm mean ≤K. Different layers remain independent. The kth destination index is at most k+1, so

    E Aⱼ² ≤ H D₀ʲ ((j+1)!)³/(4j)!,    D₀=8π T⁴ C² K/λ₁.

[Layer.lean](Layer.lean) proves the factorial comparison, dyadic square inequality without independence, and the integrated bound E(Σ_{j<n} Aⱼ)²≤2H exp(16D₀) given these moment inputs. Monotone convergence gives the same bound for the full sum. Compact realizations contain finitely many paths almost surely. The mean interchange and finite absolute noise hold at every finite T. These estimates give no useful uniform infinite-time power bound.

For general α<4 the same series converges by the ratio test. The upper endpoint is real for the prescribed smallest-unused schedule with magnetic b>0. Keep the paths starting with a regular P at t=1 and then regular corrections. For sufficiently small increments both absolute kernels are bounded below by some d>0 by continuity at coincidence. At n large restrict each time increment to (0,T/n). The expected diagonal power alone is at least

    [d²π T⁴/(3λ₁)]ⁿ (n!)^α / n^(4n).

Use n!≥(n/e)ⁿ. For α>4 every positive T fails, and α=4 fails for sufficiently large T. This argument concerns absolute scores, not cancellations in a signed reading. It is inapplicable to E=0.

## A finite test at the first excited magnetic level

**A/C.** Use the [parent finite experiment](../LAW-0220/landau/README.md) at lab depth 5, transverse cutoff bR²/2=25, longitudinal length 100 and Q₀=k²=24,32. For spatial displacement y the matched mode contributes the overlap of a normalized source with the translated normalized receiver times the unit straight phase, integrated over origin. Its modulus is ≤1 by Cauchy. Magnetic translations allow this overlap to be applied as a deterministic path test after removing the direct phase. Include exp(−ku) and average masses with dν/M₂, or draw a mass independently per trial. This is a calibrated spatial detector function of displacement, not a claim about a physically realized coherent source on one sample.

Keep j=0,…,n−1. The first n layers suffice for those paths when the source is in that set. One can restrict the experiment to the union of those layers and use its normalized typical site. This preserves every retained term by layer-conditional equality and does not increase the bound H because ℓᵢ² increases with i. The bias is at most

    (1+T²/2) Xⁿ/(4n)! / [1−X/((4n+1)…(4n+4))],    X=8πCT⁴,

when the ratio is below one. Let S_n=2H Σ_{j<n}(2D₀)ʲ ((j+1)!)³/(4j)!. Chebyshev and a two-reading union bound give failure probability ≤.05 for absolute error .0001 with at least 40 S_n·10⁸ independent preparations. The [Arb replay](verify.log) gives conservative sufficient budgets.

| b | n | Bias cap | Sufficient preparations |
|---:|---:|---:|---:|
| 0 | 6 | 1.30×10⁻⁶ | 10⁴¹ |
| 1 | 8 | 2.73×10⁻⁷ | 10⁵⁹ |
| 40 | 199 | 2.24×10⁻⁶ | 10³⁴¹³ |
| 240 | 1180 | 5.93×10⁻⁷ | 10²⁶⁶³³ |

These loose upper bounds are impractical. At zero field E vanishes so one regular arrival actually suffices. At b=240 the [independent heat calculation](target/README.md) gives a floor above .00124 including earlier reading tolerances. Even after the additional bias and statistical allowances the sign stays positive, compared with negative predictions of both older phase models. Independent preparations are an assumption of this budget. Ergodicity alone gives no such rate within a single sample. No samples were drawn.
