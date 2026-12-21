# Independent scalar audit · Which coefficient is observable?

Use d spatial dimensions, massless scalar normalization H = ∫(π²+|∇φ|²)/2, unit ℏ and light speed. Distinguish the coefficient ξ_m in a chosen flat modular expansion from ξ_g in the physical action −ξ_g ℛφ²/2. The symbol R below denotes ball radius.

## Two independent tests of the bulk coefficient

[Casini, Huerta and Myers, Eq. 2.20](https://arxiv.org/abs/1102.0440) use the **conformal** stress tensor for the ball with f=(R²−r²)/(2R). For T₀₀(ξ)=T₀₀(0)−ξ∇²φ², integration by parts gives

    ∫_B f T₀₀(ξ) = ∫_B f T₀₀(0) + (dξ/R) ∫_B φ² − ξ ∮ φ².

Here f vanishes at the boundary and its outward normal derivative is −1. The positive surface term in the scalar modular convention cancels the last term, as in [Herzog and Nishioka, Eq. 1.5 and §2](https://arxiv.org/abs/1610.02261). Composite-field statements can be read as vacuum-subtracted differences on smooth coherent displacements. [Longo and Morsella, Corollaries 5.5–5.6](https://arxiv.org/abs/2012.00565) obtain the corresponding coherent-state relative entropy exactly. Its extra term is π(d−1)/(2R) times the integral of the squared classical field. Matching to 2πdξ_m/R gives ξ_m=(d−1)/(4d), or 1/6 in 3+1 dimensions. Numerical reconstruction on spherical scalar lattices has [precedent](https://arxiv.org/abs/2111.05154). This value is not a new constant.

There is also an interior test independent of absolute normalization or surface counterterms. For zero symmetrized mixed covariance and quadratic K proportional to (pᵀFp+qᵀVq)/2, stationarity of that covariance implies FP=XV, where X and P are field and momentum covariance. Put F=f and V=−∇·f∇+2dξ_m/R. For separated interior x,y, r=y−x, use X=A|r|^(1−d), P=−∇²X=−(d−1)X/|r|². Then

    (f(x)−f(y))P = y·∇_y X/R + 2dξ_m X/R.

As ∇_y X=rP this forces the same ξ_m. Stationarity alone does not set the overall 2π and is weaker than equality of K. Close to a lattice cutoff different spatial separations need not give a common ξ_m.

On a unit nearest-neighbor lattice with bond-midpoint weights, V_grad X at y is f(y)P + y·∇_central X/R − P/(8R) in the massless case. At y=0 the implied coefficient is −(|r|²−1/4)P/(4dX), compared with −|r|²P/(4dX) for site-average weights. For a small regulator mass m included also as f m² in V, replace P by P−m²X only in the last lattice correction. In the infinite massless lattice the identity ∇_central X=rP follows by integration by parts in momentum using dispersion ω²=2Σ(1−cos k_i). On a finite torus that integration is unavailable, but the centered test still works. The continuum coefficient requires scale separation between spacing, displacement, ball radius, infrared box and regulator wavelength. A global relative-entropy projection may emphasize short-distance errors near the cut.

## Why ξ_g remains unidentifiable

Take two actions with arbitrary ξ_g and the same canonical theory at ℛ=0. Their flat vacuum and every flat density matrix coincide, as do all their ordinary reduced relative entropies. Both express the same modular operator by

    K/(2π) = ∫_B f T₀₀(ξ_g) + ξ_g ∮ φ² + (ξ_m−ξ_g)d/R ∫_B φ² + constant.

This is an equality of representations after the boundary cancellation. Setting the last bulk correction to zero identifies ξ_g with ξ_m **by an extra physical premise** about the metric source. Flat likelihood ratios between the two actions equal one if state preparation and readout do not couple to the changed source. A genuinely independent test varies the physical metric. For a static lapse N(x) in a flat spatial slice, ds²=−N²dt²+dx² and ℛ=−2∇²N/N. On a periodic sample the linear improvement is −ξ_g ∫(∇²δN)φ². A cos(q·x) modulation therefore probes +ξ_g |q|² times a φ² Fourier component. Arbitrarily programming a laboratory weighting selects a coupling by design.

For the auxiliary half-space displacement in [LAW-0173](../LAW-0173/replica/wave-design.md), Φ=A exp(−x²/(2L²)), zero initial momentum, the massless relative entropy per unit transverse area is 2π∫₀^∞ x(Φ′)²/2 dx = πA²/2. Work with a broad transverse regulator before taking the area density. The uncancelled improved tensor would shift this by −2πξ_g A² and even give a negative answer for ξ_g>1/4. The surface term cancels this dependence. See [Casini, Grillo and Pontello](https://arxiv.org/abs/1903.00109) on canonical wedge relative entropy.

## Newton and gauge accounting

[Larsen and Wilczek, Eq. 3.10](https://arxiv.org/abs/hep-th/9506066) find that geometric entropy and the induced inverse gravitational coupling share the scalar coefficient 1/6−ξ_g. The conical curvature probes extra data. It is distinct from the ordinary flat reduced-state entropy.

* In the massless proper-time branch of [LAW-0173](../LAW-0173/README.md), four equally coupled real Higgs components, 45 Weyl fields and 12 gauge fields give W=4(1−6ξ_g)+45−48=1−24ξ_g. The fractional inverse Newton coefficient is W/(24π). Imposing ξ_g=1/6 would change +1.32629% to −3.97887%, a drop of 5.30516 percentage points. This negative sign is conditional. The flat modular test does not change the minimal reference.
* The [truncated contact model](../LAW-0173/contact.md) uses its own h=1/(2π√6) and K=3. At the same assumed ξ_g, the contact shifts per scalar are −1/(4π√6) in M²ℓ² and −1/(2√6) in Sℓ²/A. Adding those shifts to the proper-time result would mix two different microscopic regularizations.
* [Kabat](https://arxiv.org/abs/hep-th/9503016) identified a vector contact contribution in conical geometry. [Donnelly and Wall](https://arxiv.org/abs/1412.1895) explain its edge-flux interpretation and regulator sensitivity. A scalar bulk fit cannot select a gauge boundary algebra. A gauge calculation must specify whether normal electric flux across the cut is fixed or summed. A direct discriminator is the flux variance, zero in a fixed sector and nonzero in a nondegenerate ensemble of flux sectors.

No synthetic or empirical scores enter this independent analytical audit.
