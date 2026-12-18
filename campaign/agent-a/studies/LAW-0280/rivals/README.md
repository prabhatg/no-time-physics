# What would establish the linearized gravitational kinetic term?

**Independent mathematical review.** Input shared with the main calculation was the free four-dimensional Wilson symbol at mass 1/4, unit Wilson parameter, external gauge links, symmetric inverse frame source in the Dirac difference and two axis tests. No loop estimates entered this derivation. [Design](design.md) · [Extra test](extended.md) · [Symbolic calculation and Z3](classify.py) · [Results](classify.log) · [Lean](Ward.lean)

## Nine coefficients, one gravitational target

Consider the homogeneous two-derivative term of the quadratic effective action for a real symmetric field h in four Euclidean dimensions. Work around a stationary flat background with no zero-order terms in this test. Assume translation symmetry, all coordinate permutations and independent coordinate reflections. For one real Fourier polarization write Q=q², t=tr h, d=hq. Denote the coefficients A,B,C,D,E,F,K,L,U in order for the following nine forms.

    Q tr(h²), Q t², d·d, t q·d,
    Q Σᵢ hᵢᵢ², t Σᵢ qᵢ² hᵢᵢ, Σᵢⱼ qᵢ² hᵢⱼ²,
    Σᵢ qᵢ hᵢᵢ dᵢ, Σᵢ qᵢ² hᵢᵢ².

Reflections require each index to occur an even number of times among the six slots of q q h h. Exactly 100 monomials survive with nine permutation orbits. Their orbit sums span the invariant space. Exact symbolic rank nine proves the listed invariant basis spans too. For complex amplitudes pair opposite Fourier modes by polarization.

Impose the linearized coordinate Ward identity by taking the term linear in the shift h→h+qaᵀ+aqᵀ for arbitrary a. All 124 polynomial coefficient rows have rank eight. Their common kernel is

    (A,B,C,D,E,F,K,L,U) = A (1,−1,−2,2,0,0,0,0,0).

This is the Fierz–Pauli kinetic form. The overall strength and its sign are free. [Lean](Ward.lean) proves necessity from eight explicit original rows and cancellation of the contracted variation. SymPy constructs those rows and Z3 checks the full system. U(1) gauge covariance and freedom to rotate local spin frames do not imply coordinate gauge symmetry. The test assumes the stated metric variable and flat stationary background. It does not cover a gauge-fixed kernel without undoing gauge fixing, higher-derivative terms or extra fields mixing with h.

## An invisible contact

Define H=(eᵀe−I)/2 for an inverse frame with coordinate columns, so H=h+O(h²). At site x add the following scalar times identity to the fermion operator.

    δm(x) = λ Σᵢⱼ [∇ᶜᵢ Hᵢⱼ(x)]² + μ Σᵢ [∇ᶜᵢ Hᵢᵢ(x)]²

Here ∇ᶜ is the centered difference. Square each component before summation. The source is local and frame invariant, preserves the gauge law, and leaves the free vacuum and every first vertex unchanged. Its leading change in −log det is −r Σₓ δm(x), where

    r = tr_spin D⁻¹(x,x) = average_p 4M/(M²+Σ sin² pᵢ) > 0,
    M = 1/4 + Σ(1−cos pᵢ).

On the periodic 4⁴ grid r=0.965747868152 from an exact fraction. Thus this two-parameter rival shifts K and U independently by −rλ and −rμ in the quadratic action, twice these values in its Hessian. A single parameter λ already suffices. For an axis momentum, transverse h has the corresponding row zero. Both contacts vanish for such probes even at finite momentum to quadratic order in h.

The same construction spans all nine coefficients if arbitrary scalar contacts are allowed. In each invariant, distribute the two q factors one to each copy of H as centered derivatives. Opposite Fourier momenta give (i sin qᵢ)(−i sin qⱼ)=qᵢ qⱼ+O(|q|⁴). Each such source is quadratic and independent at this order. A chosen kinetic target can consequently be built into the source. Imposing the Ward identity in this enlarged class takes eight linear conditions, leaving the overall coefficient free. This argument concerns the weak-source functional. It says nothing about a fully dynamical coordinate-covariant completion.

## A complete low-momentum measurement design

Normalize each response by Q tr(h²), using the same convention throughout. Let x,y,z,w be coordinate units, P(v)=vvᵀ, S(v,u)=vuᵀ+uvᵀ, v=x−y. The first four rows are transverse traceless (TT). The last column is the target for A=1.

| Reading | q direction | h | Target |
|---|---|---|---:|
| b | w | S(x,y) | 1 |
| c | w | P(x)−P(y) | 1 |
| r₁ | x+y | S(v,z) | 1 |
| s | x+y | P(v)−2P(z) | 1 |
| 5 | w | P(w) | 0 |
| 6 | w | S(x,w) | 0 |
| 7 | w | P(x) | 0 |
| 8 | w | P(x)+P(w) | 0 |
| 9 | x+y | P(x)+S(x,y) | 0 |

The separate oblique probe q along x+y with h=P(z)−P(w) gives c for every kernel in this class, since only A and E enter. It is a useful consistency check but supplies no extra rank. The four TT measurements determine exactly A=b, E=c−b, K=4(r₁−b), U=8(s−r₁)−6(c−b). Even perfect TT agreement misses five coefficients. Adding t²Q changes B and passes every TT test. Another rival has A=1, B=−1, C=−2, D=5, F=−3, all others zero. It passes rows 1–8 and returns one in row 9. Our first proposed row 9 with P(x) failed at rank eight, as did S(x,y). The exploratory sum of both sources gives determinant 1/384. The [logged inverse](classify.log) enables full reconstruction. If each normalized reading has absolute error ≤δ, the worst component error is bounded by 32δ from the largest inverse row sum. This bound does not cover a shared normalization bias or finite-q contamination.

For example, start at A=1 with the Ward solution and shift K by one. Axis TT remains one while the oblique cross response is 5/4. Under continuation along w, the projected cross kernel becomes |p|²−ω²+|p|²/4. This demonstrates a missing condition for universal propagation. A physical pole still requires the full constrained dynamics and stability. These are external source tests. No lapse instrument, dynamical backreaction, physical graviton speed or nonlinear Ward identity has been established.

Run `bash replay.sh` with the parent environment, SymPy 1.14.0 and Z3 4.15.4. Six checked Lean statements and four UNSAT plus three SAT queries. Geometry of the perturbation, determinant expansion and physical interpretation are analytical.
