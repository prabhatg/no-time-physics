# Two arms suffice if we keep the joint records

[Forecast](plan.md) · [Lean](Grid.lean) · [Axioms](Grid.log) · [Evaluator](grid.py) · [Results](grid.log)

**Conditional mathematical result.** In the [LAW-0245 comoving experiment](../../LAW-0245/record/README.md), the worst-case minimum is **two** arms for any finite k ≥ 1, provided their return periods have irrational ratio and the observer has the joint count law. Different lengths alone give no such guarantee. With only separate marginal streams, even two irrationally related arms admit a 24-mode signed alias at first order.

This independent mathematical audit received the parent equations, three-mode example and Agent B's question. It uses a new evaluator. The argument for all k below combines analytic reductions with a Lean proof of finite spectral separation. It concerns a visible spectrum. Any number of fields can share a frequency, cancel their couplings or remain dark. No arm count can identify such field multiplicity from a common conformal waveform.

## Exact observation model

Launch two pulses at one event of a common emitter. Use free comoving mirrors, instantaneous reflections and the same homogeneous scale factor a in both arms. Assume conformal return coordinates u=2nL, v=2mM for integers n,m ≥ 0 in light units. Read arm labels, return order and retained diamond counts, with one common Poisson process of constant proper intensity λ. Fit population means. Repeated acquisitions require phase-coherent preparation. The emitter needs no timestamps. We reserve local oscillator increments as the held-out prediction. Inferring a determines proper durations by integration and hence those increments for ideal oscillators of known proper gap.

Cross-arm diamond means can be read directly or recovered from the joint LAW-0245 streams. If u<v, choose another return w on u's arm after v. The diamonds [u,w] and [0,v] intersect in [u,v] by transitivity. Their count covariance equals the expected intersection count by independent Poisson increments on disjoint regions. Reverse roles if v<u. This costs later arrivals and repeated samples in the covariance version. Independent retention processes on the two arms would destroy this identity.

Compare two candidate spectra at equal geometry and intensity. Merge equal frequencies. Use the finite Fourier difference of the volume factors a⁴, or of their first-order expansions. For a single harmonic versus k, there are at most r=2(k+1) nonzero signed lines at linear order. For positive prescribed finite harmonic scale factors a conservative exact bound is r ≤ 3⁴+(2k+1)⁴ by expanding the fourth powers. Exact equality of a⁴ implies equality of positive a. This algebraic extension assumes the prescribed metric, without solving nonlinear field dynamics.

## Sufficiency and a finite upper bound

**Analytic reduction.** Put D=v−u. Divide each expected count by λπ/24. A constant unit density contributes D⁴. At signed frequency ω ≠ 0 the unit density exp(iωη) contributes

    192/ω⁴ [(ω²D²/4 − 2) zⁿ wᵐ + z²ⁿ + w²ᵐ],
    z=exp(iωL),  w=exp(iωM).

Here z²ⁿ means z raised to 2n. The expression follows by integrating 32 times the cube of the distance to the nearer endpoint against the density on the interval, splitting at its midpoint. It also follows by expanding the parent's H. The formula is symmetric and vanishes at coincident events. Distinct real ω give distinct (z,w) including the zero-frequency node (1,1). A collision of different ω would make L/M the ratio of two nonzero integers.

**Proved in Lean after reduction.** Take two forward differences in each index. This kills both endpoint terms and sends D⁴ to 24(2L)²(2M)². Each line leaves a carrier zⁿwᵐ times a polynomial in D of degree ≤2. For a shift by t in D with carrier multiplier b, subtracting q times the original acts by

    P(D) ↦ b P(D+t) − q P(D).

For b≠q this preserves any nonzero polynomial by its leading coefficient. Two differences on a resonant axis b=q=1 send a quadratic of leading coefficient A to 2t²A. At most one axis resonates per nonzero line. Its double difference can be taken first since ordinary shifts commute. Thus the residual of every live line is nonzero. See Arms.shift, keep, resonant and baseline.

For one selected node choose for each competitor an axis with differing multiplier. Apply its shift minus its multiplier three times. The competitor dies. The selected polynomial survives every step. If the whole grid vanished, that surviving polynomial would vanish at three distinct gaps, impossible. Arms.separate proves this implication over any characteristic-zero field for arbitrary finite node sets and shift laws. Arms.killed, survives, transport and zeroChain give the induction. Apply it to every selected node, including the constant. The integral, phase injectivity and interpretation of records are analytic assumptions or derivations outside Lean.

**Analytic resource bound.** The proof only needs the initial two shifts per axis, three per competitor and two final shifts to test the polynomial. Including one constant node, the square 0 ≤ n,m ≤ N=3r+4 suffices. This is a uniqueness bound with exact means. For k=3 at first order, N=28 gives at most 841 cells, with overlapping counts and some redundant gates. The bound need not be tight. No known frequencies are required to acquire the grid. The filters compare candidate solutions.

## Necessity, and what happens if correlations are discarded

**Analytic counterexamples.** Any finite family of rationally related arms has a common length unit B with all Lᵢ/B integers. Choose ω=2πj/B for any positive integer j. Every midpoint and endpoint of every available diamond has the same phase modulo 2π. A sine is invisible to linear counts and integrated clocks. Opposite sine signs even give identical exact counts because the odd powers integrate to zero and the even powers agree. They have equal oscillator energy. At fixed 0<ε<1, distinct masses can also match the prescribed signals exactly. Write

    (1+ε cos θ)⁴ = C₀ + Σ_{h=1..4} C_h cos(hθ).

Choose a phase φ with Σ C_h cos(hφ)/h²=0, which exists by continuity and zero phase average. At every nonempty gate H(hωD/2)=12/(hωD/2)². The oscillatory count contribution vanishes for every j. C₀ is common and clock increments equal their flat values. The different-mass example allows different energies. Intersections of any sets of these diamonds remain diamonds or empty, hence the joint Poisson laws coincide. This proves the lower bound in the worst case. A generic resolved single mode already benefits from the parent's one-arm inverse.

Now drop cross information and compare just the separate count and clock processes at linear order. For d arms with rationally independent reciprocal lengths and positive target ω, set

    Ω_j = ω + 2π Σ j_i/L_i,     j_i ∈ {0,1,2,3,4},
    A_j = (Ω_j/ω)⁴ ∏ [ (−1)^j_i binomial(4,j_i) ].

On any one arm, fix all other indices. Its five terms share every integer-gate phase. The weighted inverse moments of degrees 1,2,4 vanish because the fourth difference kills polynomials of degrees 3,2,0. The origin coefficient is one. Moving the remaining terms to the other side gives a rival with 5^d−1 positive distinct frequencies, signed amplitudes and all marginal gate and clock readings. This construction allows extra energy, independent phases up to sign and sufficiently weak overall amplitude. It matches no prescribed force curve. It bounds the marginal problem without claiming its sharp minimum.

For a complementary sufficient bound with those reciprocal lengths, every occupied fiber must have at least two signed frequencies. Indeed take one arm and vary the integer span from launch. Its count sequence contains a term proportional to span² times z^span for each frequency, with remaining endpoint terms of degree zero. Distinct nodes separate by the same one-dimensional shift argument. A solitary line at z cannot cancel its degree-two term. In a coset modulo the integer span of the d reciprocal spacings 2π/L_i, the indices form a unique integer lattice. Every axis fiber through a point has at least two points. Slicing on one coordinate and inducting gives at least 2^d occupied points. Hence 2^d > 2(k+1) excludes a nonzero first-order difference even using only marginals. The gap between these bounds remains open for that restricted protocol.

## Tests, sensitivity and calibration

**Certified (Z3).** The [log](grid.log) includes the real fourth-difference identity through degree three, three reduced polynomial survival exclusions and a doubly resonant null witness, using rational test multipliers. These multipliers probe algebra, not optical phases. Integer multipliers up to 32 and 64 exclude a squared ratio of two and permit four. The unbounded irrational case follows analytically.

**Numerical, synthetic.** All 196 direct quadrature comparisons passed the frozen tolerance. On L=1, M=√2 the 24-line construction matches both separate streams to 10⁻⁸ absolute on the scored grid, then fails across arms. At ωL=.7+6π and φ=.37 the parent's energy-matched triple differs from the single line by **1.45547 |ε|** in the fractional count between the two first returns. For the inherited 5.43 meV full-halo estimate |ε|≈7.65×10⁻²⁹, the difference is 1.11×10⁻²⁸. With the parent's μ=.802 at ωL=1 scaled by the fourth power of the gate size, this gate has mean about 3448 and ideal Poisson signal-to-noise 6.54×10⁻²⁷. A nominal five standard deviations needs 2.02×10⁵⁷ expected tags, roughly 5.85×10⁵³ independent such preparations. No demonstrated tag instrument or empirical sensitivity exists. This comparison presumes known normalization, phase, geometry, no backreaction and no other noise.

**Certified (Arb, exploratory).** At 160 bits a separate midpoint-transfer calculation encloses the fractional contrast per |ε| in (1.4554746, 1.4554748) and the nominal expected tag budget in (2.01654, 2.01655) × 10⁵⁷, conditional on the decimal inputs. This certifies arithmetic only.

**Finite precision.** A finite grid cannot uniformly separate continuously varying spectra, even at fixed nonzero amplitude. Arbitrarily close frequencies give arbitrarily close observations. Rational ratios are dense and at high frequencies finite gates also suppress oscillatory signals. A sensor needs bandwidth, separation, amplitude and calibration bounds before a stable guarantee is meaningful. At independent per-leg success p the direct two-arm grid completes with probability p^(4N) under otherwise perfect operation. Unobserved losses, missing tags and unknown reflection delays are unresolved. Covariance acquisition needs extra returns. Silence cannot certify a timeout.

**Time.** Event order alone counts how many B returns preceded the nth A return. Under fixed periodic returns the fraction over n tends to L/M by the floor bound. A finite history supplies inequalities. Exact irrationality is an ideal premise. Physical durations require a rate or dynamics. **Distance.** Under uniform intensity and flat propagation the fourth root of a count-mean ratio gives a period ratio and yields a length ratio only with a common propagation law. Unknown speed and path scale can be changed together. Even with that law the change L,M→sL,sM, ω→ω/s, λ→λ/s⁴ preserves counts, and rescaling clock gaps by 1/s also preserves cycles (scale identities checked in Lean). No arm has an absolute metric calibration from counts alone. A fundamental metric with these record statistics is allowed.

**Audit status.** The joint question is resolved conditionally. Independent physical validation, finite-noise inversion and the sharp marginal bound stay open. Changing the rate law or sharing only marginal statistics defeats a stronger geometric interpretation. Run `bash replay.sh` or `bash replay.sh --skip-lean` with the parent dependencies and Mathlib 4.19.0 for rebuilding proofs. The shorter replay verifies the archived axiom list and reruns Python and Z3.
