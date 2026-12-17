# Does an order clock and a separate chord ruler give a mass?

[Protocol](plan.md) · [Arb and Z3](bounds.py) · [Bounds and witnesses](bounds.log) · [Replay](replay.sh)

**Conditional answer.** One measured temporal frequency and one measured wavelength leave a continuous ambiguity between the rest gap and propagation speed. Two wavelengths remove it for a dispersion affine in squared wave number. A fourth-power term passes both settings and changes the inferred speed by almost 19%. A third setting distinguishes these two hypotheses at 95% under the assumptions below. The result is a prospective concentration guarantee for already identifiable tags. We have no data or implementation of the ring detector.

## Which records are needed?

Use the [parent Dirac pair threshold](../../LAW-0228/review.md) at x=1, with the same pulse and k=.5, 1, 2. Study each separately. Normalize time by the duration T₀ of a local reference interval, carried unchanged between settings. Use spatial units defined by the null cone of the sampled order in this rest frame. In the design evaluator T₀=4π and the null speed is one. The observer does not receive these dimensionful values. Put

    A = a T₀/(2π),     K = k T₀/(2π),    W=A²,    X=K²,
    W = B + S X,       B = 4(m T₀/(2π))²,     S=c².

Here m is the one-particle rest frequency in this model and c is the mode speed in units of the order's null speed. This definition absorbs the rest energy conversion into m. A separate assumption is needed to interpret m as an inertial mass. The design has B=16, S=1. Temporal frequency a and spatial k are independent readings.

Use a homogeneous four-dimensional Poisson order on flat panels. Four marked counts in each of three settings give the following means. For the Fisher calculation use independent matched repetitions, or independent Poisson colors with λ defined after thinning. The concentration argument allows shared points and dependence. The named references are repeated with the same calibration.

| Count | Expected value | Tags |
|---|---|---|
| R | λ | reference timelike interval |
| T | λ D⁴ | two temporal tags on one inertial detector with separation D T₀ |
| L | λ ℓ⁴ | one of two equal timelike arms from a common past tip |
| C | λ ℓ⁴ H(z) | overlap of the two past intervals ending on the spatial tags |

**Clock.** The fourth root of T/R estimates D. The two phase tags are sixteen windings apart, with the first at or after t=400 in the design. Given total phase mismatch ≤.20 radians, A=(16+δ)/D with |δ|≤.20/(2π). Timing is from the interval count. The windings are marked records. Neither a prescribed coordinate time between readings nor an assumed temporal period enters the estimate.

For the specified isolated Dirac response, [the parent analytical remainder](../../LAW-0228/review.md) bounds the complex relative error by e(u), proportional to u^(5/2)/(u−1−b)^(7/2) for elapsed time u after the pulse center. This decreases on the sampled range. The tangent to a disk of relative radius e<1 gives phase error ≤arcsin(e). The summed two-end error at u≥399 is below .03452, .03637 and .04461 radians respectively. The .20 allowance therefore leaves a margin for phase tagging. It assumes unwrapped phase, correct mode isolation and a stable reference. For the curved alternative the same .20 allowance is a stipulated instrument condition. The parent remainder alone gives no such guarantee for arbitrary dynamics. A missing winding changes the inferred scale by a factor of 15/16 or its inverse. No number of endpoint counts detects that error on its own.

**Ruler.** Place the spatial tags on a transverse line, on the same rest-frame slice and on equal arm intervals of proper duration ℓ T₀. At the design point ℓ=1. The tags bracket n whole wavelengths (n=1,2,4 respectively). These integers require spatial phase marks with no skipped cycle. They do not specify the wavelength. If the arm duration and tip are fixed, the symmetric endpoints may still move outward together while their common time changes. Thus arm size alone provides no chord.

The [flat overlap inverse](../../LAW-0227/markers/README.md) for equal arms reduces to

    H(z)=z²(3−z)/(1+z),     g(z)=(1−z)/√z,     0<z<1.

Here z is normalized by the squared arm duration. H increases and g decreases on this domain. Infer z from C/L, ℓ from (L/R)^(1/4), and the transverse chord d/T₀=ℓ g(z). Then K=n/(ℓ g(z)). No phase velocity or time of flight of the propagating mode has been substituted for the wavelength. At the reference design d/T₀=1, z=(3−√5)/2, H=.2763932. Without C, scaling all chords by β and c by β leaves the temporal mode data and the arm counts invariant. Breaking simultaneity also requires a time-offset correction before the invariant spacelike gap can serve as this rest-frame ruler.

## Precision and held-out attack

Use all twelve count means, each at least λ/4 in both designs. The four-dimensional volume law fixes the fourth powers and the overlap formula. Combining Poisson Chernoff inequalities across the twelve intervals bounds all fractional count errors by

    ε=√(12 log(480)/λ),      r=(1+ε)/(1−ε)

at joint confidence ≥.95 **per design**. The exposure floor is a design condition on the means. Insufficient or inconsistent records lead to an unresolved outcome. Counts are volume samples. They are not independent wave detections. The clock ratio has multiplicative bound r^(1/4). The chord lies between r^(−1/4) g(H⁻¹(Jr)) and r^(1/4) g(H⁻¹(J/r)) in the design units, J=.2763932… . These bounds describe deviations of the direct count estimates.

For a stronger test bound *every* candidate whose means also explain the observed counts within the same tolerance. Replace r by r² in those bounds and include both signs of the possible timing bias for truth and fit. For example the frequency factor is √r(1+p)/(1−p), p=.20/(32π). [The implementation](bounds.py) brackets the inverse by bisection with Arb comparisons, then takes the outer endpoints for the squared variables. It fits the two extreme settings by

    S=(W₄−W₁)/(X₄−X₁),   B=W₁−S X₁.

Subscripts label the nominal K, with actual values constrained by records. The mass column bounds |√B/4−1| relative to the intended affine mass. The speed column bounds |√S−1|. Neither is a bound on a free non-affine fit.

| Reference mean per setting | Count duration error | Count chord error | Affine mass error | Affine speed error |
|---:|---:|---:|---:|---:|
| 10⁶ | .432% | 1.657% | 2.121% | 8.086% |
| 10⁹ | .0137% | .0522% | .553% | 1.514% |
| 10¹² | .000431% | .001651% | .506% | 1.314% |

Rounding is outward. A systematic phase allowance eventually dominates. Common bias in the rest-frame calibration, a density gradient, uncertainty in dimension and loss of a wavelength tag lie outside these intervals.

**Exact adversary.** With only the first setting, Z3 permits B=13,S=4. With both extremes it excludes a second affine fit. The curved alternative

    W=16+X+.02(X−1)(X−16)=16.32+.66X+.02X²

matches the extremes and gives 19.28 in place of 20 at the middle. Its low-k coefficient corresponds to c=√.66. Measure the held-out residual

    Δ=W₂−[(1−q)W₁+qW₄],    q=(X₂−X₁)/(X₄−X₁).

Since q decreases with X₁ and X₄ and increases with X₂, use the corresponding opposite endpoints for its bounds. The residual vanishes for an affine law and equals −.72 for the curved design. Classify on either side of −.36, the midpoint of the two nominated predictions, leaving straddling intervals undecided. At 10⁹ the full compatible ranges lie respectively within [−.3570,.3567] and [−1.0709,−.3695]. At 10⁶ the guarantee fails. The midpoint classification is specific to these hypotheses. The interval around the affine design also contains nonzero curvature. A term proportional to (X−1)(X−4)(X−16) evades even exact three-point measurements.

## Information and remaining ambiguity

For independent Poisson observations define parameters (log λ, log D, log ℓ, z). The four score gradients of log means are (1,0,0,0), (1,4,0,0), (1,0,4,0) and (1,0,4,H′/H). The information is the sum of their outer products weighted by the respective means, positive definite on the interior. For a single measured W with known X, the dependence on (B,S) occurs only through B+SX. The information has rank one. Distinct X give independent gradients (1,X) and restore rank when the other measurements identify the spatial inputs. These statements assume calibrated phase errors. Unknown bounded biases are addressed by the intervals, without a regular likelihood claim.

The transformation T₀→2T₀, d→2d, m→m/2, k→k/2 and Poisson density →density/16 preserves every count and phase law. The recovered mass and wavelengths are relative. A fundamental metric generating identical events and marks is allowed. This test adds a conditional cross-check of clock, ruler and response. It assumes stable references, equal arms, stationary recording, mode separation, calibrated winding numbers and a flat sampling law. There is no derivation here of that geometry, an absolute scale or the detector's ability to resolve these weak tails.
