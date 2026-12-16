# Pair reduction, spin and the boost test

[Code](model.py) · [Scoring](scores.py) · [Boost](boost.py) · [Checks](guards.log)

## One-body basis and gauge convention

Use a measured pole of mass one with energy ω(p) given by the [overlap physical branch](threshold.md). No fitted moving energy subtraction is performed. Treat the already-matched band as the one-body input at nonzero charge. Use the continuum Dirac spin projectors with ε(p)=√(1+|p|²) and R(p)=ω(p)/ε(p). The effective first-order Hamiltonian on this band is R(p)(α·p+β). This has the desired poles and includes both signs. It replaces the exact momentum-dependent lattice spin frame and removes the off-shell overlap propagator. The gauge vertex of this reduction is independently specified.

All external charges have magnitude one. For transfer p−p′ define Kⱼ=2sin[a(p−p′)ⱼ/2]/a, d=|K|² and transverse projector T. The one-photon density is the identity. The transverse spatial vertex is Tα times [R(p)+R(p′)]/2. The longitudinal completion is K[H(p)−H(p′)]/d. Its contraction with K equals the full Hamiltonian difference, giving the continuity relation between eigenvectors. In the continuum this is the ordinary spatial Dirac current. At finite pitch it need not be the unique derivative of a local action. The equal-zero-momentum diagonal current may be set to ∂H/∂p. Constant modes are removed from the exchange.

An explicit nonlocal gauge completion first projects each spatial link potential to its transverse part, writing A=A_T+∇χ on nonzero modes. Define H(A)=exp(iχ)[H(0)−J_T A_T]exp(−iχ), with χ a site multiplication operator, and use a covariant time derivative. This transforms by conjugation exactly under equal-time gauge changes. Its coefficient at quadratic order is

    −[χ,[χ,H(0)]]/2 − i[χ,J_T A_T].

These contacts are required by the chosen completion. Both vanish on the Coulomb slice. A scalar potential couples to charge, and integrating the constraint yields the instantaneous Gauss term. Relative-position nonlocal sources use dressed fields exp(−iχ)ψ before projection. The remaining global phase cancels. The photon strength q=e²=1/8 comes from the same Gaussian D=q/X. The long-range static magnitude approaches q/(4πr) in ordinary spatial units. The projection uses no sea polarization or dynamical renormalization of this value. The Ward construction does not derive the transverse vertex from the microscopic overlap links, and the pole projection does not prove the full interacting Ward identities.

## Pseudoscalar source

Choose relative momentum k in the pair rest frame, e=√(1+k²), and total momentum P in the third direction. Define γ=√(1+P²/(4e²)). The two lab momenta p,l have opposite transverse components and third components P/2±γ k₃. Their integration Jacobian is J=ε(p)ε(l)/(γ e²) by differentiating γ k₃. This changes variables using an externally prescribed boost, with the lattice energy computed only afterwards. Denote a quadrature weight by w. Use unit-norm spinors U(p), V(l) spanning the positive eigenvectors at p and negative eigenvectors at −l. Project onto the pseudoscalar amplitude U† βγ₅ V, normalized by its Frobenius norm. With the four Euclidean Clifford generators (α₁,α₂,α₃,β), define the four-vectors

    A=(−l,1)/ε(l),    B=(p,1)/ε(p),    h=1+A·B,
    u=A+B,    C=A Bᵀ−B Aᵀ.

Conjugation by βγ₅ flips all four generators. The spin norm squared h is Tr[(1+A·Γ)(1+B·Γ)]/4=2e²/[ε(p)ε(l)]. Thus the source f=√(wJh). At a=0, D=ε(p)+ε(l)=2eγ. The identity D f²=4we holds at every mode. Consequently the free susceptibility with both signs is Σ 8we/(4e²+P²−E²). There is no such cancellation with only the forward pair. The lab interaction acts on this projected spin state and excludes other spin channels.

## Two vertices and the exchange sign

Let variables with subscripts i,j label the initial and final basis states. Define ⟨Cᵢ,Cⱼ⟩=Tr(Cᵢᵀ Cⱼ)/2. Set T to zero on the fourth component. The products of density vertices and transverse currents, before the R factors and the spin normalizations, are

    ρ = [hᵢ hⱼ + uᵢ·uⱼ + ⟨Cᵢ,Cⱼ⟩]/4,
    L = −[hᵢ hⱼ − uᵢ·uⱼ + uᵢ T uⱼ + ⟨Cᵢ,Cⱼ⟩ − Tr(Cᵢᵀ Cⱼ T)]/2.

Indeed write W=(1+A·Γ)(1+B·Γ)/4. Then ρ=Tr Wᵢ Wⱼ† and L=−Σ_t Tr Wᵢ (t·Γ) Wⱼ† (t·Γ), for the two transverse unit vectors t. The minus comes from conjugating the antifermion vertex by βγ₅. Conjugation by t·Γ acts on ordinary vectors by 2ttᵀ−I and on the bivector by applying this map to both legs. Summing gives the displayed expression. The [independent Clifford test](spin.py) checks both contractions by exact matrix multiplication for every pair of the eleven scalar, vector and bivector basis elements, including polarization in all direction pairs. Near a common velocity the normalized transverse contraction tends to the transverse velocity squared, as required for the reduction of attraction between moving opposite charges.

Write Ω=2 asinh(a√d/2)/a and Z=aΩ/sinh(aΩ) for the positive temporal pole of the same Gaussian photon. Eliminating a one-photon intermediate state at second order gives a Hermitian prescription using the mean of the incoming and outgoing free energies as **two separate denominator evaluations**. The two line energy differences are Δ₁=ω(pᵢ)−ω(pⱼ), Δ₂=ω(lᵢ)−ω(lⱼ). The four denominators Ω±Δ₁, Ω±Δ₂ arise from emission on either leg and the two energy evaluations. Combining each sign pair with Z/(2Ω) gives

    F = Z [1/(Ω²−Δ₁²) + 1/(Ω²−Δ₂²)]/2.
    Vᵢⱼ = q √(wᵢwⱼJᵢJⱼ/(hᵢhⱼ)) [−ρ/d + L F R̄₁ R̄₂].

The Gauss sign is attractive. The sign of the transverse product includes the additional minus of the eliminated photon sector. R̄ is the arithmetic vertex average on the indicated leg. The program checks Ω>|Δ| on all included transfers. The lattice continuation control replaces Z/(Ω²−Δ²) by 1/[d−4sinh²(aΔ/2)/a²]. This test keeps only one exchanged photon at kernel level and iterates the resulting static Hermitian matrix. There is no claim of a fully retarded interacting field theory.

## Neutral oscillator and rival boost

Put Dᵢ=ω(pᵢ)+ω(lᵢ) and H=D+V. The lab susceptibility is

    B(P,E) = fᵀ[(H−E)⁻¹+(H+E)⁻¹]f = 2uᵀ(X−E²)⁻¹u,
    X=H²,     u=√H f.

Here u denotes the entire squared-frequency source, distinct from the earlier spin vector. Choose c=B(0,m) and solve B(P,E)=c. Equivalently the interacting quadratic oscillator has potential matrix X−2uuᵀ/c and unit kinetic matrix. Positive lowest squared frequency gives a stable finite oscillator, with ordinary unitary evolution. This keeps both signs of propagation of the composite, without deriving crossed two-pair kernels. The free control retains the neutral fit at q=0. The forward-only control drops (H+E)⁻¹ and fits the resulting response.

For the follow-up test decompose X=D²+U, u=√D f+v. In the off-shell alternative replace Uᵢⱼ(P) by Uᵢⱼ(0) for distinct radii. The source alternative sets v(P)=v(0). These changes are independent. The code verifies strict separation of the free energy ranges of different radii for all these settings. Therefore the off-shell change leaves every freely degenerate matrix element of the exchange untouched, including its first-order Born term. This statement concerns pure exchange before neutral resummation. The dressed contact amplitude is allowed to change.

At a=0 there is also a direct consistency test. On a common radius the boost is shared by both incoming and outgoing states. Current conservation reduces the Gauss plus transverse exchange to the invariant current contraction divided by spacelike transfer squared. Spinor normalization and the two Jacobians leave a factor 1/γ. Therefore (Dᵢ+Dⱼ)Vᵢⱼ is boost independent on this shell. The [interval control](born.log) checks compatibility with zero at absolute precision 10⁻³⁰ and finds nonzero differences away from the shell. Columns are n, directions, P, checked orbit pairs and largest off-shell difference in lower 10⁻⁹ ticks. The within-radius V² term remains free to differ. In the full replacement control U(P)=U(0), v(P)=v(0), the continuum identity X(P)=X(0)+P² and u(P)=u(0) is imposed, so S=1 follows exactly. This control illustrates how prescribing a boost can remove a discrepancy by construction.

A difference between off-shell interactions at first order can arise from a basis rotation with generator entries δUᵢⱼ/(Dᵢ²−Dⱼ²) for distinct energies, up to orientation. A true simultaneous orthogonal rotation of X and u preserves B by conjugating the resolvent. The different observed poles imply these completions also change the physical relation to the composite source.
