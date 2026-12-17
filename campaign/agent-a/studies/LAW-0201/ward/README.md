# Which neutral mode does supersymmetry predict?

**Certified under the one-loop reduction.** The [two-scalar, one-Dirac count](../../LAW-0200/common/README.md) is one N=2 hypermultiplet. In a continuum subtraction scheme its gauge and neutral responses have positive cuts, Z=2B, and the flat vacuum contribution vanishes. Promoting that result to a dynamical positive completion encounters two failures. The vector multiplet scalar has no massive pole below the charged continuum in this approximation. Extrapolating the resummed one-loop kernel far into the ultraviolet produces a Euclidean pole.

**Proved algebra, conditional symmetry statement.** With a fully supersymmetric current source, the identity extends to connected correlators under unbroken symmetry. Gauging changes which correlators to compare. Any massive pole of the gauged moment map must have a photon partner with a fixed residue ratio. The [source audit](source.md) separates this implication from a claim of all-order mass protection.

**Certified in a leading weak-binding model.** At e²=1/8 the attractive long-range interaction in a separate two-flavor test gives a mass deficit of .00009895. Neither prior mass target is reproduced. [Exchange and phase tests](exchange.md) derive the moving response using the field and both charged kinetic terms.

[Initial plan](plan.md) · [Agent B extension](split.md) · [High-energy test](high.md) · [Lean](Degenerate.lean) · [Dirac traces and SMT](trace.py) · [Arb results](split.log) · [Replay](replay.sh)

## Action and vertices

Use flat Minkowski space in four dimensions, canonical chiral hyperfields Qᵢ and Q̃ᵢ of opposite unit charges, a real Abelian vector superfield V and neutral chiral Φ. Specify the rigid action in N=1 superspace by

    K = a Φ†Φ + Σ (Qᵢ† exp(2V) Qᵢ + Q̃ᵢ† exp(−2V) Q̃ᵢ)
    chiral integrand = a Wα Wα/4 + Σ Q̃ᵢ (mᵢ + √2 Φ) Qᵢ
    Wα = −D̄²DαV/4.

Integrate K over full superspace and the chiral part over half superspace plus its Hermitian conjugate. No Fayet–Iliopoulos term or soft breaking initially. Choose zero scalar expectation, a>0. Rescaling V, Φ by 1/√a gives canonical fields, e₀=1/√a and Yukawa √2 e₀. This includes photino and adjoint-fermion couplings, covariant derivatives and their quadratic contacts. The potential after eliminating auxiliaries is

    Σ |mᵢ+√2 φ|² (|qᵢ|²+|q̃ᵢ|²)
    + (Σ (|qᵢ|²−|q̃ᵢ|²))²/(2a) + 2|Σ q̃ᵢ qᵢ|²/a.

Here φ belongs to Φ. The last term involves the neutral bilinear O=Σ q̃ᵢ qᵢ, the off-diagonal insertion of LAW-0200 written in the equal-charge basis (q,q̃*). φ has mass dimension one and couples to the diagonal density and the Dirac mass. The old h has dimension two and couples to O. Its natural off-shell relative is the complex auxiliary of Φ.

Integrating a real Euclidean contour for a complex source with weight g⁻¹|h|² + h*O + hO* would give **−g|O|²** by completing the square before any amplitude restriction. The eliminated supersymmetric auxiliary gives **+2|O|²/a**. Equating them would need g⁻¹=−a/2. A convergent positive auxiliary Gaussian for the latter uses imaginary linear coupling. The [minor identity](Hyper.lean) excludes sign reversal by positive mixing of two such Gaussian auxiliaries in the direct channel. Crossed interactions remain possible. The full one-flavor quartic is (|q|²+|q̃|²)²/(2a).

## Common determinant

Use one unit-mass hypermultiplet. Dimensional reduction keeps four spin components while integrating in 4−2ε dimensions. Only the subtracted four-dimensional answer is used to test spectra. No positive Hilbert-space interpretation of a fractional-dimensional regulator is assumed. At Euclidean z=Q², t=u(1−u), squared mass M, define the DR-bar finite parts

    L_M(t,z) = −log[(M+tz)/μ²]/(16π²),   B_M(z)=∫₀¹ L_M du,
    T(M) = M[log(M/μ²)−1]/(16π²).

With scalar squared mass X and fermion squared mass 1,

    Z(z) = ∫₀¹ [2(1−2u)² L_X + 8t L_1] du.

For X=1, Z=2B₁ by polynomial identity. The scalar-loop coefficient of φ*φ is 4T(X)−4B_X. The Dirac trace with two chiral projectors gives −4p·(p+Q). Reducing against both denominators yields −4T(1)+(4+2z)B₁. The holomorphic coefficient of φ² is −2B_X+2B₁. Hence at degeneracy the total mixed inverse is z[a+2B₁(z)] including the local kinetic term. The tadpoles and holomorphic term cancel. [Exact Clifford contractions](trace.py) and [Lean](Degenerate.lean) check these identities. Matching the renormalized electric work chooses a=d−2B₁(0), d=1/e². The two massive targets require B₁(−s)>B₁(0)>0. Thus −s[a+2B₁(−s)] cannot vanish for 0<s<4. The scalar remains massless at this order.

**Certified comparison at μ=256.** The old contact, regulated by the signed finite sum at Λ=256, and the DR-bar contact have different subtraction constants. The last column removes that convention within dimensional reduction.

| Target | Prior g⁻¹ | Required B₁(−s) | B₁(−s)−B₁(0) |
|---|---:|---:|---:|
|1.50|.06721205|.07342312|.00319262|
|1.99|.07481478|.08102589|.01079540|

With d=8 the auxiliary identification gives −3.92977 instead. At P=2 and z=1/16,1/4 the inverse slopes a+Z are 7.99986889 and 7.99948503. Both use the same zero-momentum calibration. For static P=1,2, the work of a unit mean-square density is .06251505 and .01563720. For d=4, B₁ is unchanged and a+Z decreases by exactly four.

## Positivity and its scope

Above threshold write r_M=√(1−4M/s), zero below. With continuation z=−s−i0, Im B_M/π=r_M/(16π²). Integrating the two Feynman numerators gives Im Z/π=[2r_X³+2r₁(3−r₁²)]/(48π²). Both are nonnegative and the latter equals twice the former at degeneracy. The transverse propagator 1/[z(a+Z)] then has a positive continuum cut and positive massless weight 1/d. The scalar has the same inverse kernel. This checks the physical cuts after subtraction, without negative regulator thresholds.

**Certified failure of unrestricted one-loop resummation.** The coefficient a+Z(z)=d−J(z)/(8π²), J=∫ log(1+zt)du, decreases strictly for z>0. For z>0,

    0 < J−log z+2 < 2π/√z

by log(1+x)≤2√x, ∫log t du=−2 and ∫du/√t=π. [Arb and SMT](landau.py) put the Euclidean zero at log z within 10⁻²⁰ below 2+8π²d, around 317.83 for d=4 and 633.65 for d=8. This is far outside perturbative control. It excludes a literal positive all-scale propagator of this resummed form. The interacting ultraviolet theory remains open.

## Split determinant, vacuum and gravity

Change X=(1+δ)² by a common soft scalar mass term, retaining the same vertices and fermion mass. Hold φ=0 with an external source if necessary. [Lean](Degenerate.lean) gives Str 1=0, Str m²=4(X−1), Str m⁴=4(X²−1) for the hypermultiplet. The massless vector multiplet has four physical boson and four fermion states. Its free scaleless vacuum and curvature integrals vanish in this scheme. We use the same dimensional finite parts for the ordinary covariant bulk heat coefficients, as given in [the prior comparison](../../LAW-0200/common/README.md). This is a continuation of the one-loop coefficients, without claiming a rigid supersymmetric background for arbitrary metrics.

    U(M)=M²[log(M/μ²)−3/2]/(16π²)
    ρ = U(X)−U(1),    F = 0
    1/G = [2(1/6−ξ)T(X)+T(1)/6]/π
    Z(0)−2B_X(0) = log X/(12π²).

The tensor is covariant, so the coefficient of a preferred frame vanishes for every split. This is imposed by construction. We set finite local vacuum and Einstein terms to zero at each subtraction scale. Varying μ without compensating local shifts tests scheme dependence. With φ=(R+iI)/√2 the fixed-background derivative ∂ρ/∂R and the I curvature are both 4[T(X)−T(1)]. The R curvature adds 8 log X/(16π²). A pure linear counterforce cannot stabilize a negative curvature.

**Certified finite parts at μ=16**, minimal ξ=0, rounded in mass units.

| δ | ρ | F | 1/G | ∂ρ/∂R | R curvature |
|---:|---:|---:|---:|---:|---:|
|−1/8|.017471|0|−.005703|.033678|.020148|
|−1/32|.004967|0|−.006366|.008691|.005474|
|0|0|0|−.006597|0|0|
|1/32|−.005403|0|−.006832|−.008866|−.005748|
|1/8|−.024460|0|−.007564|−.036486|−.024552|

The negative induced coefficient under these conventions fails the positive Newton gate. Choosing ξ=1/6 removes its scalar part. Local curvature, vacuum and gauge terms need independent renormalization conditions. No value of a cosmological integration constant is selected.

[split.log](split.log) uses lower ticks of 10⁻¹² except μ, 32δ, F, d and 100E₀. Split columns after F give ρ,Z(0), the identity defect, minimal and conformal 1/G, tadpole and R curvature. Spacelike columns after d give z,a+Z and work. Timelike columns after 100E₀ give a,B, its change, −a/2 and the scalar inverse. Contacts give old and new cost. The clock, metric and probes are supplied. A fundamental metric remains allowed.

## Prior art and replay

The supersymmetric action and Ward identities are prior theory. See [Auzzi, Shifman and Yung §2.1](https://arxiv.org/abs/hep-th/0606060) for the two-flavor vertices (set FI and deformation to zero and normalize unit charge), [Stöckinger](https://arxiv.org/abs/hep-ph/0503129) for dimensional reduction and its conditions, and [Vassilevich §4](https://arxiv.org/abs/hep-th/0306138) for the heat coefficients. Our test compares their implications with the campaign's neutral pole, current, sign and moving-gap gates. Run bash replay.sh. SMT and Lean check algebraic reductions, Arb checks finite inequalities. Functional integrations, Ward assumptions, continuation and Hamiltonian approximations are analytical inputs.

## Does mass splitting itself create a speed defect?

**Certified control at a finite preferred-frame cutoff.** The answer depends on the regulator. On the [centered lattice](../../LAW-0200/balance/README.md) use the same two scalars and one naive Dirac at eikonal order in an external gauge field. The scalar mass is 1+δ, fermion mass 1, and the time variable is continuous. All eight valleys are included. This comparator has no claim to exact supersymmetry. [Design](lattice.md) · [Arb sums](lattice.py) · [Results](lattice.log)

Let a now denote pitch 2π/W. For either mass let r²=m²a²+u with u=Σ sin² tᵢ. Use normalized Brillouin averages S=⟨r⟩, R=⟨1/r⟩, T=⟨1/r³⟩, I=⟨sin²t₁/r³⟩, J=⟨sin²t₁ sin²t₂/r³⟩. Subscripts b,f select mass. The prior integration by parts applies separately to each. The finite electromagnetic coefficients are

    ρ = 2(S_b−S_f)/a⁴,
    K = (2T_f−I_f + T_b−2I_b)/6,
    D = K−H = (I_f+J_f+2I_b−4J_b)/6,
    c² = 1−D/K,    F_a=π² D/2.

The leading logarithmic coefficient of K is 2/π² regardless of either fixed nonzero mass. The limiting I,J are mass independent by dominated convergence against the integrable inverse distance near each of the eight valleys. Thus the [prior interval](../../LAW-0200/balance/data.log) .49072<F<.49114 still applies to **every fixed split** as a→0. The mass changes finite values and subleading corrections. At neither cutoff is there a universal mass-splitting formula for F independent of how the frame enters.

Use the prior symmetric conformal coupling Dᵢ→exp(−φ/2) Dᵢ exp(−φ/2), here φ a spatial frame source. For spatially uniform φ each scalar mode has frequency x=r/a and linear insertion −2u φ/a². In −½Tr(GδK GδK) the two-line integral is 1/[x(4x²+ν²)]. Expanding to order ν² with the momentum measure gives the scalar temporal cost C(m)/a², C=⟨u²/r⁵⟩/8. The quadratic contact carries no temporal derivative. Replace the original two scalars in the balanced result to obtain

    Cτ = [3 I_f/4 + 2(C_b−C_f)]/a²,    (1/G)_time=−8π Cτ/3.

All 20 tested costs are positive, giving negative inverse G under this one-coefficient identification. The earlier spatial and lapse failures at degeneracy remain. At W=64, δ=−1/8,0,1/8 the vacuum densities are approximately −21.980,0,+24.866, the speeds .90622,.90490,.90377, and the inverse G fits −194.82,−193.39,−191.85. These are bare lattice densities. They cannot be compared directly to a subtracted dimensional finite part without specifying local terms.

The implementation reuses the prior closed-walk recurrence. For the inverse fifth power the normalized R series gains (4j+1)(4j+3)/3 at even order 2j. All tails are bounded termwise by (4j+3)² qʲ with q=[3/(3+2m²a²)]². Beyond 10,000 terms the majorant has decreasing consecutive ratios below one. Columns give W,32δ then ρ,c,F_a,Cτ,(1/G)_time rounded down in 10⁻⁸ ticks.
