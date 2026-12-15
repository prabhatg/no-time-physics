# Can a positive rival split the metric response?

**Yes at quadratic order.** Use the unique signed-permutation metric kinetic term in [the classification](README.md) with canonical field H=√B h/2. Keep the electromagnetic and charged laws unchanged. Add six real neutral fields uᵢⱼ, one for each unordered pair of different axes. Each has inverse propagator p²+μ² and the pair labels permute without a sign. For each i<j put

$$
w_{ij}=p_i e_j-p_j e_i,\qquad V_{ij}=w_{ij}w_{ij}^T,\qquad
S_{\rm mix}=\delta\sum_{i<j} u_{ij}\,V_{ij}:H .
$$

The colon denotes a full index contraction. Each coupling uses twice a diagonal linearized curvature. It is invariant since Vp=0. Flipping an axis transforms the two w factors with the same extra sign, so all signed permutations survive. The mixed theory is local and has two derivatives. At fixed flat metric its neutral determinant is independent of the charged fields. Inverting the u kernel adds a term proportional to −δ²Σ(V:H)²/(p²+μ²) to the metric kernel. At μ=0 this is order p² but generally nonanalytic at the origin. At positive μ it is order p⁴ and belongs to the higher-derivative space identified in ward.log.

This rival changes the allowed light spectrum of the theory. It neither follows from the compact Wilson action nor asserts the six fields exist. It tests whether the stated symmetries by themselves rule them out.

## Propagating modes and stability

Choose nonzero spatial momentum and divide the kinetic pencil by |q|². Use |q|=1, s=p₀², P=1+s, m=μ/|q| in these rescaled units. Let a and b label axis pairs. The free metric inverse on conserved sources trace-reverses them and divides by P, obtained from F with the gauge fixing of [the parent calculation](README.md). Thus integrating H gives the u kernel

$$
(P+m^2)I-\delta^2 N(s)/P,\qquad
N_{ab}(s)=V_a:V_b-\tfrac12\mathrm{tr}(V_a)\mathrm{tr}(V_b).
$$

Each entry is a polynomial of degree at most two in s. Let U(s) be the two-by-six matrix projecting spatial V onto an orthonormal transverse traceless basis. It is linear in s. At s=−1 we have N=UᵀU. To see this, rotate the spatial coordinate basis for the contraction so that p=(i,0,0,1). Transversality sets V₃ν=−iV₀ν. Index 0 and 3 contributions cancel in every trace and contraction. The two-dimensional trace subtraction is exactly the traceless projection. This is a basis change in a tensor calculation and requires no continuum rotation symmetry of the fields.

Retain the two transverse traceless metric components. Their free kernel is P I, and their mixed block is δU(s). Eliminating the other metric components adds −δ²(N−UᵀU)/P to the u block. The numerator vanishes at −1, so the resulting eight-dimensional pencil sM+K is affine. This also follows by splitting the gauge-fixed inverse into the two physical polarizations and the remainder on conserved sources. The Schur complements of the unit two-by-two blocks of M and K are

$$
I-\delta^2 N_2,\qquad (1+m^2)I-\delta^2 N(0),
$$

where N₂ denotes the coefficient of s². For real p put the six row vectors w into L. Then LᵀL=p²I−ppᵀ. For any real u,

$$
u^T N u\le \| L^T\mathrm{diag}(u)L\|_F^2
\le (p^2)^2\|u\|^2 .
$$

The second inequality follows by bounding both exterior factors by their operator norm |p|. Evaluate at s=0 and take the leading coefficient as s→∞. Both Schur complements are positive definite for |δ|<1. Thus the retained kinetic and restoring forms are positive for all nonzero q. The continuation s=−ω²/|q|² gives real speeds and nonnegative spectral weights in this sector. This is a free constrained stability test. It does not give a lattice reflection-positivity theorem, prove nonlinear constraint closure or ensure propagation inside an externally fixed light cone.

## Discriminator with the photon held fixed

For propagation along axis 3 the cross polarization decouples. The plus polarization couples to (u₀₁−u₀₂)/√2 and (u₁₃−u₂₃)/√2 with strengths δs and δ. At m=0 its two shifted poles satisfy

$$
(1-c^2)^2=\delta^2(1+c^4),\qquad
c_\pm^2=\frac{1\pm |\delta|\sqrt{2-\delta^2}}{1-\delta^2}.
$$

At δ=.5 the two axial speeds are .671875 and 1.488372 with positive metric weights .41469 and .91864. The cross and photon speeds remain 1. The faster signal would violate a separately imposed universal unit causal bound. At μ=.1 and |q|=.001 the gapless plus branch has speed ratio .999975. A nonzero auxiliary mass removes this leading infrared violation.

For a conserved static density source set aᵢ=(Vᵢ)₀₀−tr(Vᵢ)/2 at s=0. The positive factor multiplying the ordinary attractive Einstein lapse response is

$$
1+2\delta^2 a^T[(1+m^2)I-\delta^2N(0)]^{-1}a.
$$

At zero gap and δ=.5 it is 1.48148 axially, 1.28831 for a spatial face diagonal and 1.22628 for the spatial body diagonal. Ratios eliminate B. A test with two orientations and a polarization-resolved pulse could therefore distinguish this example even with an uncertain absolute force scale. No coefficient was fitted to observed speeds. Quantum metric feedback into matter could generate further corrections. The result concerns the specified linearized extension.

[Waves](waves.log) gives the eight frequencies divided by |q|, then the summed physical metric weights per distinct frequency and the static factor. A first field choice [shifted](shifted.log) put U(−1) into the off-diagonal block for all s. Its metric variable differs by a linear combination of u. It agrees on speeds and the correctly sourced static response, but its reported weights are for the shifted field. The final evaluator keeps the full U(s) to read the original metric. Replay compares both, tests the unreduced source kernel at three frequencies and samples 400 random directions for each of two mixings. Only the analytic positivity argument covers every direction.
