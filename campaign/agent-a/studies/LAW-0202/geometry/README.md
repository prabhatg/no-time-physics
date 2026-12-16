# Smooth counted geometry still leaves a shape cost

**Certified under the spectral reduction.** In a graded orthogonal Delaunay–Voronoi mesh, the layer matching loses zero transmission and the homogeneous extensive vacuum passes the 1:3 test. Nevertheless the mixed lapse response divided by the shear response is in **[−.473,−.466]** in the thermodynamic, long-wave, then fine-pitch limit. A single Einstein term requires −1. All 54 finite tests fail the 1% ratio test. A remeshing that preserves volume can still change a cell's shape, which the cutoff sees.

**Alternative with a cost.** [Invariant heat counting](spectral.md) gives −1 at long wavelength and relates the entire static ratio to electric running for a balanced multiplet. With a finite vacuum integral for each species its collective current fails the positive spectral test. This alternative supplies a Euclidean metric and changes the regulator.

[Agent B review](https://github.com/prabhatg/no-time-physics/pull/439) · [DEC forecast](dec-plan.md) · [Finite graph](finite.md) · [Amplitude follow-up](small.md) · [Lean](Stress.lean) · [Z3](guard.py) · [Replay](replay.sh)

## Which mesh was tested?

Take a cubic torus of L³ labels and transverse coordinate pitch a=1/t. Layer j to j+1 has coordinate separation a rⱼ where rⱼ=exp(−3σⱼ₊½). Orthogonal boxes are Delaunay cells. Any subdivision of a box into matching corner tetrahedra has the same empty circumsphere. Its internal diagonals have zero Voronoi dual area. Vertical links have coordinate dual area a² and horizontal ones a²vⱼ, vⱼ=(rⱼ+rⱼ₋₁)/2. The assigned conformal scale at a node is bⱼ=vⱼ^(−1/3). Thus proper dual volume a³vⱼbⱼ³ is exactly a³, and count per coordinate volume is bⱼ³/a³. A constant normalization of all r to close a prescribed coordinate circumference has zero first derivative for the nonzero waves. Here the coordinate period may vary.

Use the circumcentric discrete exterior calculus rule, physical dual area divided by physical link length, with the conformal metric sampled at each link midpoint. Dividing by a gives horizontal weights bⱼ vⱼ=vⱼ^(2/3), vertical weights rⱼ^(−4/3). Shear alone uses transverse proper factors exp(±uⱼ), ungraded radial spacing and weights exp(∓2uⱼ),1. The node labels match across layers without mixing. The normalized transfer of the radial edges is the identity. The squared Frobenius loss in the [abrupt overlap test](../../LAW-0201/counted/README.md) is therefore zero. A squared jump of the scalar conductance itself is quadratic in a smooth change by differentiability.

This is a coordinate Delaunay mesh with conformally weighted dual geometry, not geodesic Voronoi cells of a curved metric. Only the radial coordinate is graded. The construction realizes the requested proper density and leaves local shape anisotropy. It does not test arbitrary isotropically adapted tetrahedra. Lapse, Hamiltonian time, radial direction, reference metric and a are supplied. Counts specify relative volume, and the radial count measures length only with a known transverse area and metric law. A matching fundamental metric remains allowed.

## Scalar determinant

Use the [previous nearest-neighbor Hamiltonian](../../LAW-0200/frame/README.md) per complex component. The spatial matrix K is mass squared plus t² times the weighted Laplacian. Unit charge may use compact parallel transport, set to identity for the metric measurement. The two neutral controls are elementary determinants at 1.50 and 1.99, with the same law as the charge at mass 1. A bound-state determinant with interactions and stress vertices would need its own check. There is no assigned gravitational stiffness. At lapse 1+εn, including the link endpoint average, the energy and its derivative are

    E = Tr √K,
    D = Tr n√K − Tr[K^(−1/2) diag((K−m²I)n)]/4.

A common homogeneous scale s multiplies the extensive count by s³ at fixed coordinate box in the thermodynamic density law. At s=1 the derivative per site vanishes by cubic symmetry. Indeed X²=m²+f₁+f₂+f₃ with fᵢ=4t²sin²(pᵢa/2), and the derivative of X² in log s is −2(f₁+f₂)+4f₃. Thus for the homogeneous term in the continuum count limit, lapse and log scale give ρ and 3ρ and one subtraction cancels both. [Lean](lean.log) checks the volume and permutation algebra. Finite integer counts cannot be differentiated continuously. Even in that density limit the second derivative per site survives. With H=f₁+f₂, f=f₃ it is the average of (2H+8f)/X−(2f−H)²/X³, strictly positive away from zero momentum. A cosmological subtraction leaves a shape potential. No selection of Λ follows.

## Direct response

Take momentum k along axis 3. Put Q=4t²sin²(ka/2), Y=X(p+k), V=2(f₂−f₁), c=cos(ka/2), R=4t²sin(p₃a/2)sin((p₃+k)a/2). The conformal perturbation is applied at link centers, so the nodal harmonic has amplitude c. Matrix elements of δK are −2Hc+4R. The derivative of the diagonal term's vector has zero total by row sums. Using the divided differences of the square root and inverse root in D gives

    B(k)=t³ ⟨(4R−2Hc)(1+Q/(4XY))/(X+Y)⟩/Q.
    A(k)=t³ ⟨V²(X−Y)²[(X+Y)²+XY]/[8X³Y³(X+Y)]⟩/Q.

A subtracts the uniform shear Hessian. The shear second vertex is local and cancels. B at zero transfer before division vanishes by the permutation identity. A spatially constant lapse and a uniform scale are included in the volume subtraction. These are static gradient diagnostics. The two inferred inverse G values are 4πA and −4πB. A translation by half a sample multiplies opposite Fourier vertices by conjugate phases, leaving each Hessian unchanged. A mismatch between the phase of the lapse and the geometry instead multiplies their mixed reading by the cosine of their relative phase.

[Finite results](dec.csv) and [soft results](softdec.csv) use lower 10⁻¹⁰ ticks for values and ratios. [Arb code](dec.py) uses periodic L=16,32,64 and one and two cycles at t=1,2,4. All ratios fail, including the neutral controls. The [actual graph check](actual.py) independently constructs all weighted radial blocks on 8³ at t=m=1 and both registrations. It expands in powers of I−K/16, which is nonnegative by the checked diagonals and has row sum 15/16. The first 700 terms of each root give the log's explicit intervals. Absolute tail per site is bounded by 5·16(15/16)^700 using unit series coefficients and the checked diagonal-vector bound. For shear amplitude h compare 4[E_wave−(E_uniform(h)+E_flat)/2]/(Qh²) per site to A. For the mixed term compare 2D/(Qh) to B with a unit cosine lapse source.

[First finite reading](actual.log) at h=1/128 passes shear but misses all mixed slopes, by up to 10.34%. Repeating at 1/1024 passes all eight comparisons. All residuals shrink by a factor within 2% of 64, consistent with quadratic finite-amplitude errors. Registration still affects the finite readings. The first series trial at 450 terms had wider intervals. The final table retains the failed amplitude.

## An obstruction even with no grain boundary

**Analytic reduction.** Take the thermodynamic integral first. Write v=t sin(p₃a)/X. Expanding the shear expression at k=0 gives A/t³=5⟨(f₂−f₁)² v²/X⁵⟩/4. Center the mixed loop on p₃±k/2. Then R=f−Q/4+O(Q²), c=1−Q/(8t²)+O(Q²) and X″=(cos(p₃a)−v²)/X. Hence

    B/t³ = ⟨(H/(4t²)−1)/(2X) + (2f−H)(2−cos(p₃a)+v²)/(8X³)⟩
          = −⟨(2f−H)v²/X³⟩/4.

Use periodic derivatives of t sin(p₁a)/X and (2f−H)t sin(p₃a)/X³, and cubic symmetry. Similarly the derivative of (f₂−f₁)² t sin(p₃a)/X⁵ converts A to a cosine moment. For independent uniform angles with cosines x,y,z the result is

    X²=m²+2t²(3−x−y−z),
    A/t⁷=⟨(x−y)² z/X⁵⟩,    −B/t⁷=⟨(x−y)² (x+y)/(2X⁵)⟩.

Both are positive by reflecting z or the pair (x,y) and pairing larger weights with positive signs. For A+B represent X⁻⁵ by the positive gamma integral. The cosines at each nonzero integration parameter become independent with density proportional to exp(βx)/√(1−x²), β>0. The expected difference is **minus the third central moment**. Its mean μ is positive. At offsets ±d around μ the right density is larger for 0<d<1−μ, then only the left density survives. Integrating the right-minus-left difference against d[d²−(1−μ)²] gives a strictly negative number. The linear term integrates to zero. This proves −1<B/A<0 throughout. Lean checks the skew polynomial and the finite paired inequality. The weighting and integration are analytic.

**Certified limit.** [Series](softdec.py) expands (1−r(x+y+z))^(−5/2), r=2t²/(m²+6t²), through n=6143. With C(s)=⟨exp(sx)⟩ the two exponential generating functions are 2(C″C−C′²)C′ and (C‴C−C″C′)C. Arb polynomials use a rescaled variable. The next Taylor term is bounded with |x−y|²≤4 and binomial coefficient ≤(n+1)(n+2)/2. A geometric ratio bounds the remaining tail. At m=1 the ratios for t=1,2,4 are about −.34064,−.40155,−.44037. All three masses fail.

For t→∞ at fixed m use r=1/3 and prefactor 6^(−5/2) for A/t² and −B/t². The apparent singularity near the origin is at most inverse radius, since (x−y)² vanishes to fourth order. For the rigorous [tail](limit.py) reflect negative cosine sums and bound both halves by twice the positive half. Outside the angular cube |pᵢa|≤π/2 the ratio is at most 2/3 on the positive half. Inside let θᵢ=pᵢa. Bound the nth power by exp(−4n|θ|²/(3π²)) and (x−y)² by (θ₁²−θ₂²)²/4. The full Gaussian integral gives

    ⟨(x−y)² |(x+y+z)/3|ⁿ⟩ ≤ 8(2/3)ⁿ + 2π^(3/2) (3π²/4)^(7/2) n^(−7/2) / [4(2π)³].

The binomial factor is at most (n+1)^(3/2) by induction, checked in [Z3](guard.py). Sum the resulting inverse-square bound by integration from 6143. [Limit log](limit.log) gives the tail and final two-sided ticks of 10⁻¹⁰. The ratio is in [−.472898,−.466713] for every fixed mass after these ordered limits. A [Bessel quadrature attempt](bessel-attempt.txt) was interrupted after slow convergence and supplies no evidence. The power series is the replayed certificate.
