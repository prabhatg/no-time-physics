# A finite gravitational meter

[Forecast](plan.md) · [Methods](methods.md) · [Lean](Angular.lean) · [Arb designs](grid.py) · [Data](grid.csv) · [Angular attack](leak.md) · [Certificate](leak.py) · [Scores](leak.log)

## One interaction, two moving beams

**Model.** Start from [the earlier null solution](../LAW-0225/pulse.md). With ℏ=c=1, the prescribed wave obeys Δ⊥Φ=16πG f e. The test mode of positive null momentum p acquires phase −4Gp∫e log r. See also [Adamo et al.](https://arxiv.org/abs/2112.09113). Promote that phase to an effective **reciprocal** paraxial interaction. Here s is an externally chosen overlap parameter. With full coupling g=1 or rival g=1/2, use

    H(s)=K+f(s)V,   K=Σₗ −Δₗ/(2mₗ),   ∫₀ᵀ f ds=1,   f≥0,
    V=4gG Σᵢⱼ eᵢ pⱼ ℓd(Xᵢ−Yⱼ),  mₗ ∈ {eᵢ,pⱼ},  Σeᵢ=Q,  pⱼ=p/N.
    ℓd(r)=log r outside d,  log d−1/2+r²/(2d²) inside.

A common reference length in the log cancels. This is the average over a uniform disk by the radial Poisson equation, with slope ≤1/d and weak Laplacian ≤2/d². Smoothing matters. Acting on a smooth, nonzero coincidence amplitude with a point log phase gives a divergent kinetic integral ∫dr/r. Equal and opposite gradients conserve joint transverse momentum exactly. This postulate omits longitudinal recoil, radiation, nonlinear gravitational constraints and self-interactions within either parallel beam. It uses a background transverse metric. It is not a two-wave Einstein solution.

**Instrument.** The source includes all accessible auxiliaries, with positive longitudinal momentum at most Q=E+B in every incoming sector. A mean budget permits rare overshoots. The rival may entangle the visible carrier E with arbitrary incident hidden configurations. A fresh meter is in a product state with this input. A private fair bit selects radius r=a or Ra. A separate uniform angle φ rotates N equispaced centers together. Cartesian offsets are independent translates of the *same* packet on both rails. Neither a label, a purification of φ, nor any outgoing meter record enters source recovery. After tracing the meter apply any common channel and sign observable of norm at most one. Hence

    |S|=|⟨Y⟩Ra−⟨Y⟩a|/2 ≤ D(ρRa,ρa),   D=half trace norm.

Use L=log R, χ=4GEpL, λ=4gGQp, c=λL/2. In an ideal uniform ring the relative potential of a point at distance h is log max(Ra,h)−log max(a,h) in [0,L]. The old ceiling sin c for c≤π/2 is exact there. A finite privately rotated meter need not obey it.

## A counterexample with no leaked setting

**Analytical reduction and Arb certificate.** Take one ray, R=4, d=.05a, χ=π/3, g=.5, B=.5E. Prepare equal coherent branches centered at zero and uniformly spread on the circle of radius Ra. The hidden and visible momenta move together. The source can retain an angular register controlling translations of both packets and undo those translations after the impulse. Trace out the ray. By rotational averaging the central mode and the constant angular mode form a block

    vᵣ vᵣ†,    vᵣ=(exp(−iλ log r), ⟨exp(−iλℓd(|Ra−r exp(iφ)|))⟩φ)/√2.

Pool all other modes into one outcome. For the difference of the blocks let h be its second diagonal and z its off-diagonal. The first diagonal is zero. The best common binary sign on this reduced record has signal (√(h²+4|z|²)+|h|)/2. It measures the positive versus negative subspaces of the difference, with the pooled outcome signed by −h. It needs no angle readout. This is an attack on a universal ceiling for arbitrary inputs and common recovery, not on a trusted two-spot source.

At 32,768 angular samples [Arb](leak.log) gives .396358008 rounded. A Lipschitz bound λR/d in units a=1 gives mean error ≤λRπ/(2dn) per rail by integrating distance to the nearest grid node. To bound the block error, partition the continuous source circle into n normalized uniform cells, replacing the phase within each cell by its value at the center relative to the meter. The latter partition rotates with the meter, so compare the pooled channel directly. The pure vector (central amplitude, angular wave) can be unitarily rearranged within the annulus by an angle shift fixing the constant function. Round the relative-angle wave to cell centers. Its constant projection is exactly the discrete mean, the orthogonal weight is its complement, and its norm discrepancy is bounded by λRπ/(√3 d n √2) from the rms cell distance. Dephase the two blocks before comparing. Contractivity gives the conservative two-rail allowance .004346.

Translating compact packets of radius .00005a about every ideal position changes the joint state by at most 2λ(.00005a)/d per rail, costing .002267 in total. Thus **|S|>.389 while sin(π/8)<.383**. The register can be approximated by finitely many angular cells with another arbitrarily small Lipschitz error. At fixed momentum and packet fractions, increasing a makes the finite-time error below arbitrarily small at fixed T. The discrete comparison in [the scan](leak.log) alone would not certify this. Both R=2, χ=π/3 controls fall below the old bound.

## Bound A with a kinetic budget

**Analysis.** Purify both outputs using the same angle and offsets. For the impulsive diagonal interaction their overlap, up to a common centering phase, is the characteristic function of the relative phase in the joint input position distribution. Rail-dependent meter translations can be undone on the traced system. The log has cosine coefficients −qᵏ/k with q=min(h/r,r/h), from the power series, including the circle limit in mean square. The polygon retains multiples of N. For a single rail or the rail difference the squared centered norm is at most

    A=Σₖ≥₁ 1/(2k²N²)=π²/(12N²).

For the difference use |q₁ᵏ−q₂ᵏ|≤1. Positive mass averaging and disk convolution preserve the bound by convexity. Averaging iid translated offsets at fixed angle also gives one common convolution. Their remaining independent variance is at most 4σ²/(Nd²) from the slope 2/d and rms radial offset σ. For each source configuration the angular mean lies in [0,λL]. The second moment about c is therefore at most

    b²=c²+λ²[A+4σ²/(Nd²)].

For 0<b≤π/2, cos x≥cos b−(sin b/b)(x²−b²)/2 globally. [Lean](Angular.lean) proves this tangent inequality and the finite weighted overlap and signal consequence. Integration gives real overlap ≥cos b. Pure-state distinguishability and partial trace give D≤sin b. Zero coupling gives zero. Clip at unity outside the certified range. A norm error ε per state adds at most 2ε.

For finite time set aₗ=4gG mₗ Popp/d, bₗ=2aₗ/d with Popp equal to the opposite total momentum, kₗ=‖∇ₗψ‖, F(s)=∫₀ˢ f and t̄=∫sf(s)ds. Compare exact evolution to free evolution after an initial kick. Two bounds on the vector error are

    εfixed ≤ t̄ Σₗ [bₗ/2+aₗ(kₗ+aₗ)]/mₗ,
    εform² ≤ 2t̄ Σₗ aₗ(kₗ+aₗ)/mₗ.

In the free interaction picture compare V(s)=exp(iKs)V exp(−iKs) with V on the comparator exp(−iF V)ψ. Integrate the commutator i[K,V] from 0 to s. Free propagation preserves each gradient norm. The force bound gives kₗ+F aₗ for either state by integrating the differentiated equation. The operator commutator on the comparator gives the first estimate by Duhamel. For the second differentiate the overlap of the two states. Integration by parts bounds the commutator between them by the average of the two gradient norms times aₗ/mₗ, with no Laplacian term. Twice the loss of real overlap gives squared vector error. Use smooth finite-energy inputs with finite log moments, or take form limits. Purifications work unchanged. Since Σsource kₗ≤√(2Q Ksource), the second estimate is independent of hidden carrier count. Use Ksource≤.01Q in A.

## Bound B without a hidden kinetic limit

**Analysis.** Compare against a source Hamiltonian driven by the conditional mean of V over the freely evolving meter, with angle purified inside that inaccessible meter. Use the interaction picture of this product reference. For P the initial meter ray projector tensored with source identity, the residual W satisfies PWP=0. Its off-diagonal norm is at most

    ‖(1−P)WP‖ ≤ e(s)=f(s)λ√[A+(σ²+(s N k₀/p)²)/(Nd²)].

Indeed its square is the largest conditional variance over source positions. Use the single-rail Fourier estimate and the free variance of a real translated packet. Conjugating the source operators does not change that norm. The orthogonal amplitude is bounded by J=∫e via variation of constants in the complementary subspace. The change in the projected vector is at most J²/2 by integrating the return coupling. Cross terms vanish on tracing out the meter. The projected density contributes at most J²/2 in trace distance and the lost weight contributes another J²/2.

For the two reference Hamiltonians the pointwise mean difference stays in [0,λLf] by common translated free spreading and the circle identity. Subtract its midpoint from the relative generator. The unit-vector path length after this rephasing is ≤c. The endpoint overlap is at least cos c in real part for c≤π/2. This proves

    |S| ≤ min(1, sin c + 2J²).

The grid upper-bounds J by using the final width throughout. Arbitrary hidden speeds here mean a mathematical bound within the chosen Hamiltonian. A real paraxial beam still requires small transverse gradients. Meter purification access or angle-conditioned preparation invalidates this argument. [Apparatus costs and visible signal](apparatus.md) complete the comparison.
