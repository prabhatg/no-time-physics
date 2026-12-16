# A continuous turn ratio still misses whole intervals

[Forecast](plan.md) · [Fourth-step extension](follow.md) · [Lean](Turn.lean) · [Geometry, Z3 and Arb](verify.py) · [Scores](verify.log)

**Physical challenge.** The conformal order allows continuous, reciprocally related ratios of successive squared chord lengths. Nevertheless, a three-hop measurement can miss a whole open region even when all its pairwise readings are individually possible. With both chart cutoffs removed there is a different, exact obstruction at four hops. No statistical claim about actual detectors is implied.

## What is being tested?

Use the [parent chart](../plan.md) and its single-step normalization. Write p_i=x_i−x_{i−1} for successive future causal displacements, σᵢⱼ=(x_i−x_j)², and nᵢⱼ=b_i b_j σᵢⱼ/2 for the negative integral inner product of the two ambient lifts. This integer condition applies even to nonadjacent sites. First test the positive massless kernels δ₊(p_i²), with any constant weight applied on both sides. The subscript includes future orientation. Then use the full [off-diagonal response](../../LAW-0216/probe/README.md)

    K = −d δ₊(p²) + f(√(p²)) θ₊(p²),    d=M₂/(2π).

The observable integrates the product of the same kernel over the intermediate positions, with all points on the same realization. It can be tested as the joint response to localized interventions, or reconstructed by scanning several detector gates and then binning inferred intervals. The gates must not alter the preparation, and diagonal contacts must be removed. The endpoint results below are densities in endpoint four-volume. They can also be integrated over a compact endpoint patch satisfying the cut. No conditioning on two prescribed exact lattice hits is needed. The comparison requires externally calibrated geometry, phase-sensitive amplitude readout for signed kernels, enough independent trials to resolve small signals, known efficiency and stable supports. Order alone is not assumed to identify the cuts. No reading fixes the absolute duration or distance. A fundamental metric rival remains.

## The positive control

**Analytical and exact arithmetic.** The easiest failure at 1≤b_i≤2 is the empty interval 0<σᵢⱼ<1/2. Even two turns made of null edges cannot produce a total square in [.2,.3]. The continuum two-null convolution is π/2 everywhere in the timelike interior, from integrating one radial delta at half the rest-frame time. This test by itself would miss the new behavior of the three-hop ratio.

In coordinate order (B,C,y⁰,y¹,y²,y³), use these four integer null lifts

    (1, 0, 0, 0, 0, 0)
    (0, 0, 1, 1, 0, 0)
    (0,−1, 0, 0, 0, 0)
    (0,−3,−1, 0,−1, 0).

Consecutive products vanish. The other n values in order 02,13,03 are 1,1,3. [SymPy](verify.log) gives Gram determinant one. Integral pairing against these vectors followed by multiplication by the integral inverse Gram matrix recovers integral coefficients, so each consecutive pair generates a saturated plane and all four vectors are primitive. Their span has signature (2,2) by its null two-plane and nondegeneracy.

Set A=σ₀₂, B′=σ₁₃, C′=σ₀₃. For b values near 3/2 one has

    A=2/(b₀ b₂),    B′=2/(b₁ b₃),    C′=6/(b₀ b₃),    C′>A+B′.

These products are realized by three future null steps in three orthogonal spatial directions, with positive depths u,v,w satisfying 2uv=A, 2vw=B′, 2uw=C′−A−B′. These equations have the unique positive solution obtained by squaring each depth, for example u²=A(C′−A−B′)/(2B′). Start at x₀=0 and form the new lifts with these b values. The matching nondegenerate Gram matrices define an isometry between spans. Extend over their negative definite orthogonal complements by any orthonormal identification. The real isometry can be chosen in the connected group for the lattice-image problem. If necessary, precompose with integer sign flips of y⁰ or y¹, separately changing the two orientation components but preserving the integer lattice. Open neighborhoods of this configuration have positive Haar probability. These are support statements, with no claim of a specific path intensity.

**No atoms for the adjacent ratio.** On a fixed ordered three-null path with A,B′>0, the ratio is a rational constant times b₁ b₃/(b₀ b₂). An ambient shear

    (B,C,y) ↦ (B−u·y−C u²/2, C, y+C u)

preserves the form and lies in the connected group. Along infinitesimal temporal u the derivative of the log ratio is −(x₁+x₃−x₀−x₂)⁰, strictly negative since the first and third steps are future and nonzero. Thus each prescribed ratio level is Haar-null by local coordinates, including cutoffs by restriction. This holds simultaneously over countably many integer paths, and for any finite path-weighted expectation. The construction genuinely evades the older [single-spacing ratio obstruction](../../LAW-0216/probe/README.md). Under y↦−y and path reversal the ratio inverts. Conjugation by this integral reflection preserves the connected-group Haar law and the b cuts. Hence reciprocal bins have equal expected weight with symmetric observation windows and reversal-symmetric tags, including the unit saturated-edge rule. Use ordinary translated path counts or their per-volume intensities and require finite expectations. A normalized ratio distribution does not follow from a divergent path count.

## A finite three-hop gap

**Lean and Z3.** Choose

    .51 ≤ A,B′ ≤ .53,     1.25 ≤ C′ ≤ 1.32.

The adjacent integers are positive, forcing b₀,b₃≥1/.53. Therefore 2<n₀₃<3, impossible. [Turn.ends and triple](Turn.lean) prove the implications including endpoints. [Z3](verify.log) verifies individual feasibility, joint rejection, and a wider-band rival. Each pair of sites separately can realize an integer product. The adjacent ratio can even be one. The gate is symmetric under path reversal. In the forecast example, three depth-1/2 null increments with successive spatial cosines −.04 and first-to-last cosine .5 have (A,B′,C′)=(.52,.52,1.29), with a positive definite directional Gram matrix. The detector has nonzero bin widths. With bounded coordinate errors, use interior subbins whose full uncertainty boxes lie within these bounds.

**Quantifying continuum weight.** At fixed timelike endpoint X set T=√C′. Hold the three nonnegative step squares s₁,s₂,s₃ fixed and integrate over the three forward sheets with sum X. Work in the rest frame of X. If the first and last spatial momentum magnitudes are p,q (here these are spatial displacement magnitudes), the first and last sheets give p q dE₁ dE₃ dΩ₁ dΩ₃/4. The middle delta fixes the relative cosine with Jacobian 1/(2pq), leaving angular factor 8π². Since B′=C′+s₁−2TE₁ and A=C′+s₃−2TE₃ the resulting density is

    π²/(4C′) dA dB′

times an indicator for feasible directions and positive depths. Null increments fill the entire triangle A,B′>0, A+B′<C′. Its area is C′²/2. Consequently the gate has at least **1/2178 of the three-null continuum endpoint weight**.

Every contributing causal path in this gate obeys 0≤s_i≤.53 because each single step is contained in a two-step chord. The [parent Bessel bound](../../LAW-0216/probe/README.md) gives |f|≤d/4 for the compact positive 91-group law in this range. Each replacement of a null sheet by a smooth one therefore costs at most .53/4 of the leading magnitude after integrating the new s_i. The triangle plus smooth terms have net negative sign with magnitude at least 2−(1+.53/4)³>.54 relative to the gate's pure three-null amplitude. [Turn.contamination](Turn.lean) checks the last inequality. The photon contribution alone gives d≥1/(18π B_stress), with B_stress=8 ln(2)/3. [Arb](verify.log) gives a full amplitude magnitude above **3.53×10⁻¹⁰** in these units. Signed marks on the same lattice cannot create a path in an empty gate.

The upper cutoff is decisive. At the central triple take b₀=b₃=√(6/1.29), b₁=b₂=2/(.52 b₀). All fit [1,2.2] and the saturated example above applies. More generally for unrestricted positive b choose b₀ freely, b₂=2/(A b₀), b₃=6/(C′ b₀), b₁=2/(B′ b₃). Every interior triple is accessible provided the retention law leaves positive probability in its neighborhood. This statement does not grant finite intensity to an unthinned unbounded chart.

## Four hops, with and without cutoffs

**Analytical, Lean and Z3.** For five sites the cross ratio

    R=σ₀₃ σ₁₄/(σ₁₃ σ₀₄)=n₀₃ n₁₄/(n₁₃ n₀₄)

is rational whenever the denominator is nonzero, by [Turn.cancel](Turn.lean). No bound on b is required. For independent continuum null increments with compact depth cuts away from zero the ratio is atomless. Indeed fix the middle two increments with timelike sum H and the last null increment q. Put the first increment equal to u l for unit-depth null l. Then R is a positive constant times

    (H²+2u l·H)/((H+q)²+2u l·(H+q)).

The derivative is nonzero unless l·[H (H+q)²−(H+q)H²]=0. Its bracket is a nonzero vector because H is timelike and q is nonzero null. The exceptional directions have angular measure zero. The continuous first-depth law proves the assertion. Equality on all smooth local tests would imply equality of locally finite joint measures by approximating compact test functions by sums of products. Rational support excludes this, though ratios of large integers can be arbitrarily dense. No universal finite precision for an unrestricted chart is inferred.

With the original b band one **finite** obstruction survives after allowing every consecutive triple. Choose

    .51≤σ₀₂,σ₁₃,σ₂₄≤.54,    1.55≤σ₀₃,σ₁₄≤1.60,    3.35≤D=σ₀₄≤3.45.

At the centers .525 and 1.575 all shorter chord constraints hold at b_i=√(2/.525). Each triple separately has the explicit saturated lift construction. In the full band, n₁₃=1. The first three gates imply b_i≥1/.54 for every vertex. Hence n₀₃=n₁₄=3 and [Turn.fourth](Turn.lean) forces 6<n₀₄<7. This proof concerns a single lattice even if consecutive steps need not be null.

For the pure four-null continuum write B′=σ₁₃, S=σ₀₃, U=σ₁₄. Combine the two central steps into their sum of square B′. The two-null convolution yields π/2 and a uniform sphere of directions in that sum's rest frame. Applying the preceding three-sheet calculation to the outer two steps and their middle sum leaves π³/(8D) dB′ dS dU on the physical domain B′<S,U<D, S+U−B′<D and SU>B′D. The latter inequalities follow by allowing the cosine between the two outer directions in the middle rest frame to range from −1 to 1. The full four-step endpoint weight equals π³D²/96, by convolving the three-null interior π²σ/8 with one more null sheet.

Restrict B′ to [.52,.53] and S,U to [1.57,1.58]. These ranges lie inside the physical domain throughout the D band. Select the inner splitting direction within Euclidean chord distance .01 of either normal to the two outer spatial directions. The two caps cover fraction 1/20000 of the sphere. The outer-inner cosines have magnitude ≤.01, so the remaining chord squares (S−B′)(1−cos θ)/2 and (U−B′)(1−cos ψ)/2 lie in [.51,.54]. [Z3 and fractions](verify.log) check the inequalities and a conservative lower fraction **1/68439375000** of the pure four-step endpoint weight. This small fraction is a support certificate, with no forecast of practical power. It does not bound cancellations of the full four-step massive kernel.

The three-step and four-step exclusions apply to products visiting actual event sites on a common lattice. Introducing continuous off-site interactions, changing the lattice between observations, adding distinct lattices, or testing only endpoint response changes the experiment. No data were collected. The angular integrations, Haar arguments and interpolation from bins to localized readings are analytical outside Lean.
