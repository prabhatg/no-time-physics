# Independent direct shear calculation

For the single exponential profile, the two normalized tensor Hessians coincide at every momentum. They vanish at zero, become positive and change sign exactly once for positive momentum, at **q/Λ ≈ 2.6015618714**. This is a zero of the Euclidean quadratic kernel. A physical Lorentzian instability would require a continuation, a propagator and validity at this momentum. If the action is only trusted below Λ the extra zero lies outside that range.

[Design](design.md) · [Finite amplitudes](finite.py) · [Numerical results](finite.log) · [Arb](root.py) · [Root bracket](root.log) · [Lean](Shear.lean) · [Axioms](Shear.log)

## Variation before the momentum integral

Use a torsion-free, massless four-component Euclidean Dirac operator D on infinite space. The action is Tr exp(−D²/Λ²) with the flat covariant volume term removed. Use Λ=1 temporarily. Let f=cos(q x₄) and g=diag(exp(εf),exp(−εf),1,1). This has unit determinant for all amplitudes. Its derivative at zero is the plus tensor with h₁₁=−h₂₂=f. A constant 45-degree rotation realizes h₁₂=h₂₁=f. Both have hμνhμν=2f². The subtracted trace is stationary at flat space, so their quadratic variations only require these tangents. The cancellation of a constant shear uses infinite volume. On a finite torus the spectrum may depend on shape.

The spin connection contributes a term along γ₄ proportional to the logarithmic derivative of the product of spatial scale factors. Here that product equals one. In a spatial Fourier sector with p₁=a, p₂=c, let A=exp(−εf/2), B=exp(εf/2). Hermitian γ matrices give

    D  = −iγ₄∂₄ + γ₁aA + γ₂cB + γ₃p₃
    D² = −∂₄² + a²A² + c²B² + p₃² − iγ₄(γ₁aA′+γ₂cB′).

For H=D² and H₀ its free value, use the second derivative of the heat trace from two differentiated exponentials and cyclicity,

    −Tr[H″ exp(−H₀)] + ∫₀¹ Tr[H′ exp(−uH₀) H′ exp(−(1−u)H₀)]du.

Primes on H here are amplitude derivatives at zero. The normalized spin trace of H″ is (a²+c²)f². The two H′ insertions at opposite wave vectors give the spin average (c²−a²)²+q²(a²+c²)/4 per unit mean f². Completing the temporal Gaussian square leaves exp(−q²u(1−u)). With normalized Gaussian second and fourth moments 1/2 and 3/4, the bubble and contact terms combine into

    x=q²/Λ², F(x)=∫₀¹ exp[−xu(1−u)]du, R(x)=(4+x)F(x)−4.
    Action″ / (volume × mean f²) = Λ⁴ R(x)/(4π)².

The action coefficient per hμνhμν is Λ⁴ R(x)/(4(4π)²), including the Taylor factor 1/2. This agrees with [Kurkov, Lizzi and Vassilevich, equations 11–15](https://arxiv.org/pdf/1312.2235) after subtracting the −1 coefficient contributed by the volume expansion for their linear metric path. The large-x coefficient in those units changes from −3/2 to −1/2. One can see xF(x)→2 by symmetry, rescaling v=xu on the half interval and using the integrable bound exp(−v/2).

## Uniqueness and certification

R′(0)=1/3. Integrating the derivative of (u−1/2)exp[−xu(1−u)] gives 2xF′=1−(1+x/2)F. Therefore at any positive root R′=(4−x)/(2(4+x)). A first root below four would have the wrong slope. At four the cubic Taylor lower bound on F is 1−4/6+16/60−64/840>1/2. Above four every crossing is strictly downward, proving uniqueness once a negative value is found.

The [Arb calculation](root.log) uses the integrated series with coefficients (−x)ⁿ n!/(2n+1)!. Odd and even truncations bracket F for x≥0 by the signed Taylor remainder of the exponential. Degrees 69 and 70 give opposite endpoint signs for R after 52 bisections from [4,16]. The bracket is 6.7681241708048771 < x < 6.7681241708048799. Lean checks seven algebraic reductions including completion of the square, the spin and Gaussian arithmetic, the derivative integrand and the conditional crossing sign. The spectral formula, calculus and spin geometry are analytical arguments.

## Independent finite-amplitude check

The shared input was the action and shear request. The numerical calculation diagonalizes the compressed **squared** Dirac operator directly in the Fourier basis with temporal momenta r+nq and −q/2≤r≤q/2. Fourier coefficients of exp(t cos(q x₄)) are modified Bessel functions Iₙ(t). The two spin matrices −iγ₄γ₁ and −iγ₄γ₂ reduce to two copies of a Pauli pair. Spatial momenta use Gauss–Hermite nodes, with the free exponential weight divided out of the integrand. The temporal quasimomentum uses Gauss–Legendre nodes. The constant case integrates the anisotropic free trace. The initial constant rotated control incorrectly reused the sign reduction of a nonconstant wave, failing the even-amplitude check. The corrected constant test retains both momentum signs.

The coarse and fine calculations use 6 and 8 nodes per spatial direction, 12+2⌈q⌉ and 18+4⌈q⌉ temporal nodes, and harmonic bounds |n|≤⌈6/q⌉+2 and ⌈7/q⌉+3. Both signs of each amplitude enter the second difference. Successive halvings and Richardson extrapolation give maximum absolute disagreement below 5×10⁻⁸ with the analytical formula on this run. At q=π/2 the response is .362597206 for both polarizations. At q=1 dropping the spin derivative term changes +.244363835 to −.604508932. The altered operator serves as a sign control. Spectral truncation and quadrature are numerical. The Euclidean wave number, metric, phase convention and regulator are all supplied.

Run `bash replay.sh` in the parent environment. The finite-amplitude log comparison allows 5×10⁻⁷ for eigensolver and subtraction roundoff, with the original design thresholds checked inside the evaluator.
