# The vacuum count leaves an anisotropic spin response

**Certified obstruction under an analytic determinant reduction.** One complex scalar and two staggered fields cancel the entire flat vacuum energy, including its quartic divergence. The photon defect survives with **.49072 < F < .49114**. Every nonempty nonnegative count has F>0. The balanced determinant also gives a positive spatial conformal cost proportional to that same defect. Its sign, its time coefficient and the lapse response all fail the Einstein test. This single finite-range alternative addresses [B's counting challenge](https://github.com/prabhatg/no-time-physics/pull/435). It does not replace the rounded-band experiments elsewhere in this LAW.

[Plan](plan.md) · [Species convention](fold.md) · [Generalization](general.md) · [Lapse extension](lapse.md) · [Lean](Count.lean) · [Clifford and SMT](algebra.py) · [Arb](certify.py) · [Results](data.log) · [Independent numerical integrals](verify.py)

## A shared operator

Use one infinite spatial cubic lattice, a=2π/W, unit mass and charge, continuous time and compact shifts Tᵢ. Put Dᵢ=(Tᵢ−Tᵢ†)/(2ia). For now E is the anti-Hermitian covariant time derivative. Use the positive Klein-Gordon operator P and the Hamiltonian Dirac operator Q,

    P=−E²+1+Σ Dᵢ²,    Q=E+H,    H=β+Σ αᵢDᵢ.

Here αᵢ and β are four Hermitian Clifford generators. β is the mass matrix. There is no added curvature term. The exact shared free dispersion is x=ρ/a with ρ²=a²+Σuᵢ, uᵢ=sin² tᵢ, tᵢ=apᵢ and Aᵢ=cos² tᵢ. Its group speed squared is ΣuᵢAᵢ/ρ²<1. The scalar hops two sites and splits into eight parity sublattices. All eight valleys enter the count. This is a different free stencil, introduced to put the fermion and the scalar on equal terms.

**Proved finite counting and certified matrix identities.** In the zero-mass limit the eight zeros have components 0 or π. Each Weyl block reverses orientation with every π, giving four plus and four minus. The Dirac field includes both blocks. For even periods use the on-site spin basis O(n)=α₁^n₁ α₂^n₂ α₃^n₃. On link i the transformed matrix is (−1)^(Σ_{j<i} nⱼ) times the identity. The mass becomes (−1)^(Σ nᵢ) β. This is four staggered components with two of each mass sign. They have identical Q†Q spectra since the alternating mass anticommutes with every hopping and commutes with E. Use the real, parity-even log determinant. Phases of a single determinant are outside the test. In the primitive balanced system the two components can have opposite mass signs.

In the reduced Brillouin zone the eight sites of a staggered cell carry three Clifford matrices Γᵢ which flip bit i with the link signs. The product −iΓ₁Γ₂Γ₃ commutes with all three, squares to one and has no diagonal. Its eigenspaces have size four each, or two Weyl tastes per orientation in one staggered field. The Lean theorems prove the sign pairing, vanishing sum, parity flip and dimension implication. The exact matrix checker verifies the folded representation. This leaves vectorlike doublers and gives no net chiral families.

## How the cancellation works

Let brackets mean the normalized average on the angular torus. Write S=⟨ρ⟩. The zero-temperature, unnormal-ordered energy per physical volume is

    ε₀=(b−s/2) S/a⁴

for b complex scalars and s one-component staggered fields. The factor follows from +x for a complex oscillator, −2x for a filled Dirac sea, and four staggered copies per Dirac. Only s=2b cancels even the leading quartic term. With unit time normalization the same equality cancels the whole homogeneous energy at every a. This conditional zero-point result does not select a cosmological integration constant.

For derivation take the doubled balanced count P₂ of two complex scalars and one naive Dirac. Its real action is

    2 Tr log P − ½ Tr_spin,space log(P+V),
    V=Σ_{i<j} αᵢαⱼ [Dᵢ,Dⱼ] + Σ αᵢ [Dᵢ,E].

The scalar part cancels identically. The spin trace of V vanishes and its six Hermitian spin structures are mutually orthogonal with squared trace norm four. The first response is +¼ Tr(P⁻¹V P⁻¹V). A soft electric insertion in direction x carries cos tₓ. A magnetic insertion in plane xy carries cos tₓ cos tᵧ. This follows by commuting the individual shifts at first order, or by differentiating each momentum symbol on its own axis. The time integral of (ω²+x²)⁻² is 1/(4x³) with measure dω/(2π). Thus, writing the local quadratic action as half the electric coefficient K times the electric square plus half Hₘ times the magnetic square, the balanced pair gives

    K₂=⟨Aₓ/(2ρ³)⟩,    H₂=⟨Aₓ Aᵧ/(2ρ³)⟩,    c²=Hₘ/K.

The charged orbital part vanishes from P₂. The spin part does not. For one scalar the ordinary two-order pair response with its static subtraction gives

    K_b=⟨uₓ Aₓ/(4ρ⁵)⟩,     H_b=5⟨uₓ Aₓ uᵧ Aᵧ/(4ρ⁷)⟩.

These follow from [the axial vacuum response](../../LAW-0199/bulk/README.md) by setting f=sin² t/a². They are soft response coefficients on the infinite lattice, without finite-copy radiative corrections.

## No nonnegative count works

**Certified real algebra following periodic integration by parts.** Define T=⟨ρ⁻³⟩, I=⟨uₓ/ρ³⟩ and J=⟨uₓuᵧ/ρ³⟩. For distinct x,y integrate the derivative of sin tᵧ cos tᵧ /ρ⁵ against uₓ Aₓ. Then integrate the derivative of sin tₓ cos tₓ /ρ³ with or without uᵧ. With Δ=K−Hₘ this yields

    K_b=(T−2I)/12,         Δ_b=⟨uₓ Aₓ uᵧ/(2ρ⁵)⟩=(I−2J)/6,
    K₂=(T−I)/2,           Δ₂=(I−J)/2,
    K_s=(2T−I)/24,         Δ_s=(I+J)/24.

The last row is (P₂−2 bosons)/4. Positivity of the original K_b and Δ_b gives T>2I and I>2J>0. Therefore both magnetic coefficients are positive and every count has a strict defect. Lean checks the count inequality for common rational ticks and Z3 checks arbitrary reals, including non-integral mixtures.

As a→0, T=(4/π²) log(1/a)+O(1) from eight neighborhoods of radius r about the simple zeros. Each contributes 4π/(2π)³ times the radial logarithm. Replacing sin² by its quadratic expansion changes the integral by a bounded term. I and J have finite limits by the same power count. Their changes are O(a² log(1/a)) by splitting at r=a. The positive representation of Δ_b remains strictly positive even on a patch away from all zeros. Hence the finite stiffness difference survives. For 1/(1−c²)=log(1/a)/F+O(1), F is the limiting Δ divided by the coefficient of the logarithm in K. The latter is 1/(3π²) for either one boson or one staggered component. The mixed F is the count-weighted average. No convention for the additive constant in the logarithm changes F.

| W | Scalar c | Staggered c | Balanced c | Balanced inverse G from spatial term | Lapse cost | Conformal speed |
|---:|---:|---:|---:|---:|---:|---:|
|8|.59098|.80968|.78704|−.93633|.07710|.62672|
|16|.73449|.85620|.83643|−6.11634|.37166|.64501|
|32|.82377|.89049|.87669|−29.51044|1.60082|.65465|
|64|.87590|.91390|.90490|−125.88619|6.57063|.65875|
| F interval |(.46504,.46639)|(.50343,.50365)|(.49072,.49114)| | | |

**Certified** to the displayed rounding with the formulas above and below. Geometry columns use the smallest integer count b=1,s=2. The inferred inverse G is an inconsistent fit to a single coefficient.

## What geometry the same determinant pays for

Use N=eⁿ and spatial metric e²φ δᵢⱼ. Choose E=N⁻¹ᐟ² ∂τ N⁻¹ᐟ² and replace every Dᵢ by e^(−φ/2) Dᵢ e^(−φ/2) on a flat-density basis. These orderings are inputs and are shared by P and Q. There is no separately fitted metric action. In the primitive count write the pure quadratic terms without a factor of one half,

    Cₓ |∇φ|² + Cτ (∂τφ)² + C_N |∇n|².

For a gradient of φ in direction x the two commutators involving x contribute cos² tₓ (uᵧ+u_z)/a² inside the spin square. A temporal derivative contributes Σuᵢ/a². In a static lapse gradient with flat spatial frame the additional frequency square gives the integral of ω²/(ω²+x²)², equal to 1/(4x). With R=⟨ρ⁻¹⟩ and U=⟨uₓ/ρ⟩ this gives

    Cₓ=(I−J)/(4a²)=Δ_primitive/a²,
    Cτ=3I/(8a²),      C_N=(R−U)/(8a²)>0.

**The soft gauge anisotropy fixes the spatial conformal cost in this model.** The same moment I−J appears in both experiments. The speed √(Cₓ/Cτ) assumes a propagating conformal coordinate with the lapse held fixed. It is neither a transverse graviton speed nor an assertion that this extra scalar must propagate.

Compare with the Euclidean action −∫√g R₄/(16πG) after integrations by parts on a period. Its three corresponding coefficients are −1/(8πG), −3/(8πG), 0. In particular a static lapse alone contributes a total spatial divergence. Here the spatial sign would require G<0, Cτ/Cₓ<3 by I>2J, and a static lapse costs energy. Even allowing signed G fails the shape test. These are necessary restrictions on that gravitational action with this coupling choice. A nonminimal curvature coupling could change the coefficients without touching the flat dispersion. There is no derived universal Newton constant or theory of free fall here.

## How broadly the result applies

**Analytic extension with certified scalar implications.** Replace sin by any fixed, real, smooth, odd finite trigonometric derivative d, d′(0)=1, each axis coupled only through its own covariant shift. Keep the same minimal Pauli term obtained by squaring H. In the doubled balanced count

    Δ₂=⟨d′(tₓ)² [1−d′(tᵧ)²] /(2ρ³)⟩,    ρ²=a²+Σd(tᵢ)².

If an axial point has d′²>1, there is a nearby such point with d≠0. For a²<(d′²−1)d² its group speed exceeds one. Otherwise the integrand is nonnegative and strictly positive on an open patch, since a periodic derivative must pass through zero. The lower bound from that patch survives refinement. For simple zeros K₂ grows only logarithmically, so even the leading logarithmic defect cannot disappear. Extra zeros of lower slope can leave a stronger mismatch. This addresses strict unit speed in the balanced, separable class. It does not set a 1% overspeed floor, cover Wilson mass terms or constrain extra curvature vertices.

## Verification

[Arb](certify.py) encloses the torus integrals by an infinite series with a bounded tail. For a>0 the identities

    I=(R−a²T)/3,    U=(S−a²R)/3,    2J=R−U−(1+a²)I

follow from ρ² and the periodic derivative of sin tₓ cos tₓ/ρ. At a=0 take the finite limits, with a²T→0. Write ρ²=B(1−rX) with B=3/2+a², r=3/(2B), X=Σ cos(2tᵢ)/3. Odd moments vanish. The even moments are closed-walk probabilities

    p_j=⟨X^(2j)⟩=binom(2j,j) A_j /36^j,
    A_j=Σ_{u+v+w=j} multinomial(j,u,v,w)².

To derive the integer recurrence set y=Σ z^j/(j!)², θ=z∂z. Then θ²y=zy, and four differentiations of Y=y³ give θ⁴Y=10zθ²Y+10zθY+(3z−9z²)Y. Equating coefficients gives the recurrence in the evaluator. [Independent integer checks](algebra.py) compare the first terms to direct sums.

In the series for R/ B^(−1/2), each even term is p_j r^(2j) binom(4j,2j)/16^j. The corresponding factors for T and S after their scale factors are 4j+1 and −1/(4j−1). At W≤64 the geometric tail bound after 10,000 terms is below 10⁻¹⁸. At a=0 use symmetry and 1−cos t≥2t²/π² on [−π,π] to bound p_j by 2[√(3π)/(4√j)]³ via a Gaussian integral. The central factor is ≤1/√(2j+1) by induction. The dimensionless R term is thus ≤1/j² and S gets the extra divisor. T itself is unused at zero. The elementary analytic reductions and limits are outside the Lean kernel. The interval and exact algebra checks apply to these reductions.

[Data](data.log) use adjacent or wider lower and upper ticks of 10⁻⁹. Moments give S,R,I,J,Δ_b,4Δ_s,Δ₂. The last moment row W=0 denotes a=0. Response rows give S/a⁴, then doubled Cₓ,Cτ, spatial inverse G and the time-to-space ratio. Lapse rows give doubled C_N and the speed. Primitive rows give Cₓ,Cτ,C_N and inverse G. [Numerical control](verify.log) uses direct finite momenta and frequencies .02 and .01 and a different periodic quadrature. The extrapolated comparison is within 10⁻⁷. This control is a check on signs and factors, without a continuum error guarantee.

Time, pitch, state, species content, equal masses and the frame coupling are supplied. The determinant gives a response of matter to prescribed geometry. Neither durations nor distances have emerged. A fundamental metric giving identical records is allowed.
