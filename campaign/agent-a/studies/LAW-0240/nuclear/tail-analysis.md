# Why the zero-energy derivative can be misleading

[Design](tail.md) · [Interval arithmetic](pair.py) · [Calculated coefficients](pair.log)

In a reduced scattering problem, a very weak attraction at an enormous range can produce a large formal effective range while having negligible effect on binding. This is a separate control from the contact fits. **The numbers below are conditional threshold coefficients, with no claimed experimental detection.**

Use the S wave and remove the Newton 1/r term **from the Hamiltonian** before defining ordinary short-range scattering parameters. Keeping it requires Coulomb-modified asymptotics. Neglect electromagnetic forces, inelasticity and channel mixing. Assume the core out to b=3 fm has a regular effective range function K_b(k)=A₀+B₀ k²+O(k⁴), with A₀=−1/(5.42 fm) and B₀=.875 fm. These illustrative inputs are close to conventional strong-interaction parameters. Beyond b add only V=−gℏc exp(−qr)/r with g=Gm_nm_p/3, q=m/(ℏc), k in fm⁻¹. Write C=2μg/(ℏc).

## Two uniform bounds

The supremum of |V| is at most gℏc/b. For any self-adjoint core Hamiltonian the variational principle bounds the change to a pre-existing ground level by **1.30×10⁻³⁷ MeV**. An attractive perturbation cannot remove a bound ground state.

For the potential terminated at radius r, matching the radial logarithmic derivative to k cot(kr+δ) and differentiating gives the [variable phase equation](https://arxiv.org/abs/physics/0509155),

    δ′(r) = C exp(−qr) sin²(kr+δ)/(kr).

Consequently |δ(∞)−δ(b)|≤C I₀/k, with I_j=∫_b^∞exp(−qr)r^(j−1)dr. At k=.001 fm⁻¹ the largest bound over the three masses is 2.12×10⁻³⁴ radians. This bound is for that momentum. It does not control the derivative at k=0.

## The derivative

Set K=k cot δ. The same equation becomes

    K′ = −C exp(−qr) [cos(kr)+K sin(kr)/k]²/r.

With K=A+B k²+O(k⁴), the coefficient equations are

    A′ = −C exp(−qr)(1+Ar)²/r,
    B′ = −2C exp(−qr)(1+Ar)(B−r/2−Ar²/6).

This expansion uses the short-range threshold limit at fixed q>0. A direct justification for real k uses |sin(kr)/k|≤r and the bound on A below with slack for the initial condition. For k sufficiently small K stays bounded by a bootstrap on the integral equation. Differentiation in k² is dominated by exponential moments times a bounded derivative, using the integrable Lipschitz coefficient 2C exp(−qr)(1+|K|r). Gronwall gives a uniform derivative bound. No continuation out to the physical pole is presumed.

To control nonlinear feedback assume |A−A₀|≤ε=10⁻¹⁶ fm⁻¹, |B−B₀|≤D=10⁴ fm up to the running radius. Put a=|A₀|+ε. Integrating the absolute bounds gives

    |ΔA|≤C(I₀+2aI₁+a²I₂),
    |ΔB|≤2C[(D+|B₀|)(I₁+aI₂)+I₂/2+2aI₃/3+a²I₄/6].

Both right sides lie strictly inside the assumed box at all three masses, as checked by Arb. By continuity there is no first exit. For the signed estimate insert A₀,B₀ on the right of the coefficient equations and integrate to infinity. The absolute errors are bounded by

    e_A=C ε(2I₁+2aI₂),
    e_B=2C[D I₁+(aD+ε|B₀|)I₂+2ε I₃/3+2aε I₄/6].

The code uses I₀=−Ei(−qb) and the integer incomplete gamma sum for j≥1. Lean checks the integrand expansion, Arb encloses the moments and errors. The resulting changes to −1/A and 2B are

| m in meV | Δa_t in fm | Δr_t in fm | Absolute nonlinear error bound on Δr_t, fm |
|---:|---:|---:|---:|
| 6.3 | −9.2051×10⁻¹⁸ | +1229.65 | 1.41×10⁻¹² |
| 13.4 | −2.0347×10⁻¹⁸ | +60.0795 | 8.02×10⁻¹⁴ |
| 20 | −9.1338×10⁻¹⁹ | +12.1067 | 1.99×10⁻¹⁴ |

The dominant term in Δr_t is 4C A₀²/q⁴. The tiny nonzero q makes the derivative large. A naive second-order continuation to k=iκ would require κ−1/a_t−r_tκ²/2=0. All three rows give negative discriminant, checked algebraically in Lean and Z3. Yet the scalar tail is attractive. Any pre-existing bound state persists. This diagnoses an invalid extrapolation of the threshold series. Even first variation contains integrals of exp(−qr) sin²(kr)/r and their continuation encounters 2|Im k|≈q. Here q is around 10⁻¹⁰ fm⁻¹ and the physical binding momentum is about .23 fm⁻¹. Real scattering analyses and experiments require their own finite-resolution treatment of other long-range forces.

This is an application of established [variable-phase effective-range techniques](https://arxiv.org/abs/physics/0509147). No priority claim is made. A future analysis should calculate the coupled S and D amplitudes at actual measured momenta and supply a resolution model before attributing any threshold effect to new physics.
