# Does the lattice gravity action have the required gauge identity?

**Yes for two explicit free extensions.** These are [new tests for #405](lattice.md) on a Euclidean grid without seams. The underlying charged theory does not supply a gravitational action. Use periodic dimensions, a real symmetric metric field h, a positive normalization B, and the quadratic form B/8 times

$$
F(h,q)=q^2[\mathrm{tr}(h^2)-(\mathrm{tr}\, h)^2]-2|hq|^2+2\,\mathrm{tr}(h)\,q^T h q.
$$

Use Hermitian polarization for complex Fourier modes. Set the lattice spacing to one. The shift of h is i(q ξᵀ+ξ qᵀ). For each commuting Fourier derivative q, the matrix
$$
K(h)=q^2(h-I\,\mathrm{tr}(h))-(hq)q^T-q(hq)^T+qq^T\mathrm{tr}(h)+I(q^Thq)
$$
satisfies K(h)q=0 and annihilates every shift. [Exact polynomial checks](lattice.py) expand both. This is the single direction among the nine signed-permutation two-derivative forms in [LAW-0184](../../LAW-0184/geometry/README.md). The other eight independent deformations violate the Ward constraint, so they have zero coefficients in this action. No gravitational kinetic coefficients have been extracted from the matter simulation.

* **Centered.** Place all components on sites and use qᵢ=sin pᵢ. This has a zero whenever each pᵢ is zero or π, giving fifteen extra zeros on an even torus.
* **Staggered.** Place ξᵢ at offsets eᵢ/2 and hᵢⱼ at offsets (eᵢ+eⱼ)/2 modulo integer shifts. In particular the diagonal is on sites. Take nearest differences across the target midpoint in direction i. Their Fourier symbol in the physical location convention is qᵢ=2 sin(pᵢ/2). The gauge increment ∂ᵢξⱼ lies at hᵢⱼ. The divergence Σᵢ ∂ᵢ hᵢⱼ aligns with ∂ⱼ trace h, so all terms are local. Each signed permutation acts also on these locations. Component phases respect reciprocal-lattice relabeling. Only zero momentum makes all derivatives vanish.

[Tests on 6⁴](lattice.log) give ranks zero and six with multiplicities 16 and 1280 or 1 and 1295, respectively. Using p instead of the lattice derivative in the shift fails at mixed momentum. For a transverse traceless mode the leading speed is 1 for either construction. The staggered nearest-neighbor version also has the same free finite-momentum dispersion as the ordinary nearest-plaquette photon. Neither dispersion by itself proves a positive quantum transfer for a metric. The Euclidean trace direction has a conformal sign problem. Nonlinear covariance, backreaction and consistency with matter currents remain open.

**Breaking control.** Add the allowed cubic deformation 2η Σᵢ<ⱼ(qᵢ²+qⱼ²)|hᵢⱼ|² to F. For q along a single axis and ξ along another the original action vanishes on the gauge shift and the deformation does not. An axial transverse shear still has unit limiting speed. For spatial momentum along (1,1,0) take h₁₃=−h₂₃ with all other entries zero. This shear decouples exactly because it is transverse traceless and the two deformation coefficients coincide. Its speed squared becomes 1+η/2. The two controls η=−.2 and .2 give .948683 and 1.048809. The table includes E/|p| at |p|=π/8 to separate cutoff effects. This deformation illustrates the cost of losing gauge protection in one mode. It is not a consistent interacting spin-two model.
