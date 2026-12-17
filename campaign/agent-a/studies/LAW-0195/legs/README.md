# A localized neutral pole is still moving incorrectly

**Certified in the X=1,3 scalar exchange waveguide.** The proposed relativistic external legs recover the finite-volume contact score in eight of eight h=1/16 boxes. At h=1/4 only one of eight passes. At h=1/2 all eight miss. At h=1 the discrepancy persists even for an isolated, visibly localized branch in two boxes. The scalar transfer residue derived from the face action gives a different weak reading and also fails in both large boxes. A scalar leg factor by itself cannot establish electromagnetic covariance.

[Design](plan.md) · [Transfer follow-up](transfer.md) · [Source follow-up](source.md) · [Energies](scores.csv) · [Periodic comparison](rescore.csv) · [Clock ruler](ruler.csv) · [Boost diagnostic](diagnostics.csv) · [Summary](summary.log) · [State bounds](source.csv)

## Held-out comparison

Use the [LAW-0194 waveguide and charged rest calibration](../../LAW-0194/recoil/README.md) without the capacitor. Retain both zero-photon configurations, gg and ee with one photon, both mixed charges with two and gg with three. Particle numbers remain fixed. Both private clouds are redressed at every momentum. At matched rest level compare the gap at P=2 with the [periodic continuum contact](../volume/README.md) for κℓ<10 and the kinematic target beyond that point. Here ℓ=2πL/W. The periodic calculation is a particular comparison theory. Different finite-range interactions can have different finite-volume shifts even with relativistic kinematics. Only two h=1 sizes per scalar prescription meet the localization criterion. The separate speed gate checks the oscillator, both charged branches and the neutral branch to 1% as before.

| Weight code | h | Speed passes | Gap passes | Measured gap / regime target |
|---|---:|---:|---:|---:|
|2, inverse square root of energy|1/16|8/8|8/8|.9992–1.0013|
|2|1/4|8/8|1/8|1.0074–1.0448|
|2|1/2|2/8|0/8|1.0310–1.1982|
|2|1|0/2|0/2|1.4001–1.4003|
|3, face scalar residue|1/16|8/8|4/8|1.0008–1.0116|
|3|1/4|8/8|1/8|1.0082–1.0645|
|3|1/2|2/8|0/8|1.0319–1.2274|
|3|1|0/2|0/2|1.4317–1.4318|
|4, all three scalar legs|1/16|2/2|2/2|1.0004–1.0096|
|4|1/4|8/8|4/8|1.0015–1.0329|
|4|1|0/2|0/2|1.2787–1.2788|

For code 2 use b(p)=1/√w(p). For 3 and 4 use the [face transfer result](../vertex/README.md) b(p)=√[sinh(a)/(B sinh(aw))] with B=(2+cos(ap))/3, a=2π/W. The finite kinetic energy w is rounded down to 10⁻¹⁰. The scalar residue uses the original exact face line and the identity B² sinh²(aw)=(cosh(a)+2−2B)²−B². Codes 2 and 3 multiply the two charged factors b(p)b(r). Code 4 also includes b(p−r), as appropriate for a cubic coupling of three such scalar fields. Each b is rounded down to 10⁻⁵ and the code 4 product down to 10⁻¹⁰. These are scalar hypotheses. The minimal vector current need not flip an internal dipole. These levels do not share the Maxwell vacuum.

**Certified weak window conditional on the [form argument](../../LAW-0194/recoil/weak.md).** The energy-envelope proof uses only |f|≤1, number-changing linear coupling, and the specified mass-shift bounds. Re-evaluating its Gram matrix and scalar checks for code 2 at 0<h≤1/200000 gives raw scores in [.702906,.709883] across all eight boxes, within 1% of 1/√2. [Exact and Z3 checks](weak.py) · [Output](weak.log). This tests the limiting value. It does not justify using that value throughout the crossover.

**Certified conditional clock-ruler check.** For κℓ≤.5 compare (G₀/G₂)/(T₂/T₀)² to one, with G the dressed gap. Seven of seven small boxes pass for code 2, four of seven for 3, one of two for 4. The original code 2 W=8,L=48 result straddles the 1% boundary. A [targeted recheck](tight.py) keeps the same central energies, reduces the witness error from 100 to 15 ticks, and encloses the ratio within [.99007053,.99023152]. Clock, pitch and periodic boundary data are supplied. A metric rival remains allowed.

## Independent localization and visibility test

**Certified inequalities, conditional on the finite spectral reduction.** In all twelve h=1 readings, κℓ lies between 14.30 and 19.79. The [state bounds](source.csv) certify squared overlap above .104 with the same coincident neutral source, energy separation above .000071 in the exchange-even sector, and probability below .068 of a relative distance at least ℓ/4. Thus the incorrect moving gap cannot be attributed solely to a box-filling state. Even using the full periodic rival instead of target one, or imposing a common excitation budget on the separated reservoirs, leaves the large discrepancies. This conclusion is limited to the truncated waveguide. Higher excitations at h=1 are uncontrolled.

Here are the bounds behind that statement. Use the physical, orthonormal occupation basis. Let v be the positive witness returned by the solver after undoing its occupation scaling, λ the checked central value and ε=10⁻⁸. Define πᵢ=vᵢ² and conductance cᵢⱼ=−Hᵢⱼvᵢvⱼ on off-diagonal edges. For ψᵢ=vᵢ fᵢ the component residual inequalities give

    ⟨ψ,(H−λ+ε)ψ⟩ ≥ D(f) = Σ_{i<j} cᵢⱼ |fᵢ−fⱼ|² .

Restrict to even exchange of the charge labels. Let xᵢ be the zero-photon witness amplitude for e momentum i. Impose f=0 at the zero-photon anchor k=K/2. By symmetry this single condition covers both anchor orientations. Each i≠k reaches k via the gg configuration with photon q=i−k and particle momenta k,K−i. Write yᵢ for that configuration's scaled amplitude. Its two conductances for one orientation are xᵢ yᵢ F(i,k)/L and xₖ yᵢ F(k,K−i)/L at h=1. The two-edge paths have distinct q for distinct i, and the two orientations use different ordered particle momenta for i≠k. Cauchy on each path gives

    Σ₀ πᵢ |fᵢ|² ≤ C₀ D(f),
    C₀ = max_{i≠k} (xᵢ L / yᵢ) [1/F(i,k)+xᵢ/(xₖ F(k,K−i))].

For each photon number n, record the minimum downward rate dₙ and maximum upward rate uₙ, each a sum of the pertinent conductances divided by πᵢ. On each edge to the next lower layer use |f|²≤11|f−g|²+1.1|g|². Summation gives Cₙ=(11+1.1uₙ₋₁ Cₙ₋₁)/dₙ for the analogous bound. [Lean proofs](Guard.lean) certify the cleared square identities. Real and imaginary parts add. Min-max on the anchored codimension-one space bounds the separation from the even ground state below by s=1/Σ Cₙ−2ε. Positivity supplies an even ground eigenvector. The normalized witness has residual norm at most ε and component orthogonal to that state at most ε/s. Its distance to the positive ground state is at most 2ε/s, so expectations of contractions differ by at most 4ε/s.

In the eigenvector estimate, the source is uniform over the 2L zero-photon labels at fixed K. The overlap squared of its projection on the witness is 2(Σ xᵢ)²/(L‖v‖²). The expectation of cos(2π relative site/L) is a shift by one relative momentum within each photon multiset. Outside the central half of the ring the cosine is nonpositive. Hence the far probability is at most one minus the cosine expectation. [Integer accumulators](source.inc) floor scaled amplitudes in units of 10⁸ witness ticks for the two numerators, use upper ticks in the norm, and include both charge orientations and n!/∏n_q! photon multiplicity before division by Lⁿ n!. [Rational final bounds](source.py) include the residual error.

## Replay

Run `bash replay.sh` from the extracted checkpoint with the sibling volume module. Float iteration [proposes witnesses](solve.cpp). The [separate integer checker](check.cpp) enumerates every allowed transition and requires the componentwise residual on all rows. The [grid script](grid.py) verifies kinetic floors and uses Arb to enclose exact scalar residues. The checker independently checks code 2 floors by squaring. For each scale S=10¹⁰ the residual comparison clears 16LS. Energies are bounded by 20, diagonals by 37 and sums of absolute off-diagonal rates in the transformed basis by 8. Amplitudes are ≤8.5×10²², except for L=16, h=1/16, code 4 with ≤8.5×10²³. The largest bound 45·16·16·S·8.5×10²³ fits signed 128 bits. State accumulators use only h=1 and at most 6·64·binom(66,3) products of numbers at most 8.5×10¹⁴+1 per highest layer. Initial coarse integer packing failed on small high-photon components. The refined packing keeps the original 100-tick tolerance. Replay also rejects a corrupted witness.

The [energy centers](levels.txt) use the LAW-0194 format with optional per-momentum state data between vertical bars for h=1. [Raw scores](scores.csv) retain the original kinematic comparison as a control. All energy and score endpoints there use 10¹⁰ units. The decisions above use [regime-adjusted results](rescore.csv). Weight code 4 tests a smaller exploratory grid, so raw counts across codes are not paired estimates.
