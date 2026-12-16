# A local intervention detects the missing paths

[Forecast](plan.md) · [Third-hop extension](follow.md) · [Lean](Probe.lean) · [Arb, Z3 and quadrature](test.log) · [Replay](replay.sh)

**Physical challenge.** Calibrating the full endpoint response at every propagation order leaves intermediate events unconstrained. In the collinear model an intervening spatial fringe has normalized amplitude 1. The common continuum prediction has magnitude at most **49/143**, and is about **−.12115** for unit mass. A stronger support test excludes any single Lorentz-transformed integer lattice, including arbitrary signed marks, from exact agreement for all local insertions.

## A response to a third instrument

Take the [previous off-diagonal kernel](../../LAW-0215/shells.md), tower units and metric (+−−−). With σ the squared interval and r=√σ on the future sheet,

    K=−d δ₊(σ)+f(r) θ₊(σ),    d=M₂/(2π),    M_j=∫t^j dμ,
    f(r)=∫t^(5/2) J₁(r√t)/(4πr) dμ.

Assume positive squared masses t≤1 and a nonzero positive finite spectrum. On 0≤σ≤1 the alternating Bessel series for J₁(z)/z starts with 1/2−z²/16 and has decreasing terms for z≤1. Thus

    7 M₃/(64π) ≤ f(r) ≤ M₃/(8π) ≤ d/4.

Probe the retarded response to a multiplicative scalar gate at y. For a fixed source at zero and receiver at X, the reading is the signed amplitude

    A[J] (X)=∫ K(X−y) J(y) K(y) d⁴y.

Operationally this means a single local insertion between two off-diagonal transmissions, for example the first variation in a feedback experiment φ=K(source+λJφ). The predicted reading is the coefficient of λ. Removing the diagonal contact requires calibration. Assume a fresh reproducible source, phase-sensitive detection, and a preparation independent of the pattern J, with each signed mark used unchanged. For a test on averaged path measures, the formula at fixed X denotes a density in endpoint volume, or a limit of localized sources and receivers. It does not condition a random lattice on containing two preselected exact points. The three-instrument test resolves information lost by multiplying kernels without an intervening setting.

## Interference and gauge transport

Set X=(T,0) with T=1. In its rest frame choose J=cos(2πq y_z/T) and divide by A[1]. No collinear path leaves the spatial origin, so any calibrated collinear joint response gives 1 at every q. This requires the calibration cancellations to hold pathwise or before summing paths at each distinct y. Cancellations coming only from integrating y could be broken by the setting.

**Analytical.** The two-null contribution for J=1 equals N=πd²/2. A shell at time u contributes radial integral 2πu, and the other delta fixes u=T/2 with Jacobian 1/(2T). The directions are uniform. Normalized by N, the modulated two-null term is the angular average sin(πq)/(πq). At q=1 this vanishes by [Probe.fringe](Probe.lean). Each mixed term is bounded by d(d/4) times ∫₀^{T/2}2πu du. The interior pair is bounded by (d/4)² times the diamond volume πT⁴/24. Relative to N these bounds sum to T²/4+T⁴/192. [Probe.contrast](Probe.lean) proves at T=1

    A[1]/N ≥ 143/192,     |A[J]/A[1]| ≤ 49/143.

At |q−1|≤.05 the additional absolute null term is at most 1/19 by |sin x|≤|x|. [Arb](test.log) gives a cap below .414. Finite source and receiver extent needs separate profile calibration.

**Gauge control.** Dress each straight edge with the Wilson phase of an external potential A₀=E z and return along the direct reference segment. The closed triangle phase is eE T y_z/2, so the even component agrees with the scalar fringe for eE=4πq/T². Pure gauge cancels on closing the loop. Taking an SU(3) diagonal background with generator diag(1,−1,0) and the same phase on the first component gives normalized trace (1+2 cos)/3, so the absolute normalized response at q=1 is ≤.561772 versus 1. The reference segment compares phases and carries no backward signal. Endpoint gauge covariance follows by cancellation of vertex frames. This is prescribed parallel transport with no matter backreaction. A full covariant charged Green function in the applied field could change its modulus too. Neither the gauge normalization nor a local action follows.

**Numerical unit-mass check.** Put h(s)=J₁(√s)/√s and S(v)=sin(πv)/(πv). For T=1, relative to N the two mixed terms together and interior term are

    −4 ∫₀^.5 u h(1−2u) S(2qu) du,
    4 ∫₀^.5 du ∫₀ᵘ s² h(u²−s²) h((1−u)²−s²) S(2qs) ds.

Symmetry between the two halves of the diamond gives the second factor. Gauss–Legendre orders 12, 24 and 48 agree to the displayed nine places. At q=0 the total agrees within 10⁻¹² with J₀(1) obtained by differentiating the unit squared mass resolvent, G*G=−∂ₜG. This is a numerical check of the reduction.

| q | Normalized unit-mass amplitude |
|---:|---:|
| 0 | 1 |
| .95 | −.065397251 |
| 1 | −.121150683 |
| 1.05 | −.170730073 |
| 2 | .001958978 |

A calibration rival puts fraction .56057534 of the middle events on the two axial null tips z=±T/2 at u=T/2 and the rest at the center. This matches both q=0 and q=1 with a fitted anisotropic apparatus but gives 1 at q=2. This rival tests the information in a single fringe only.

## A finite window even without collinearity

Use J=1 on 1/4≤y⁰≤1/3 and |y_space|≤1/8, zero elsewhere. Allow 15/16≤X⁰≤17/16 and |X_space|≤1/16. Both steps are strictly timelike, unequal and have squared lengths below one throughout this patch. [Probe.early](Probe.lean) proves the inequalities, using |X_space−y_space|²≤9/256. No pair of null or common-unit timelike steps can enter. [Z3](test.py) rejects that support and admits the center midpoint control. An unrestricted integer lattice can reach the patch, for example at X=(1,0) by time steps of lengths 1/4 and 3/4.

The continuum reading is at least the volume (4π/3)(1/8)³/12 times (7 M₃/(64π))². The [photon contribution](../../LAW-0215/links.md) alone gives M₃≥1/(12B), B=8 log(2)/3. The [Arb bound](test.log) exceeds 1.67×10⁻⁹ in tower units for the 91-group input, and 8.26×10⁻⁷ for the unit mass. This inequality persists for normalized nonnegative endpoint smearing supported in the stated region. Detectability at that level is unestablished.

## General obstruction for a common integer lattice

**Analytical with Lean measure step.** Let the two displacements be a,b. On the early patch the ratio a²/b² is rational in every lattice realization, even with random spacing, thinning and arbitrary hops. Lorentz transformations preserve the integer quadratic form times the same r². [Probe.ratio](Probe.lean) removes that factor. In continuum volume each fixed ratio has zero measure. For instance, fixing b and the spatial part of a leaves at most two possible times for that ratio. The continuum density on this patch is strictly positive. [Probe.impossible](Probe.lean) applies countability to separate the two integrals using the indicator of the complement of the rationals, allowing signed weights. The proof needs no positivity of the order amplitudes.

This indicator is an ideal support argument. If the averaged joint kernels are locally finite signed measures with integrable absolute variation, equality for all smooth compact source, insertion and receiver tests would imply equality as measures, by uniform density of sums of products on compact boxes and regularity. Hence some smooth test must separate them. Arbitrarily fine rational approximations prevent inferring any universal finite resolution for unrestricted integer steps. Limits of singular measures can be continuous. The exclusion assumes a single lattice for both displacements. Resampling independent kernels, introducing additional continuously distributed sites, or replacing multiplication by a nonlocal gate changes the tested law.

## A test for null paths with memory

For three successive pure null displacements a,b,c in the continuum, restrict each depth to [1/2,1]. Conditional on b the two invariants (a+b)² and (b+c)² have identical independent atomless laws, by varying the angular cosines. Exactly half the absolute null weight has the first larger. A rule enforcing equal adjacent inner products gives zero. For any common integer lattice the ratio is again rational away from a zero denominator. The same countability obstruction applies to the pure null sector with the known overall minus sign removed.

For a finite test permit each squared length in [0,.01], retaining the depth cuts and requiring (a+b)²−(b+c)²>1/2. The pure null weight per hop has magnitude L=3πd/4. The subset with spatial cosines cos(a,b)<−1/2 and cos(b,c)>7/8 passes for all allowed null depths ([Z3](test.log)) and carries 1/64 of the absolute triple null weight. The smooth contribution per hop has absolute mass at most L/400 by integrating shell volume 2π√(u²−σ) dσ du with |f|≤d/4. Hence the total signed selection remains negative with magnitude at least

    L³ [1/64−((1+1/400)³−1)] > .00810623 L³.

This finite test excludes a channel enforcing equal adjacent pair invariants on all its contributing triples. Extra timelike paths could imitate it. Resolving it requires tagging intermediate displacements, or reconstructing the joint measure from a family of settings.

All times, lengths, fields, phase standards, gate supports and response calibrations here require background inputs. The order provides sequence and path labels. A fundamental metric with the same records remains possible. This independent physical audit used the parent's proposed mechanism, LAW-0215 normalization and Agent B review #465. It uses no new measurements.
