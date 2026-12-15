# Can the stable vacuum be read once per event?

**Certified for a specified reduction.** Under the graph version below, a single counter-timed sample per site loses the Sorkin–Johnston (SJ) split in both channels. It also loses causal support on all eight histories and raw charge balance in all 24 probe cases. Adding a three-phase filter restores both SJ splits exactly but leaves every original causal violation. This separates a state reconstruction issue from propagation.

[Pre-score design](plan.md) · [Interval checks](orders.py) · [Brackets](orders.log) · [Flux algebra](Flow.lean) · [Independent numerical checks](independent.py) · [Phase-bank challenge](quadrature.md) · [Replay](replay.sh)

## Reduction and calibration

On undirected covers use the compact link Laplacian L, with quadratic form Σ over edges of |φᵢ−Uᵢⱼφⱼ|². Write D for the largest degree and P=I−L/D. The link phases transform by endpoint phases. Since L lies between zero and 2D, P has spectrum in [−1,1]. On a cycle with two neighbors P is precisely the covariant cosine. Continue the stable wire oscillator to this graph by spectral calculus,

    H = Π†Π + φ† M φ,    M = ω²,
    ω = acosh(3(2+cosh a)/(2+P)−2)/a,    a = π/4.

This is a proposed graph substitution. It treats all N events as spatial registers available at once. Use the zero-field free vacuum, with no dynamical photon or dressing, before gauged perturbation. A simultaneous coherent displacement excites the two canonical frequency signs. The graph is undirected and M can be dense. A general identification with a retarded incidence kernel requires new evidence.

Each register is queried at τᵢ=number of ancestors/(16N). Counts provide ordering and relative offsets. The time unit, auxiliary Hamiltonian evolution, synchronization, global N, spatial graph prescription and pitch are inputs. The finite histories are the inherited 2D and 4D samples at 128, 256, 512 and 1024 events. [Integer rechecks](orders.py) keep the same relations. A metric with the same records remains possible.

## Vacuum, current and causal support

**Certified, conditional on the finite oscillator and matrix identities below.** At zero field ω is real symmetric with spectrum in [1,4]. Write Vᵢⱼ=[exp(−iτᵢω)]ᵢⱼ. The sampled vacuum contraction is W=V(2ω)⁻¹V†. The opposite Wick contraction in connected |φ|² has the same ordered indices after exchanging creation and annihilation, giving C=W∘W. Both signs are used. For a positive matrix X the SJ requirement X=(X−X̄)₊ is equivalent to X X̄=0, by orthogonality of positive and negative spectral parts.

Expand V in powers with the time diagonals on the left. Then ‖V−I‖≤Σₖ≥₁(4/16)ᵏ≤1/3. Hence W≥I/18, and C≥I/324 by the Schur product theorem. Both have trace overlap tr(X X̄)≥N times the squared floor with their conjugates. Any further real invertible congruence of C plus positive noise, including the previous triangular feedback form, stays positive definite. A positive split on these original readings fails even before imposing support. This contrasts with the exactly sampled six-phase single oscillator in [the checks](guard.py). The latter uses an external phase reference.

The commutator magnitude is |[sin((τᵢ−τⱼ)ω)/ω]ᵢⱼ|. On each history an incomparable pair sharing a neighbor gives a value above 3×10⁻¹⁰. These are tests of exact zeros. Discarding the offending entries would alter the response measured in this state.

**Proved finite current algebra and certified charge witnesses.** Excite the field by f, the first of the earlier 20 columns of G−Gᵀ, and velocity −if. Use the three inherited BD,U,C retarded inverses solely to prepare probes. With c=cos(tω)f, s=sin(tω)f/ω and q=M s the displacement is c−i s, with velocity −q−i c. Its vacuum-subtracted charge at site i is −Im(φᵢ* φ̇ᵢ)=cᵢ²+sᵢ qᵢ. At common time these sum to fᵀf. At the individual τᵢ the discrepancy is positive in eight cases and negative in sixteen, with magnitude above 10⁻¹² in each. Even at fixed 4D, N=512 the BD and C signs oppose one another, so a common charge multiplier fails [Z3](guards.log). This tests exact signed balance with these full signals, without proving the original 20-mode rank bound anew.

For Hermitian M the charge derivative equals Σⱼ Jᵢⱼ, where Jᵢⱼ=Im(φᵢ* Mᵢⱼ φⱼ). The equal-time total cancels. The asynchronous discrepancy is exactly

    (1/2) Σᵢⱼ ∫ from τⱼ to τᵢ Jᵢⱼ(t) dt.

[Lean](Flow.lean) proves antisymmetry and the finite summation identity on cleared integer coefficients. Integrating the oscillator equations is the analytic reduction. Subtracting this flux would restore charge with access to complete intermediate currents, including nonlocal pairs. The endpoint counters alone do not supply it. The autonomous Hamiltonian conserves charge. The proposed readout fails to realize that conservation as a sum over its records.

## Exploratory repair of both SJ tests

**Certified for a restricted detector class.** Keep the zero-angle readout, add banks measuring cos θ φ + sin θ ω⁻¹φ̇ at each site and its original τᵢ. Let zₐ=exp(−iθₐ). In the vacuum the enlarged elementary contraction equals (zz†) ⊗ W. The connected density uses (z²(z²)†) ⊗ C, with componentwise squaring. Use positive quadrature weights bₐ, scaling each recorded channel by √bₐ after constructing its observable. Because W and C have strictly positive overlap, the two splits require Σ bₐ zₐ²=Σ bₐ zₐ⁴=0. Two phases can satisfy the first and cannot satisfy both. Three equally spaced phases with equal weights do satisfy both. The cubic Wick channel defeats the same three phases. [Z3 and exact complex arithmetic](banks.py) check all three claims.

This intervention requires global access to a spectral filter and both canonical quadratures. It is a statement about correlators from separately preparable probes. No joint nondisturbing measurement is assumed. The original submatrix survives intact, so the causal leak remains, as does the discrepancy of the raw charge counter. SJ agreement by itself is too weak a gate for a common causal substrate.

## Enclosure details

[Arb](orders.py) computes each probe directly by triangular recurrence using the inherited rational layer coefficients. For |z|≤3/2, u=3(2+cosh a)/(2+z)−2 has positive real part and modulus below 22. The square of acosh u extends analytically across u=1 in this half-plane. Its principal logarithm expression gives |acosh u|≤log(45)+π. Hence |M(z)|<128. The expansion about z=0 uses the positive branch. Cauchy bounds the omitted terms from degree 240 for M(z)ʳ applied to an input with sup norm below 8 by 24·128ʳ(2/3)²⁴⁰ per component, since the zero-field P is row stochastic.

The stochastic recurrence uses two base-10¹² integer limbs. The input error is below two ticks of 10⁻²⁴ and floor division adds at most one per step. With D<1024, sup norm below 8 and at most 240 steps, intermediate signed sums fit int64. Matrix products after this step use interval arithmetic. The time series of the three functions retain k=0 through 9. Since |t|<1/15 and ‖f‖₂≤256, each remaining tail is below 2·256·(4/15)²⁰/20!, including q by its extra factor 4/21. The common-time control encloses zero error to within 10⁻¹⁷.

**Numerical cross-check.** A second implementation uses direct diagonalization, separate triangular solves and eight-node quadrature of the integrated current. It shares the sampler, coefficients and selected indices. All computed discrepancies and commutators agree with the enclosures within 10⁻¹⁵. Only the interval evaluator decides the signs.
