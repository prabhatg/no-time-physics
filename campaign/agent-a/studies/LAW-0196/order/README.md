# LAW-0196 · Current, noise and clocks on the eight orders

**Certified.** With explicit charged boundary channels a passive realization of the same retarded transfer conserves charge in all 24 cases. Its complete-cut form has rank 20 on the old occupied band. Ignoring the channels fails in every case. The LAW-0195 hopping residual remains rank two. **Proved in Lean** are the local polarized flux identity, the gradient and cut sums on arbitrary paths, and the inherited contour and support identities. The conclusion is conditional on an enlarged open system.

**Certified.** The elementary Sorkin–Johnston (SJ) noise obeys its defining zero-temperature split. Both the bare pair and its dressed response violate that split on all eight orders with each of the three layer choices. Adding independent positive noise at unchanged response cannot restore it.

**Certified.** The count, radar and joint tallies remain 6, 6 and 5 out of 8. Even allowing an arbitrary moving versus rest calibration common to histories with the same assigned rail parameters, two populated 4D histories demand opposite corrections. The rail subtraction alone supplies no change of the recorded intervals.

[Design](plan.md) · [Witness change and control](extension.md) · [Calibration control](clocks.md) · [Ward results](verify.log) · [Noise certificates](fdr.log) · [Clock data](ruler.log) · [SMT](guards.log)

## Transfer and charge

Use the LAW-0195 fixed samples in 2D and 4D, 128 through 1024 events, all BD, U and C rows, ε=3/100 and earlier row convention. For a related pair with k events strictly between, use

    Bᵢⱼ = ε Σₗ bₗ binom(k,l) εˡ (1−ε)^(k−l),    Bᵢᵢ = −1,    G = B⁻¹.

Other entries vanish. At field A, multiply each off-diagonal by the average of exp(i Σ A) over all saturated paths between these events. A cover points from earlier to later. We connect sources to minima and detectors to maxima along chosen cover chains. These choices are extra information. Their phases multiply the transfer on the two sides by diagonal unitaries. Boundary covariances transform with the boundary basis.

**Certified construction.** At zero field write bᵢⱼ=|Bᵢⱼ| off diagonal, bᵢᵢ=0. Assign positive rational weights

    rᵢ = 1 + Σⱼ<ᵢ bⱼᵢ rⱼ,      cᵢ = 1 + Σⱼ>ᵢ bᵢⱼ cⱼ.

Here < denotes the order. A wire of weight w and coordinate u carries number w|u|². For each input xᵢ start with weight N ≥ max cᵢ, send weight cᵢ to i and route N−cᵢ to a terminal detector. Each earlier j supplies weight rⱼ bⱼᵢ cᵢ shared equally among the paths to i. Each carries the coordinate aⱼ times the sign of Bⱼᵢ and the path phase. Keep distinct wires at intermediate events, including wires with common covers. Incoming weight at i is rᵢ cᵢ. Set aᵢ to the weighted average of all these inputs, including the source. Route the orthogonal deviations to terminal detectors. The common coordinate goes to later events with the weights above, plus weight rᵢ for local readout. Split that readout into accepted weight rᵢ²/M and remainder weight rᵢ−rᵢ²/M with M ≥ max rᵢ. All terminal wires continue to maxima.

The average and residuals are an orthogonal decomposition. [Flux.lean](Flux.lean) proves the weighted bilinear identity for arbitrary finite lists after clearing rational denominators. The polynomial expansion also applies to complex coordinates by conjugating the first input and applying the identity to real and imaginary components separately. [Z3](guards.py) checks the elementary real identity. Splitting a coordinate into copies with weights summing to the parent weight is an isometry. One can complete each local isometry by vacuum input wires from minimal events. Number-preserving second quantization then supplies a passive realization. This uses a potentially large number of auxiliary wires and weights depending on the entire order. The weights are fixed before any field drive.

Suppressing the two boundary phase matrices, sᵢ=rᵢaᵢ obeys

    sᵢ = xᵢ + Σⱼ<ᵢ Bⱼᵢ(A) sⱼ ,      accepted map = −G(A)ᵀ/√(MN).

Thus even the accepted response retains the retarded propagator, including interference. For a normalized input its accepted probability is at least 1/(MN ‖B‖²_F), using the zero-field Frobenius norm as an upper bound at every field. [leads.py](leads.py) rounds absolute layer weights and forward and backward sums upward on a 10⁻⁶ grid. Final fields of [verify.log](verify.log) give M, N, a conservative upper bound on the denominator, and the two endpoints of an interference witness. The bound can be weak, reaching 3,563,612,492 in 2D at 1024 events. There is no bound uniform in volume.

**Current and locality audit.** For the complete isometry V(A) define the link current as −i V† ∂ₑV. A cover phase acts on all wires on that cover. Factor the network at a cut containing the cover. The later isometry cancels from the derivative, leaving the positive pullback of the projector onto these wires. A downstream change cannot affect that flux. An unrelated drive also cannot affect it because its wire is outside the past of the projector. Summing these physical wire currents therefore gives a retarded gauge response, with phase derivatives of the full isometry included. At any interior vertex the incoming minus outgoing current vanishes by the local norm identity. Equivalently each complete path has zero interior incidence, and incidence one on a cut separating all active minima from all active maxima. [Lean](Flux.lean) proves the path sums. Differentiation of these identities gives both interior Ward contractions for the response. Isolated events bypass the network and have zero support on the tested modes.

[verify.py](verify.py) independently reconstructs G modulo the prime 2000003, checks the order geometry with seven-place integer coordinates, and chooses the first 20 independent columns P of G−Gᵀ modulo that prime. The rank lower bound is exact over the rationals. Every nonzero real combination lies in the range of the commutator and has positive elementary SJ variance. The old projection Pᵀ[Eᵥ,B+Bᵀ]P at the middle interior vertex v has modular rank two and is a difference of two outer products. The new complete-cut matrix in source coordinates is N PᵀP, positive definite. All 400 components of the local balance are cross-checked at every event modulo the prime. The exact zero follows from the flux identity, never from modular zero alone. Dropping the deviation wires gives a nonzero modular defect at v in each case. All modular dot products are within 2·1024·2000003² < 2⁵³.

For the recorded x,y witness the open interval has exactly two incomparable events. The two direct-route wires into y have equal weight and a difference component in the deviation space. A phase on just the first cover of one route changes that component from zero to a nonzero multiple of (exp(iA)−1)aₓ. The solver checks nonzero layer weight and nonzero sₓ on the band. The accepted transfer from a single injection at x also contains the two phases with common nonzero coefficient B(k=2)/2+B(k=0)² before attenuation. In contrast the old two-path circulation has zero net flux across a complete cut by the inherited Lean identity.

**Limits.** The complete charge includes the deviations and boundary ports. This is a replacement current for the retarded transfer. The original closed hopping current still fails. Local gates use only earlier amplitudes, but constructing the gates uses future order counts. No physical dynamics for the lead preparation, no single interacting vacuum for these charged and neutral observables, and no identification with a Maxwell source have been derived.

## Noise test

Set A₀=(G−Gᵀ)/2, S=√(−A₀²), W=S+iA₀ at zero background. Use the same Wick channel C=W∘W and independent neutral copy W as LAW-0195. Let T and U be the strict upper parts of 2 Im C and 2 Im W respectively. Then

    H=(I−TU)⁻¹,    J=HT,    F=H C Hᵀ + J W Jᵀ.

The Gaussian contour preserves positivity. [Contour.lean](Contour.lean) checks the algebra yielding 2 Im F=J−Jᵀ and causal support under incidence products. The six old unrelated violations stay zero. This commutator test alone leaves the symmetric part free.

**Certified exclusion.** Test the finite SJ prescription Re X=|i(R−Rᵀ)|/2 for X=W,C,F with R=U,T,J. This is the positive spectral part of the commutator. W passes identically. A necessary condition is X conjugate(X)=0 since the positive and negative spectral subspaces are orthogonal. At a maximal event m, Jᵀeₘ=0 and Hᵀeₘ=eₘ, so the two tested columns reduce to C eₘ and H C eₘ. For both columns q the verifier encloses

    Σᵢ (Re qᵢ)² − Σᵢ (Im qᵢ)² > 4·10⁻⁸

in all 24 cases. This is the real part of a diagonal product entry. For positive X a nonzero product implies strictly positive trace of that product by factoring both positive matrices. Adding independent real PSD noise at fixed commutator adds only nonnegative trace terms. A replacement by the SJ split would have to change the state. In 10 cases both columns also have |Σ Re qᵢ Im qᵢ|>10⁻⁸, excluding even a commuting spectral noise law. No joint commutation conclusion is taken in the other 14. No time translation or physical frequency has been specified, so a stationary thermal fluctuation–dissipation theorem remains untested.

**Verification.** [fdr.py](fdr.py) accepts floating solves and eigenvectors only as proposals. Integer matrices scaled by 2⁵⁴ multiply in three base-2¹⁸ limbs. Each grouped coefficient has absolute dot sum below 3·1024·2⁴⁰ < 2⁵³. Carry propagation computes the exact floor. The inverse residual entry bound ρ includes rational layer rounding using the maximum column sum of the proposed inverse g. If nρ<1 the entrywise inverse error is at most ‖g‖∞ρ/(1−nρ) by the Neumann series. For a proposed dyadic Q, X=QQᵀ is positive. Bound ‖X²+A₀²‖₂ by a maximum-entry residual times n plus the explicit norm errors on both factors. If (X−S)v=λv for a unit vector, then v†(X²−S²)v=λv†(X+S)v with v†(X+S)v ≥ |λ|. [Z3](guards.py) checks the scalar bound. Thus the square root of the norm bound encloses the error on S. Arb propagates these enclosures through the terminal column and backward substitution for H. The [raw log](intervals.log) lists dimension, size, row, terminal site, root error, the two defects and the two real-imaginary overlaps. Replay checks the stated margins at fixed [sites](sites.tsv). Rounding in proposals may vary. The initial inconclusive terminal-site control is retained in [extension.md](extension.md) and the [initial enclosure](initial-control.log). This exploratory enclosure at site 1023 gave a dressed interval spanning zero and is separate from the replayed exclusion at site 620.

## Duration and distance

**Certified.** At supplied lab speed 1/√2 and separation 29/100 use synthetic tips centered on the sample midpoint. The moving round trip lasts 29/25 in lab units and the stationary echo lasts 29/50. Count A in a stationary interval of the longer duration, B in the moving interval of that duration and C in the short stationary interval. The duration estimate is (A/B)^(1/d), the radar estimate (B/C)^(1/d). Each must be within 10% of √2. The moving window is shared. [Integer arithmetic](ruler.py) and an [independent Arb check](echo.py) agree. The empty 4D 128-event echo remains a joint failure.

No rail energy enters the membership of an event between those tips. Subtracting any image energy at fixed records therefore leaves the raw tests unchanged. Even granting a conversion factor λ for moving durations relative to stationary ones, the two estimates transform inversely by 1/λ and λ. [Z3](guards.py) tests all positive λᵈ. The populated 4D histories at 256 and 512 demand λ>1 and λ<1 respectively. Each populated history separately admits a calibration. This rules out a common rescaling at fixed rail parameters. It does not test dynamically changing endpoints or a density-dependent correction. No identification of the periodic box and the sampled diamond is available.

Durations use counts with an assumed dimension and supplied endpoint records. Radar reconstructs a ratio from counts with external separation, boost, speed and reflection geometry. Both remain compatible with a fundamental metric giving the same records.

Run `bash replay.sh` with Lean 4.19, Python, NumPy, SciPy, python-flint and z3-solver. All inputs are local.

## Exploratory adversarial audit

**Certified scope limit.** Even a complete measurement of all accepted transfer amplitudes, for every imposed field, leaves some local currents undetermined. Consider a fork 0→1, 0→2 of equal positive layer h≤1. Take N=4 and M=2. Allow spare outgoing weight at each site by replacing equality for cᵢ with ≥ and directing the excess times rᵢ to a terminal wire. On one realization choose c₁=c₂=1. On the other choose c₁=2, c₂=1. In both choose c₀=1+h(c₁+c₂). Keep the same lead routes. Since cᵢ cancels out of the weighted average, all accepted amplitudes are identical. With only source 0 occupied, send source surplus and local output from 0 through 2. Then the entire 0→1 current per incident particle equals h/4 or 2h/4. The total cut carries one particle in either realization. [Z3](guards.py) verifies feasibility and the inequality. An additional resolved terminal count at 1, including the unused wires, would distinguish these realizations. Measuring just the accepted channel cannot do so.

**Certified scope limit.** With the minimal weights on a chain 0→1, appending 1→2 changes the initial weight sent to 1 from h to h(1+h), at fixed exterior normalization. This compares the logical internal wire, separately from external leads. Even with identical past records the device must be configured differently. Retarded response to a drive on a fixed order is weaker than an autonomous rule for generating that order.

This physical audit uses the shared LAW-0195 sampler, rows, conventions, contour proof and clock evaluators. The new dilation and interval exclusion are self-reviewed in this module. The fork and prefix challenges were added after scoring. Charge backreaction, energy conservation of the external drive and uniqueness of any inferred source remain open. A decisive next test would derive the current from a closed matter state and predict the total branch-resolved terminal counts without a discretionary reserve.
