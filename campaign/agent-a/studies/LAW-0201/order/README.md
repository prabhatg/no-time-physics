# A clock carried by a localized packet

**Certified under the packet assumptions.** One joint measurement can read every cover delay of the eight histories with less than 2.06% family risk. Each source spends at most 10¹² preparations. The packet needs a second energy scale with a different timing law. If the two internal clocks follow the same lapse, the entire readout loses the spectrum. Even a perfect delay record fails to supply the disjoint calibrated clock and ruler together.

**Certified state-level obstruction.** In the calibration volume, no assignment of sites to the events matches the equal-height elementary local vacuum Gram to 1%. A count-only rule for thermal redshift also fails. On the seven histories with sufficient events for a nonzero ratio, three gap thermometers can all agree within 1% while **every one of the seven inferred lapses misses** the 10% target.

[Initial design](relative.md) · [Split](split.md) · [Decoder](decoder.md) · [Packing](packing.md) · [Agent B extension](tolman.md) · [Thermal rival](bath.md) · [Lean](Relational.lean) · [Z3](counter.py) · [Retained LAW-0200](prior.md)

## A stationary receiver and a relative coordinate

Use the previous [passive Hadamard network](bank.md), taps on, uniform phase links for the free-field comparison. At each address carry L³ labels p=(2π/La)j with W=16, L=4W=64, a=2π/W. Use the elementary nearest-neighbor band

    Eₘ(p)²=m²+Σᵢ 4 sin²(apᵢ/2)/a².

Three candidate gaps m=1,1.50,1.99 test one charged and two nominal neutral mass scales as alternatives. They are elementary probe controls. They do not derive the binding contacts or gauge dressing. A single excitation equally superposed over momentum labels is localized at the origin of the internal Fourier grid. On a direct cover the tapped probability is P=9/40960000, independent of label and mass. Conditional on that click the packet has acquired phase exp(−i Eₘ(p) τD), τ=π/8, where D is the target minus source height computed as in [LAW-0200](prior.md). Uniform link phases only contribute an overall phase. A coherent position measurement can sense the dispersion. It mixes distinct energies, so a clock or suitable resource for that operation has to be accounted for. Any measurement commuting with free evolution has time-invariant probabilities, [proved in Lean](Relational.lean) in an abstract inner product.

Instead give each excitation a complementary internal energy 12−Eₘ(p)>0 at momentum −p. All joint labels have total energy 12 and equal total charge. Use one indivisible carrier with this internal structure. The tap acts coherently on that carrier, with no independent loss of the tag. The inverse Fourier transform now measures an internal relative coordinate. Each component's reduced momentum state is diagonal. A stationary unitary within the degenerate subspace can localize and read this **relative** coordinate. Let the signal advance by τD while the tag advances by ατD. The local port applies this phase conditionally on the height headers. Up to a global phase, the packet uses delay (1−α)τD. Energy and charge are conserved on live cuts by the earlier port argument. Preparation and gating work are external.

**Proved and certified.** Equal timing (α=1) makes every returned packet identical. At α=1/2 sensitivity returns. This is a controlled gate or differential lapse imposed on the protocol. An unknown relative storage delay of −τD/2 cancels the signal and any pair with identical (1−α)τ gives the same result. Z3 checks explicit rivals. The device would have to implement compensating energies in each candidate world. If their settings were given to the observer the calibration problem would change. The sole input to the decoder is each retained packet in a common label basis, the observed click addresses, closure, and the calibrated dictionary of alternative delay laws. It cannot independently verify the frequency of an external clock.

## Readout cost

[Arb](fourier.py) computes the origin and combined six-neighbor probabilities by taking the squared modulus of the average phase and six times the squared modulus of its product with a single-axis cosine, averaged before squaring. The implementation groups sorted triples and symmetrizes the axis. [Ticks](fourier.log) are lower endpoints in 10⁻²⁴. Half-lapse uses index D and an ordinary packet uses 2D. The restricted detector records these two bins, all other positions and absence at that tap. A flat law adds one more candidate to 3×60.

For any two conditional three-bin probability vectors p,q let δ=P(1−Σ√(pᵢqᵢ)). For N independent trials the overlap of square roots of the unconditional record laws is (1−δ)ᴺ. Cauchy applied to the difference of squares bounds total variation by √(1−(1−δ)²ᴺ). If this is below .9 even equal-prior mean error exceeds .05. Conversely, each likelihood rival beats the true value with probability at most (1−δ)ᴺ by Markov on the square root of the ratio. [All pairs](cost201.log) give a per-source budget lower failure at 3.03×10¹⁴ launches for the half-lapse restricted record and a sufficient global cost of 6.88×10¹⁵ per source. This lower test concerns a single unknown cover from the dictionary. It does not exclude a decoder that uses labels of other covers, or excludes delay combinations in advance. The limiting D=47 case is absent from the actual cover histogram.

**Stronger detector after this failure.** With k coherent clicks for one cover, the overlap between two pure packets is the kth power of the modulus of their one-copy overlap. Within a mass or against the flat law the one-copy bound is .97, from [origin returns](panel.py). [Arb cross-band sums](coherent.py) use the difference of the two label phases. The absolute remaining mass bounds the omitted partial sum. Only three pairs exceed .9999, at most two per row, each below .999977. The first proposal located large pairs numerically. The certificate checks all 10,800 cross-band pairs independent of that proposal.

For Gram G with off-diagonal absolute row sums ≤r, G−(1−r)I is positive semidefinite by absorbing each cross term into diagonal weights ([Lean](Relational.lean) checks the scalar bound). Thus a map sending each input to a distinct success flag with amplitude √(1−r) plus a failure vector in an orthogonal space with Gram G−(1−r)I preserves inner products. Extend it isometrically, allowing fresh memory. This is an existence bound without circuit-depth control. The dictionary projection is joint over many stored packets. It requires phase coherence, a nondestructive tap occupancy flag, energy-degenerate records and large collective gates. It makes no error on success. Include every inconclusive flag in the error budget.

1. Retain the [prior 300 million launches per source](prior.md) to infer covers. The certified family error is below .000443.
2. Choose one discovered cover. All histories in the test share one unknown mass control. Use 955 billion new launches of that source to retain 200,000 tapped packets. Decode 181 alternatives including flat. A flat result contains no timing. For nonflat models this yields the band and its first delay. The row budget is 2·.999977²⁰⁰⁰⁰⁰+178·.9999²⁰⁰⁰⁰⁰.
3. Use 44.7 billion new launches per source, collecting the first 1,500 taps on each of its covers. Use the known-mass dictionary with the flat control, row bound 60·.97¹⁵⁰⁰. This stage does not infer D from heights. Its readings could instead test predicted D from a recovered graph. Random tap counts at different destinations need not be independent.

For k required hits out of N, z=k/(NP)<1, shortfall is at most (1−P+Pz)ᴺ z^(1−k). A union bound over the [37,249 covers](deck.log) and earlier risks gives [total probability below .02055](panel.log). The design allocates 173,755,000,000,000 preparations across all sources and 56,073,500 retained packets, each carrying 18 logical qubits. Each successful preparation imports 12 energy units. This estimate omits routing, cooling and apparatus power. Install hard caps on stored addresses and report excess as failure in the first-stage error event. Unobserved failed launches, phase drift or missing closure defeat the guarantee. Silent trials are counted in the budget, and without a declared end they are unresolved. No quantum hardware was run.

## Disjoint tests

[Observed population gates](deck.log) use the station, moving and echo masks inherited from [geometry.py](geometry.py). Each mask selects a maximum-vertex chain, ties broken by seeded random labels at the end then recursively backwards. The duration proxy is one plus the sum of decoded delays, telescoping to endpoint height difference plus one. Transitive chains may traverse covers outside a mask, so we test pure internal cover paths separately. Test both orientations, with and without splitting event labels into disjoint station, moving and echo groups. The moving record enters both ratios. Echo and stationary masks are already disjoint. The parity split makes the compared event sets mutually disjoint as well. The inherited 10% gate multiplies each desired ratio √2 by .9 and 1.1. Empty ratios fail. The final column in deck.log counts histories with all three paths having at least two vertices. A singleton proxy uses no delay information.

| Forward orientation | Duration | Echo | Joint |
|---|---:|---:|---:|
| Unsplit chain size | 3/8 | 1/8 | 1/8 |
| Unsplit tagged | 2/8 | 1/8 | 0/8 |
| Split internal cover size | 1/8 | 0/8 | 0/8 |
| Split internal cover tagged | 1/8 | 0/8 | 0/8 |

Reverse tagged tests also fail joint on every history. Height is a global header even in the split test, so the selected records need not be statistically independent.

## Local vacuum versus the history state

**Certified conditional exclusion.** A single-species field localized at a site has normalized equal-time vacuum correlation

    C(r) = Σₚ cos(p·r)/Eₘ(p) divided by Σₚ 1/Eₘ(p).

This is a full local field comparison, different from the unweighted one-particle packet. Height simultaneity and a common spatial frame are assumptions of the test. In the passive order state, distinct events of the same height have zero correlation in this channel because they are incomparable, even after summing the independent mode labels. [Arb sums](packing.log) show that the nearest, face-diagonal and body-diagonal C all exceed .013 at W=16 for all three masses. The fourth reading is the two-step axial control. At coincident sites C=1. Thus at 1% tolerance no two events on one layer can occupy a common 2×2×2 block of sites. Lean proves the elementary packing implication and Z3 checks the within-block range.

Allow any assignment to sites that could arise by rounding positions in the entire unit-radius spatial ball to nearest pitch. Use 3D space for four-dimensional samples and a single axis for 2D samples. [Enumeration](capacity.py) retains any site i whose nearest-cell squared distance Σ max(0,|iⱼ|−1/2)² is less than 1/a². The strict boundary is separated by Arb. Divide integer positions componentwise by two, rounding down. At W=16 this gives at most 4 or 29 blocks, whereas the largest layers contain at least 11 or 46 events. All eight histories fail. [Refinement](capacity.log) excludes 5/8 by the same upper bound at W=32 and 3/8 at W=64. At the assigned nearest positions from the integerized source samples all 24 cases exhibit a collision. This is a short-distance, fixed-volume result. A larger frame, different distribution of phases across one height, correlated initial blanks or a different mapping of observables could change it. Vacuum correlation at spacelike separation need not carry a signal.

## Counted redshift after [Agent B #437](https://github.com/prabhatg/no-time-physics/pull/437)

**Certified counts on the integerized samples.** Choose Rindler stations inside each original flat diamond,

    t−1=ξ sinh η,   x+.75=ξ cosh η,    |η|<atanh(1/4).

The near interval in ξ is [.25,.75], far [.75,1.25], narrow far [.875,1.125]. Use transverse widths .5 centered at zero. The lapse for coordinate η is ξ and the Jacobian is ξ. The near and far midpoint ratio is two. Spatial integration of this affine lapse is exact at the midpoint. The scorer supplies the station masks, shared coordinate span, radial widths and dimensionality. The count estimator uses the far/near event ratio divided by the radial width ratio. The narrow control has the same expected count as near despite twice its lapse. Z3 verifies the volume ambiguity. This is a kinematic accelerated chart with a prescribed metric, not a gravitational field equation.

An independent estimator uses only events in the diamonds between each station center's two endpoint events. The inertial chord duration is 2ξ/√15 and each dth root of volume estimates that duration up to a common constant. The accelerated proper interval is 2ξ atanh(1/4), about .98921 times the chord. The common factor cancels from the ratio. Divide the first raw station count ratio by this chord estimate to infer the radial width ratio at fixed transverse size. These estimators share events, unlike the earlier disjoint cover test. Empty readings remain unresolved. At 10% the [eight histories](tolman.log) give

| Record | Full far | Narrow far |
|---|---:|---:|
| Counted lapse | 0 pass, 7 fail, 1 empty | 2 pass, 5 fail, 1 empty |
| Chord duration | 3 pass, 2 fail, 3 empty | same |
| Width ratio | 1 pass, 4 fail, 3 empty | 1 pass, 4 fail, 3 empty |
| All including equilibrium comparison | 0 pass, 5 fail, 3 empty | 1 pass, 4 fail, 3 empty |

The geometric test is long-wave, limited by counting noise. In an ideal continuous uniform redraw, multiplicative Chernoff at relative error .02 for each of five masks yields a conservative sufficient size per history, 3,319,993 events in 2D or 199,199,492 in 4D. Use twice exp(−μ/7500) per mask with expected count μ and sum over forty masks. Simultaneous .02 errors keep the duration, width and lapse ratios inside the 10% gates. This forecast uses analytic volume fractions before coordinate rounding. It does not reclassify a single failed sample.

### Thermometers

Assume independent uniform samples from a conserved energy shell. A bath has M binary sites, J excited when the subject is in its lower level. A detector with coordinate gap k uses J−k excitations when raised. A random uniform permutation within the shell implements the assumed exchange while conserving total coordinate energy. Its two populations have ratio r=binom(M,J−k)/binom(M,J). The proper inverse temperature inferred by a detector of proper gap m is −log(r)/m. The bath, energy quantum, equilibrium measure, apparatus reset and preparation work remain inputs.

With M=1000,J=250 and externally imposed gaps k=1,2, the inverse-temperature ratio is 2.00485. For a million independent preparations per station, simultaneous absolute population errors below .0025 hold except with probability ≤4 exp(−12.5). [Arb propagation](tolman.log) places the empirical ratio inside [1.95591,2.05541] on success. A uniform coordinate-gap rival gives one. This positive control is conditional on a supplied lapse.

Next assign the far coordinate gap using only the observed equal-width count ratio times the near gap, rounded to a whole quantum. Use near gaps 100,150,199 at fixed J/M=199/400. In the [large controlled bath](bath.log) with M=10⁷, imposing the exact factor two gives inverse-temperature ratios 2.00399,2.00598,2.00793. The counted law instead yields 0/7 within 10% for all gaps and 7/7 with mutual agreement at 1%, plus one unresolved history. M=10⁵ already fails the imposed control. The population comparison is exact up to 10⁻⁷ ticks. There is no equilibrium claim for a driven or isolated network without the prescribed shell mixing. Agreement between species can hide a common rate error.

## Status and replay

All new timing and calibration results are conditional on the stated analytical reductions. The interval programs and exact counts check inequalities. The deterministic timing law, internal Fourier lattice, differential tag advance, station masks and thermal shell are supplied. Records give relative delays and count-based estimates under those assumptions. A fundamental metric with identical record statistics remains allowed for all comparisons. The first cost calculation attempted a unique integer floor through an interval boundary. Directed lower and upper endpoints now preserve opposite sides of the inequalities. Run bash replay.sh. It includes the [earlier click panel](prior.md), where random draws are numerical.

[Cross-check](cross.py) compares earlier cover totals, budget inequalities at slightly looser rounded costs and all three count-driven thermal probes against the published certificates. The latter test also checks that each individual gap in every nonempty large-bath history misses 10%. Inputs are synthetic histories. Neither duration nor length is selected uniquely by the observations. A fundamental metric reproducing them is allowed.
