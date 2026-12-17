# A moving free boundary with a propagating scalar

[Protocol](repair-plan.md) · [Checks](repair.py) · [Output](repair.log)

For the metric R+R²/(6m²) proposal with m=20 meV the previous fast surface instability has **no counterpart in the following weak star model**. This result covers a cold compressible fluid and a scalar field extending to infinity. It includes all angular harmonics. The density, equation of state, vanishing cosmological term and exterior vacuum are assumptions. It is a Sun-sized test body, with no claim to solar composition or data.

Use Jordan lengths and time, c=1. The weak trace equation is
(∂ₜ²−Δ+m²)Rγ=8πGm²ρ at leading dust source order. Matter accelerates under Φ_N+Φ_Y, with ΔΦ_N=4πGρ and
(∂ₜ²−Δ+m²)Φ_Y=−4πGρ/3. Use an instantaneous Newton potential, keeping the scalar kinetic term. Define positive spatial operators N=4πG(−Δ)⁻¹ and Y=(4πG/3)(m²−Δ)⁻¹. At equilibrium Φ=−(N+Y)ρ. The kernel S=m²(m²−Δ)⁻¹ averages with density m²exp(−mr)/(4πr), of total weight one and mean radius 2/m. For any decreasing spherical source, Sρ decreases too, by integrating overlaps of balls. Its enclosed mass never exceeds that of ρ since centering maximizes the mass in a ball. Therefore g=Φ′ obeys g_N≤g≤4g_N/3 by Gauss' law applied to ΔΦ_Y=4πG(ρ−Sρ)/3.

## Existence without surface confinement

Take P=κρ^(5/3), h=∫dP/ρ=(5/2)κρ^(2/3), h_c=4πGρ_c a², r=ax and u=h/h_c. Choose a=6.957×10⁸ m / 3.65375 approximately, with ma≥1.9×10¹³. For example h_c≈2.86×10⁻⁶ gives weak compactness ≈2.12×10⁻⁶. Solve on 0≤x≤L=7.3, extending f=[u]₊^(3/2) by zero beyond L. The Bernoulli equation h+Φ=constant defines the map

    Tu(x)=1−∫₀ˣ (z−z²/x)f(z) dz + b[Sf(x)−Sf(0)],   b=1/(3(ma)²).

S uses range 1/(ma) in these units. The closed space of continuous nonincreasing functions starting at one maps into itself. With norm sup exp(−2x)|u| the Lipschitz constant is ≤1.5/4+3b exp(2L)<.376, using z−z²/x≤x−z and the 1.5 Lipschitz constant of f. Hence there is a unique fixed point in this space.

It crosses zero strictly inside the box. Since u≥A−x²/6, A=1−10⁻⁸<1−b, integrate the lower profile [A−x²/6]₊^(3/2) with weights z and z² to obtain I=6A^(5/2)/5 and J=6^(3/2)πA³/32. Then u(L)≤1−I+J/L<0. Continuing the vacuum fields outside gives no additional matter. The free root X has X≥√(6A) and concentration C=ρ_c/ρ_mean≤X³/(3J)<90. The zero-Yukawa Newton solution differs in sup norm by ≤b exp(2L)/(1−.376), and each root has the other within this bound times L²/J by the enclosed mass slope. This bounds the shift by 1.2×10⁻¹⁹ in x for the stated scale. The Newtonian numerical reference X≈3.653753736 has C≈5.99070. The shift bound follows analytically and lies far below numerical resolution.

## Quadratic energy on all space

Let ξ be the displacement and w=−div(ρξ) the Eulerian mass perturbation. Set c_s²=dP/dρ and use twice the quadratic energy. The fluid kinetic term is ∫ρ|ξ̇|², and the pressure term is Wp=∫(c_s²/ρ)w² from the second density derivative of the internal energy. Equilibrium makes the first derivative plus Φ constant, so the higher variations of total mass drop out. Newtonian self-attraction contributes −⟨w,Nw⟩. For scalar perturbation φ the field terms are

    [3/(4πG)] ∫[φ̇²+|∇φ|²+m²φ²]+2∫φw.

Completing the spatial square in φ+Yw leaves a lower bound

    W = Wp−⟨w,(N+Y)w⟩.

The dynamical scalar includes the vacuum exterior and has positive kinetic energy. For regular finite-energy motions take no incident radiation, field decay at infinity and a material free boundary (vanishing Lagrangian pressure there). There is no fixed displacement constraint at the surface. The estimates extend from smooth displacements by energy closure.

**Radial modes.** Write ξ_r=rη, U=4πG∫ρ²ξ_r²=⟨w,Nw⟩ from the radial mass flux, and D=∫ρ(g/r)ξ_r². Integrals include the volume measure. Expanding w, using P′=−ρg and integrating by parts gives

    Wp = ∫ ΓP(div ξ)² + ∫ρ(g′−2g/r)ξ_r²
       = ∫ ΓP r²η′² + (3Γ−4)D + U + ∫ρ ξ_r² ΔΦ_Y.

The surface terms vanish for the stated taper. Here Γ=5/3, U≤3D by monotonicity and g≥g_N. For a sphere of radius R=aX, c_s,c²=(2/3)h_c≥G M_star/(3R) by integrating g_N≥G M_star r/R³. Thus max ρ/c_s²=ρ_c/c_s,c², and |ρ′|=ρ g/c_s²≤4Cρ_c/R, including the continuous extension by zero. The averaging kernel gives

    |ΔΦ_Y|/(g/r) ≤ δ=8C²/(mR),
    ⟨w,Yw⟩/Wp ≤ ε=3C/(mR)²

using its mean radius for the first inequality and its operator norm for the second. At mR≈7.05124×10¹³ even C=100 gives δ<1.2×10⁻⁹, ε<10⁻²⁴. Independently the existence bounds C≤X³/(3J), X≤L give the same inequalities without the numerical radius. Hence Wp≥(1−δ)D+U and

    W/Wp ≥ 1−3/(4−δ)−ε ≥ .2499999997.

**Angular modes.** Use the same radial measure r²dr for each harmonic. Both N_l and Y_l have positive radial Green kernels, decreasing pointwise with l. Indeed the inverse radial operator has positive Green function by the maximum principle, and increasing l adds a positive centrifugal potential. Subtract the two Green equations or apply the resolvent identity. Translating the equilibrium gives u₁=−ρ′>0 inside and (N₁+Y₁)u₁=g=(c_s²/ρ)u₁. Write B=N₁+Y₁. For l=1, W is exactly the integral over two radii of

    B(r,s)u₁(r)u₁(s)[w(r)/u₁(r)−w(s)/u₁(s)]²/2.

The translation costs zero. For l≥2 the explicit Newton kernel proportional to r_<^l /[(2l+1)r_>^(l+1)] is at most 3/5 of N₁. Apply the dipole bound to |w| and the previous ε estimate to Y_l. This gives W/Wp≥.4−ε. Density-preserving displacements can be neutral. Positive kinetic energy and nonnegative potential exclude exponential finite-energy growth in this conservative linear model, including modes localized in the taper.

## Where the continuum stops

Static Rγ=8πG Sρ is bounded, even for a bounded step. For depth d≪R the cold reference gives ρ/ρ_c≈(B d/R)^(3/2), B≈.742813 from the Newton slope (Yukawa changes the slope by at most δ relative to the Newton force for the same density, by integrating ΔΦ_Y with the gradient bound). The local planar kernel along the normal is m exp(−m|d|)/2. At the edge the leading smoothed density is Γ(5/2)(B/(mR))^(3/2)/2≈7.19×10⁻²² times ρ_c. Deleting the final thickness t removes the regularized lower incomplete gamma fraction P(5/2,mt), from 2.99×10⁻⁶ at .01 range to .15085 at one range and .99875 at ten. This is a sensitivity test at fixed source. A real atmosphere, particle spacing or mean free path comparable to the 9.87 μm range can invalidate this edge prediction. For a general unresolved density change the absolute curvature error is bounded by 8πG S|Δρ| in this linear static theory.

At fixed equilibrium the part of the attractive scalar energy from transfers above Q is bounded by ε m²/(Q²+m²) times Wp using the Fourier multiplier. This controls truncating the assumed propagator. Unknown material stresses, contact terms, modified equilibrium and new poles require independent bounds. For example a total adverse correction below .24 Wp preserves the radial estimate if the kinetic form stays positive. The neutral directions require separate symmetry or stability arguments. No full relativistic stability theorem, non-vacuum exterior, composition gradients, magnetic stress or nonlinear evolution has been assumed solved.

For a comparison with nuclear matter, the uniform slow dust scalar energy and pressure corrections are both −ρ²/(12 M²m²) for reduced Planck mass M. At n₀=.16 fm⁻³ and ρ=m_n n₀ this gives −6.10×10⁻¹⁸ MeV/fm³. It omits stress corrections, exchange and all short-distance matching. High nuclear momentum and low momentum transfer are distinct assumptions. All dimensionful rulers and clocks here use the Jordan metric and supplied parameters. A fundamental metric with these same records remains allowed.
