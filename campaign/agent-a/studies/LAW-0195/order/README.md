# A causal contour and a conserved flux probe

**Proved algebra and certified support.** A local coupling of the neutral Wick channel to a neutral oscillator restores exactly zero commutator at all six unrelated pairs where [LAW-0194](../../LAW-0194/order/README.md) failed. This holds on all eight orders and all unrelated pairs. **Certified rejection of the minimal charged current.** Its Ward residual has rank two on a 20-dimensional occupied real band in all 24 cases. A second current can conserve identically as a polarization probe. Its total transport across every complete cut vanishes. It cannot supply the missing electric charge.

**Certified finite result.** At 128 and 256 events the bare Wick state is incompatible with one causal split of driving and readout ports. The dressed contour admits that split without changing any of its site covariances. The additional port noise is unconstrained above. The construction uses additional degrees of freedom and leaves the state nonunique.

[Design](plan.md) · [Follow-up](extra.md) · [Lean](Contour.lean) · [Z3](guards.py) · [Ward and geometry](verify.log) · [Interval results](cert.log) · [Numerical probes](numbers.csv) · [Clock test](ruler.md)

## Earlier row, later column

Use exactly the [prior sample generator](shared.py), all four sizes in 2D and 4D, zero gauge background, BD and generalized U and C rows from the prior [witness](witness.json) with thinning .03. In a strict interval with k interior points the layer value is

    Bᵢⱼ = ε Σᵣ bᵣ binom(k,r) εʳ (1−ε)^(k−r) .

The diagonal is −1. All other entries vanish. Write G=B⁻¹, A=(G−Gᵀ)/2, K=2iA, S=|K|/2 and W=S+iA. W is the positive part of K. At zero field the neutral Wick covariance of two independent flavors is C=W∘W, a Gram product. At nonzero field the gauge invariant choice would use W∘conjugate(V) where V is the negative part taken positive. No field continuation is tested here.

Use the **Gaussian** closed-time-path equations. They close the first two moments only. The two channels are a neutral field with Wick covariance C and an independent neutral copy of the same scalar with covariance W. Their strict retarded parts are T and U, respectively the strict upper triangles of 2 Im C and 2 Im W. The bare Wick commutator is itself state dependent. Transitivity and triangular inversion give T−Tᵀ=2 Im C and U−Uᵀ=2 Im W. Mix the channels point by point with unit strength in the chosen normalization. With D=diag(T,U) and V₀ the block swap, the retarded solve is (I−DV₀)⁻¹D. Its advanced partner is its transpose. The symmetric noise is the congruence of diag(Re C,S) by (I−DV₀)⁻¹. Thus the first channel has

    H=(I−TU)⁻¹,    J=HT,    F=H C Hᵀ + J W Jᵀ.

The feedback uses just the retarded parts. Symmetric fluctuations propagate through those same solves. F is positive. The [Lean identity](Contour.lean) applied to H−JU=I and its transpose gives 2 Im F=J−Jᵀ. Since TU is strictly triangular the inverse is a finite sum of powers. Every product respects the order by Contour.causal and sums preserve the same zeros. In particular (2,15) in 2D and (1,19) in 4D at N=128 are unrelated, hence the six violations now vanish identically. The [interval checker](cert.py) verifies an actual change max|J−T|>10⁻¹² in all twelve small problems. This is a finite causal feedback, with no stationary pole inferred.

## Occupied charged band

**Certified.** [verify.py](verify.py) checks the seven-decimal order geometry. In a saturated-path completion of B a gradient of the link phases telescopes. For the bare Hermitian hopping (B+B†)/2, the gradient vertex at the middle interior site v is proportional to i[Eᵥ,B+Bᵀ] with Eᵥ the coordinate projector. Pick the first twenty independent columns of G−Gᵀ by elimination modulo 2000003. Put them in P. On those real test ports every nonzero real combination has strictly positive W noise because it lies in the range of K, hence outside its kernel, and its noise is the quadratic form of |K|/2. The band need not be invariant. The separate invariant-subspace obstruction from LAW-0194 is retained.

The checker reconstructs B from rational Pascal recurrence, verifies BG=I modulo the prime and computes rank P=20 and rank Pᵀ[Eᵥ,B+Bᵀ]P=2. The modular ranks are lower bounds and the difference of two outer products has rank at most two. All modular dot products use exact integers below 2·1024·2000003² < 2⁵³. The tested contour closes a neutral susceptibility. It leaves the charged input and its failed vertex unchanged.

## Causal split of a flux current

Choose two distinct two-cover paths from s to t. With incidence sign +1 on one and −1 on the other they form a circulation c. The gauge-invariant probe is the linearization of the sine of the relative holonomy. Its link current is c times a scalar port observable. The [Lean Ward cancellation](Contour.lean) holds for every gradient and includes indicator potentials on arbitrary subsets. Thus the same test that proves conservation excludes net charge transfer across a cut. The orientation is an input for each selected probe.

To demand a strictly causal response even for links at opposite ends of extended probes, write the site observable φᵢ=Pᵢ+Qᵢ. Demand vanishing commutators within each family and [Pᵢ,Qⱼ]=iJᵢⱼ times the identity. A diamond reads P_t+Q_s. Its commutator with a second diamond is i(J_{t,s′}−J_{t′,s}). Only completed drives before subsequent departures can contribute. Multiplied by the two circulation vectors this gives an exactly transverse link response in both arguments. Distinct choices of paths are separately selectable, with no assertion about the sum over degenerate orientations. The positive-noise test below is necessary to realize these as Gaussian observables.

**Bare obstruction.** W and its conjugate occupy opposite spectral halves, so C times the all-ones vector is diag(W Wᵀ)=0. In a positive covariance every null observable must have zero cross-covariance with every port. A split with bare T in place of J would require Tᵀ1=0. In each small problem [Arb](cert.log) gives (Tᵀ1)ᵀ S (Tᵀ1)>10⁻¹⁰. This failure concerns the specified full set of site ports, including sites outside selectable diamonds.

**Dressed construction.** Remove isolated events and group events with identical past and future into twin classes. Differences inside classes are killed by A because B acts as −I on them from both sides. S and W kill them too. The Wick and retarded matrices have identical rows and columns within each class since twins are unrelated. Thus the omitted subspace is killed from both sides by C,T,U,J and F. On one active representative per class, the interval verifier checks invertibility of the restriction of C plus the all-ones matrix divided by 1000. This leaves only one Wick null direction on vectors constant within active classes, namely the constant on all active sites. The lower bound above lifts that direction in C+TWTᵀ. H is invertible and preserves this decomposition. Consequently F is strictly positive on the active class subspace.

In the (φ,Q) coordinates take the block covariance with diagonal F, tI and off-diagonal iJ/2 and its adjoint. For t>0 its Schur condition is F≥JJᵀ/(4t). The null-space test proves existence of finite t in all twelve small cases. This preserves F exactly, and P=φ−Q has zero internal commutator by the identity for F. Increasing t produces indistinguishable site measurements but changes port noise. Without a strict-positivity certificate one may replace F by F+ηI, η>0 and take t≥‖J‖F²/(4η). That extra noise changes the measured state.

**Geometry and limits.** Counts of endpoint pairs allowing at least one two-path probe on each side and a strict response between them are below. Contact allows a drive to complete exactly as the readout departs, adding the indicated opportunities. It would require a separate noise check because J+λI can act on null directions.

| Dimension | N=128 | 256 | 512 | 1024 |
|---|---:|---:|---:|---:|
|2 strict|1399|6488|31035|154899|
|2 extra contact|71|161|354|788|
|4 strict|0|1|69|1120|
|4 extra contact|0|8|75|265|

At 4D N=128 no inter-probe response of this kind is possible. For the other three small histories, max|J| on a strict route exceeds 10⁻⁶ under all three operators. **Numerical** larger histories support the same nonzero-route and noise tests. [Diagnostics](diagnose.py) record residuals, feedback change, ‖Tᵀ1‖, its S quadratic form divided by N, minimum F eigenvalue on representatives and maximum route response. No interval claim for these values at 512 or 1024. The geometry, causality and Ward ranks are exact there.

## Ruler test and proof boundaries

**Certified external benchmark.** The [clock and echo design](ruler.md) uses v=1/√2 at unit signal speed. A comoving radar pair held at lab separation ℓ=29/100 sends a pulse out and back in lab durations ℓ/(1−v) and ℓ/(1+v), totaling 4ℓ. Rest return takes 2ℓ. The moving proper return is 2√2 ℓ. With counts proportional in expectation to duration to power d, let A,B,C count the interiors of intervals centered on the diamond midpoint for lab duration 4ℓ at rest, 4ℓ moving, and 2ℓ at rest respectively. Clock and radar estimators are (A/B)^(1/d) and (B/C)^(1/d). They share B. The second tests the enlarged proper length at fixed lab separation.

[Exact counts](ruler.log) from integer arithmetic in Z[√2] are independently checked by [Arb](echo.py). At 10% tolerance both estimates pass on all four 2D histories and on 4D N=1024. In 4D at 128 the clock fails and the rest echo is empty. At 256 only radar passes and at 512 only the clock passes. These are finite counts with substantial sampling scatter, not confidence intervals.

**Proved delay alias.** [Contour.endpoints](Contour.lean) proves that a probe phase exp(iω(tⱼ−tᵢ)) on each response step telescopes along every causal path on the seven-place clock grid. Dressing T and U this way merely conjugates J by the endpoint phases. At any scalar mixing strength g, det(I−g²TU)=1 because the product is strictly triangular. The exact contour therefore has a finite polynomial response in g, and its finite delay transform is a finite sum of exponentials. There is no frequency pole of this finite retarded solve from which to read the pair energy. A stationary continuation or calibrated spectroscopy could supply additional information.

**Unavailable physical reading.** No periodic identification, stationary energy generator, dressed threshold or mobile pair pole has been identified on the orders. An energy-shift ruler is therefore unavailable. Neither the fixed input cone nor these synthetic echo endpoints are independently inferred signal velocities. Precedence and counts come from order. Duration and length calibration use the imposed embedding, density and speed. A metric rival remains allowed.

Run `bash replay.sh` with the parent environment. The checker uses the [prior verified square-root enclosure](../../LAW-0194/order/README.md), with arbitrary dyadic Q and P=QQᵀ. For an eigenpair of P−S of value λ, positivity gives |x†(P²−S²)x|≥λ² at unit norm, justifying the Frobenius residual bound. Arithmetic uses 112-bit Arb and modular witnesses. Lean proves the identities indicated above. [Z3](guards.log) checks scalar reductions and ambiguity examples. Operator positivity, spectral arguments and realization as Gaussian observables are analytical reductions. No interacting charged matter dynamics, asymptotic limit or induced photon is claimed.
