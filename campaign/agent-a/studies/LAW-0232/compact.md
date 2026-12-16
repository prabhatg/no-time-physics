# Same uniform sphere, supported center

[Free probe calculation](free/README.md) · [Supplement](center.md) · [Equations](core.py) · [Numbers](core.log) · [Lean](Bridge.lean)

### An exact local check

Use the [same field equations](nonlinear.md). Consider smooth, static, spherically symmetric, simultaneously diagonal metrics at a regular center. Normalize the source leaf g there to Minkowski coordinates with radius z. To order z² write

    −g₀₀ = 1+A z²,    gᵢⱼ = (1+B z²)δᵢⱼ+C xᵢxⱼ
    S⁰₀ = a+u z²,     Sⁱⱼ = (b+v z²)δⁱⱼ+w xⁱxⱼ.

Here a,b>0. The conserved leaf equation gives ∇μ S^μ_ν=∂ν tr S (the upper index contracted with the derivative is μ). Spatial divergence to first order yields

    2w−4v−2u+A(b−a)=0.

For f=g S² evaluate the Ricci tensor where the first derivatives vanish. In the local rest frame of f,

    R_g=−6A+6C−12B,
    R_f=[R_g−12u/a+12(w−2v)/b]/b²,
    D_f=(3A+6u/a)/b².

Thus R_g=b²R_f−2b(a−b)D_f. [Bridge.center](Bridge.lean) proves the elimination. [Bridge.expanding](Bridge.lean) proves the same expression on a different homogeneous time-dependent branch. The unexpectedly tiny nonstatic residual in [core.log](core.log) motivated that second derivation. It does not extend the proof to a general inhomogeneous history.

### First nonlinear correction without the second-order potentials

Take radius 1, geometric compactness ε=GM_body=10⁻⁷ and constant proper density on L. At linear order ρ/M²=6ε≡T. For a supported body the central pressure follows from hydrostatic balance P₀/ρ=Φ_L(1)−Φ_L(0)+O(ε²). This adds a real trace change, separate from the link correction. The freely falling dust surrogate has no such pressure.

Use the regular interior Yukawa potential Y_z of the [free test](free/README.md), indexed here by **squared** mass z. The sweep uses t=s/r with the parent kinetic share, differing from the rounded decimal t in the optical test by less than 10⁻⁹. The transverse spatial potential for each massive component is Ψ=2Y_z/3 and Φ=2Ψ. Retain the longitudinal metric piece 2∂ᵢ∂ⱼΨ/z. Its coefficient follows from the massive time constraint 2ΔΨ + z(h₀₀+tr h)/2=8πGρ. It drops out of linear focusing but affects the link eigenvalues. The hub's coefficients for the odd and even modes sourced on L are 0,−1. Subtract the leaf coefficients ±t/(t−s), s/(t−s). Thus for the hub-minus-leaf potentials at center

    Uᵢ = −(2/3) [t/(t−s)] (±Y_s+Y_t),
    Vᵢ = −(2/3) [t/(t−s)] (±ΔY_s/s+ΔY_t/t),
    aᵢ=1+2Uᵢ,    bᵢ=1−Uᵢ+Vᵢ/3

to first order. Use ΔY_z=3ε+z Y_z. These eigenvalues verify both linear trace constraints. The hub has D_f=3ε−4ΔY_t/3 to leading order. Write δa=a−1, δb=b−1, dᵢ=−δaᵢ−3δbᵢ and Kᵢ=3δaᵢδbᵢ+3δbᵢ². The exact center relation and the volume sum now give, up to cubic error in ε at fixed radius and masses,

    R_f−Rᵢ = 2[(δaᵢ−δbᵢ)D_f−δbᵢ T],
    ΣπᵢRᵢ = T(1−3P₀/ρ)+T[(1−p)d_L−p d_R]−4ps(K_L+K_R).

The linear part of the interaction sum vanishes, which removes the need for the unknown second-order eigenvalues. This is a conditional small-field prediction for a branch analytic about the matched exterior linear solution.

At the design compactness the pressure fraction is 1.82683×10⁻⁶. The source and opposite leaf corrections to R/T are respectively −5.48995×10⁻⁶ and +1.66913×10⁻⁶. The largest first-order link deformation is 3.06×10⁻⁶. A separate local nonlinear solve fixes the lapse ratios at their first-order values, solves both spatial eigenvalues from the two leaf traces and the hub time and trace equations, and compares to the series. Fractional discrepancy is 1.34×10⁻¹¹ at this point and grows quadratically over the small-compactness scan. Halving the lapse perturbation can change the opposite sign. This changes boundary information and has no demonstrated global continuation.

### What remains of screening and detector feasibility

The calculation retains a leading nonlinear interaction in the same sphere. It does not solve the global Vainshtein problem. A small central relative deformation on one analytic branch gives no bound on gradients near the surface, another radial branch or its stability. A finite chord needs those gradients. The 0.626% aperture bias in the free model is much larger than the supported center correction. Inferring a physical nonlinear trace from that chord would be premature.

At fixed physical Newton constant and unit radius in μ units, let g=G_N μ²/(ℏ c) with μ expressed as a mass. Then R_phys=ℓ_P/√g and M_body=ε R_phys c²/G_N. Using [CODATA scales](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf), g=10⁻⁵⁰ would require radius 1.62×10⁻¹⁰ m and mass 2.18×10¹⁰ kg. At g=10⁻¹² the optical payload alone exceeds its allocation by 4.63×10²⁹. The [numerical conversion](checks.log) changes the physical source and the range of the exchanged modes. No matter model realizes the extreme density or the assumed transparency. No observation of either pole, an onset exponent or screening at laboratory G follows.
