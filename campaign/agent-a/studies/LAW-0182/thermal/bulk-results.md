# Bulk extension after B's review of #397

[Initial plan](bulk.md) and [extra tests](continuation.md). Run `bash thermal/replay.sh` at study root with Lean 4.19.0 on PATH. B supplied the mass choice and two gas checks. Independent code here takes the same m_f=.1 Wilson rule into a periodic bulk control. Decoupling m_sq=.10652 supplies a second parameter. It gives face Hessian K=10.861847684 and 4πK=136.494004. The photon oscillator frequencies lose the overall K on canonical normalization. The longitudinal response retains it. This section uses the Gaussian expansion at trivial background with the exact quadratic fermion determinant there. Gauge fluctuations beyond that expansion, finite-plane geometry and a measured interacting thermal ensemble are outside its scope. Keep the original [film test](README.md) and its failed prediction.

## Fixed side

At L=256 use two transverse branches with E=2 asinh(c √d/2), d=4∑ sin²(kᵢ/2). Continuous time retains the spatial stencil with E=c √d. Sum E/(exp(βE)−1) over nonzero periodic momenta and polarizations per volume. Exclude the global harmonic degree. The common unit speed follows from the axis weights in the Hessian.

|β|continuous time uβ⁴|discrete time uβ⁴|discrete excess over π²/15|
|---:|---:|---:|---:|
|12|.668976|.688341|+4.62%|
|16|.663691|.674195|+2.47%|
|24|.659166|.663723|+.87%|
|32|.655995|.658537|+.086%|
|48|.647533|.648657|−1.42%|
|64|.633645|.634276|−3.60%|
|256|.175101|.175135|−73.38%|
|512|.004275|.004276|−99.35%|

The β16 values reproduce B's targets. The approach is transient. At fixed L every retained mode eventually freezes out. For 1≪β≪L the small-k expansion E=k−a k³ gives mean a=1/40 from the spatial stencil (mean ∑nᵢ⁴=3/5 on the sphere) and an additional 1/24 from discrete time. Expanding the Bose factor and integrating by parts gives a leading correction 600 a ζ(6)/(πβ)². Omitting the zero cell contributes −2(β/L)³ relative to a smooth sum with its value filled by continuity. Remaining finite-size effects matter as L/β shrinks. The exploratory [asymptotic check](continuation.log) gives .673591 at β16, .658094 at β32 and .627730 at β64.

**Speed identifiability.** The integrated continuum amplitude is π²(c₁⁻³+c₂⁻³)/30. A pair at 1 and .9 can be matched by two equal speeds .944758577. At β16 the exact finite lattice gives .800671 versus .800546, differing by .0156%. At β512 the fractional difference reaches 10.35% as the signal collapses. A single gas amplitude permits distinct cones. This rival changes the spectrum by hand and assumes two independently variable branches. It tests what calorimetry can resolve. Polarization-resolved arrival times would discriminate. The Hessian's two photon polarizations coincide by construction. This argument does not constrain the speed of the massive charge.

## Longitudinal pole

Take infinite spatial volume before taking low momentum, at fixed antiperiodic β. The bath has zero mean charge at μ=0. Use the unprojected local static response, equivalently taking nonzero momentum towards zero before any treatment of the global charge. The conserved uniform susceptibility is χ=4β∫ f(E)(1−f(E)) d³k/(2π)³ from the free Wilson energies, f(E)=1/(1+exp(βE)). For B=1+m_f+∑(1−cos kᵢ), 4 sinh²(E/2)=((B−1)²+∑sin² kᵢ)/B.

Here is the derivation of the full spatial dependence along x. At fixed (k_y,k_z,ω) with ω an odd multiple of π/β define

    A = 4+m_f−cos k_y−cos k_z−cos ω
    r = sin² k_y + sin² k_z
    S = (sin k_y,sin k_z,sin ω)
    cosh ε = (1+A²+S²)/(2A)
    u = A−cosh ε.

The mixed Wilson propagator at nonzero integer x=j follows by taking the Fourier coefficient of the denominator 2A(cosh ε−cos k_x). Its numerator after the contour integral is u−iγ·S+sgn(j)γ_x sinh ε. Multiply by exp(−ε|j|)/(2A sinh ε). The temporal chemical potential vertex is V=γ_t cos ω−i sin ω. Differentiating log det gives contact minus connected trace. The product tr[G(j)V G(−j)V] is b exp(−2ε|j|), where

    b = 2 [r + (sin² ω − u cos ω)²] / (A sinh ε)² ≥ 0.

The contact and j=0 drop out of Π(q)−Π(0). With d=4 sin²(q/2), sum 2b∑_{j>0} exp(−2εj)(1−cos qj) to obtain

    D(d) = K d + Π(d)
    Π(d) = χ + d ⟨R/(B₀+d)⟩
    B₀ = 4 sinh² ε,   R = b coth ε.

Angle brackets average over ω and integrate both transverse momenta with normalized Brillouin measure. D is the static inverse. Gauge coupling is unit charge in the unrescaled link convention. The vacuum polarization is already included.

Continue q=iκ, p=−d=4 sinh²(κ/2). Since ε≥log(1+m_f), even the conservative bound 4 sinh²(log 1.1)>.036 puts χ/K below the pair threshold in every test. The equation χ=Kp+⟨Rp/(B₀−p)⟩ then has exactly one root in (0,χ/K). The right side rises strictly from zero through χ. For complex d off the real axis the imaginary part of D divided by Im d equals K+⟨RB₀/|B₀+d|²⟩>0. There is no closer complex zero. The residue in d is 1/[K+⟨RB₀/(B₀−p)²⟩]. This is a spatial screening pole. A real-time longitudinal excitation requires separate frequency information.

|β|κ|length 1/κ|residue in d|shift versus χ only|κ/(2π/256)|
|---:|---:|---:|---:|---:|---:|
|12|.0143131|69.87|.091822|−.132%|.583|
|16|.00967920|103.31|.091791|−.149%|.394|
|24|.00526090|190.08|.091752|−.171%|.214|
|32|.00312726|319.77|.091730|−.182%|.127|
|48|.00122331|817.45|.091714|−.191%|.0498|
|64|.000509094|1964.27|.091710|−.193%|.0207|

The first nonzero momentum of the L256 gas exceeds every pole scale. Grounded narrow films have an even larger geometric gap. No direct resolution of this length on those runs is claimed. [Bulk scores](bulk.log) compare Gauss orders 32 and 56, agreeing within the frozen relative 1e−4. Direct 4×4 Wilson inversions including the temporal contact term reproduce Π at q=0,π to 1e−7 for β12. [Additional checks](continuation.log) at q=π/2 and iκ combine ±k_x. The complex pole residual is below 1e−6 of χ. With continuous ω at zero temperature the coefficient ⟨R/B₀⟩=.0422909034. This gives **4π(K+⟨R/B₀⟩)=137.025447**, about .01055 below the quoted target at the supplied rounded mass. It is a vacuum Hessian estimate.

## Formal scope and unresolved test

[Thermal.lean](Thermal.lean) adds Thermal.below_local_pole and Thermal.rising_term on integer data after clearing denominators. [bulkguards.py](bulkguards.py) has six unsatisfiable counterexample searches and two feasible checks. For the pole example take x=1,b=2,c=2,r=k=1. For the mixture take inverse cubes 1,1000/729 and their mean. These checks address sign, ordering, Dirac trace algebra and amplitude degeneracy. The Fourier derivation, real continuum integration, nonlinear phase and measured speed remain outside these proofs.

Temporal period, Euclidean transfer and spatial mode grid are prescribed separately. Neither duration nor length emergence is established. The sharp next test is to compare the static decay and low real momenta across widths and volumes much larger than 1/κ using the fluctuating compact measure and dynamical determinant. Distinct temperature dependence from the predicted carrier polarization would challenge this reduction even if equal-axis photon energies survived.
