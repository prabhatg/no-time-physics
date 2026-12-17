# Can a common action remove the walls and fix a mass?

[Plan](plan.md) · [Theory card](card.md) · [Lean](Anomaly.lean) · [Checks](check.log) · [Combined calculation](hybrid.log)

## 1. B's proposal requires radial relaxation

In 3+1 dimensions use signature −+++, canonical real X,Y and Φ=X+iY=r exp(iϕ). Take the [previous high-branch fit](../LAW-0257/card.md), M=2.435×10¹⁸ GeV, G=1500 GeV and

    V=G⁴ F²,   F=1−L X−Q r²−B₄ r⁴,
    L=a/(2M²), Q=b/(4M²), B₄=C/(8a²M²),
    a=1.88772118613 eV, b=.0174897780892, C=.0000870407796426.

For each ϕ, F is strictly concave along the ray, starts positive and becomes negative, so exactly one simple positive root r₀ exists. The implicit function theorem gives a smooth closed valley. The Hessian there is 2G⁴∇F∇Fᵀ, with zero tangent curvature. With v=r₀(0)≈1180484.29 GeV, holding r=v gives B's G⁴(Lv)²(1−cos ϕ)² with prefactor 1.79×10⁻⁶⁷ GeV⁴. Minimizing over r gives **zero for every angle**. Lean proves radial uniqueness and the angular single-minimum statement separately. The latter applies to the frozen slice or a positive first harmonic, not the relaxed tree action.

The vacuum curve admits winding, so a configuration can contain strings. There is no disconnected pair of vacua or wall forced to terminate on each string. [Plane runs](complex/README.md) show local winding with zero net winding. They cannot establish a scaling network. The [Cartesian pivot](pivot/README.md) is regular through the origin on the aligned trajectory.

The valley is accidental. Write ℓ=Lv≈1.88×10⁻⁴⁰. At first order neglecting Qv² relative to one, r₀/v=1+ℓ(1−cos ϕ)/4. Relative to the even reference the radial mass squared changes by −mI²ℓ cos ϕ. Thus a single real scalar determinant m_r⁴[ln(m_r²/μ²)−3/2]/(64π²) contributes −κ cos ϕ with

    κ ≃ mI⁴ ℓ [ln(mI²/μ²)−1]/(32π²).

At μ=mI, κ≈−8.04×10⁻³⁹ GeV⁴. It changes sign between 1 GeV and mI. Finite counterterms and other fields are undetermined. A specified nonzero κ alone leaves one angular minimum. The sine-Gordon tension would be 8v²m_ang with m_ang=√|κ|/v. Balancing against a global string with μ_string≈πv² ln(mI/H) gives H≈8m_ang/[π ln(mI/H)], about 3.2×10⁻²⁷ GeV at μ=mI using m_ang in the logarithm. This is a force comparison, not a decay time. At 1 MeV G_N μ_string≈1.72×10⁻²⁴. No credible pulsar timing prediction follows from counting plaquettes.

## 2. A different repair from two topological angles

Replace the massive scalaron sector by a canonical periodic field fθ with Einstein-frame matter coupling ln A=ε sin θ, ε=β f/M, β=1/√6. Keep Einstein gravity M²R/2 and use the metric A²g for matter. Take the *hypothesis* f²=M m_p, m_p=.938272 GeV and f=1.512×10⁹ GeV. A fixed β is inherited by choice. Assume equal aligned QCD susceptibilities χ in the cold vacuum, no independent bare curvature and a subtracted common vacuum term. Use the [QCD scale benchmark](https://arxiv.org/pdf/1511.02867) χ^(1/4)=75.5±.5 MeV. A duplicate confining sector is extra matter, with no specified radiation population. [Mirror axion models](https://arxiv.org/abs/2302.04274) provide precedent for a shared angle. The scale relation, coupling, alignment and inflaton phase used here are additional assumptions.

For the real inflaton y=X/v, add the Jordan effective potential

    W = a₁[1−cos(θ+D)] + a₂[1−cos θ],     D=d(1−y⁷),   d=.005.

Use QCD free energies once. The vacuum monopole calculation assumes exact alignment at y=1. Neglect A⁴ corrections of order ε to the small bias and the induced shift of the negative tree root, whose relative force scale is ≪10⁻²⁰. The earlier tiny root asymmetry is negligible at printed accuracy. For one sector minimization over θ erases the gap. For two, a unit-circle projection gives

    W_min = a₁+a₂−√[(a₁+a₂)²−2a₁a₂(1−cos D)].
    m² f² = a₁+a₂,    ΔV = m² f²(1−cos d) for a₁=a₂=χ.

Here m is the small-angle mass at fixed inflaton. The real two-field Hessian has an off-diagonal χD_X/f and a heavy diagonal mI²+χD_X². The Schur relative correction is below 2×10⁻²². Changing a₂/a₁ by a factor two at fixed sum leaves the pole unchanged but reduces the gap by about 11%. The leading two-flavor chiral potential 4χ[1−√(1−u sin²(θ/2))]/u with u=4z/(1+z)² and z=.48 changes the small symmetric gap by 1.37 ppm at fixed χ. This is a shape control.

For equal sectors m=5.33329 meV, m/m_p=5.684×10⁻¹², ΔV=8.1232×10⁻¹⁰ GeV⁴. Use [B's corrected convention](../LAW-0257/bias/README.md), ΔV=2 A_wall C_ann σ H, σ=6.01004×10¹² GeV³ and H=√(π²g/90)T²/M. At g=10.75, central (.8,1) gives 13.76 MeV. At (1,5) it gives 5.51 MeV. The 10 MeV robustness gate fails. Applying the previous legacy spectrum only to that central real-wall example gives f_peak≈1.53 nHz and Ω_peak h²≈2.95×10⁻¹¹, or about 1.51×10⁻¹¹ at 3 nHz under the inverse-frequency tail. [NANOGrav](https://doi.org/10.3847/2041-8213/acdac6) background normalization is about 50 times larger there. It is not an instrument sensitivity. The complex branch has different defects.

A first-power D transmits a possible force about 8.54×10¹⁹ times the pivot slope for |sin(θ+D)|≈1. Seventh power leaves slope and curvature unchanged at zero classically. For a Gaussian fluctuation with variance w=(G/(4πv))², the unsuppressed leading odd contraction gives a slope ratio 105w³χd/(2ℓG⁴)=.00958. Curvature from the next term is below 5×10⁻³⁸ of the fitted magnitude in this test. The worst-case 10 MeV deadline requires d>.0088 by 1−cos d≤d²/2. Requiring the leading shell stress below 1% puts d<.0054 across the χ box. **The two screens have no overlap in this prescription.** This cutoff diagnostic is not a physical lower bound on renormalized slope. Taking d=nv/f instead cancels f in ΔV≈m²n²v²/2. n=1 gives only 2.15 MeV. n=12 clears even the late geometry at central χ but fails the shell test. Nothing quantizes that coefficient in this action. [CP audit](cp/README.md) finds a separate alignment problem.

[Surface dynamics](wall/README.md) exposes the missing variable. With the same endpoint phases, unwound closing walls furnish <1.90×10⁻⁶ cold-target energy equivalents in the tested cases. A single compact winding per scaling area stores about 2.446 target equivalents. Conversion and coverage are both unknown. A homogeneous switch would predict a much larger spurious yield. This corrects the temptation to read abundance from the gap.

## 3. Combining the fields changes the defect question again

[Later protocol](hybrid.md) · [Calculations](hybrid.py)

Replace y⁷ by Re[(Z⁷+Z⁸)/2] with Z=Φ/v. This is an exploratory choice of adjacent harmonics. Isotropic Gaussian contractions of each holomorphic monomial vanish apart from the mean. Unequal radial and transverse variances, mass thresholds and allowed counterterms spoil that cancellation. There is no protection of the entire action. A pure seventh harmonic on a circle has seven degenerate minima. Radial shifts on the actual valley can even split those zeros. For the mixed pair on the unit circle put K=1−(cos 7ϕ+cos 8ϕ)/2. The chord inequality in Lean gives K≥(1−cos ϕ)/4. Equality to zero requires the same unit phase in both harmonics and thus ϕ=0 modulo 2π. This persists on the exact valley. With R=r₀/v between 1 and 2 the radial equation gives R−1≤ℓ(1−cos ϕ)/1.9 by its slope there. Hence the correction to K is ≤8·128·ℓ(1−cos ϕ)/1.9. The two potentials are nonnegative and vanish together only at this point and θ=0 mod 2π. The leading angular potential is quartic, so one true vacuum does not imply a massive angular mode.

Hold R=1 in the late angular **effective** model, dropping the spurious frozen radial cost. For one winding of ϕ at zero temperature, projection gives a potential floor 4χ sin²(dK/4). Completing a square and integrating along any path gives a tension ≥S(1−d²/24), S=2πv√(χ/2)d. Here 0≤K≤2 and ∫K dϕ=2π. Holding θ=0 gives an upper bound √2 S. Arb encloses the resulting bounds conservatively by **147.46 to 214.21 GeV³** across the χ box. The upper bound is below 3.57×10⁻¹¹ of the original heavy tension. This is conditional on the radial reduction and unit winding, not an exclusion of paths through the origin. Kinetic length matters. Following θ=−D/2 exactly costs 1485 GeV³, versus 211.4 for frozen θ. A trial θ=−.00173 D slightly improves the latter. A potential minimized pointwise need not give a low-energy field profile.

### Why one cold vacuum can still give multiple hot minima

Treat the plasma as a slowly varying uniform source. To leading order in ε at fixed bath entropy the trace contributes Y sin θ, Y=ε(ρ−3P). Write a₂=χ for the cold sector and a₁=χ/[1+(T/.155 GeV)⁸] for an illustrative visible crossover. The squared amplitude minimized over θ is

    a₂²+a₁²+Y²+2a₁(a₂ cos D+Y sin D).

The preferred D is atan(Y/a₂) clipped to the available interval for positive Y. For the central EOS in a radiation bath this gives two candidate orientations at .155 GeV, six at 4 GeV, fourteen at 6 GeV and two at 8 GeV. The counts here use the circular approximation and numerical root bracketing. Saturation begins around 7.38 GeV. At zero trace the unique cold minimum returns. The EOS sets the trace to zero artificially at very low temperatures. A true plasma, radiative tilt or extra terms can change the late selection.

This is an equilibrium calculation. Even when θ follows its minimum the angular field need not. As a diagnostic compare 2πvd√a₁ with πv² ln(mI/H) H. These scales cross near 2.87 GeV. The first is a reference winding cost with Y omitted, not a computed time-dependent wall pressure. A causal network simulation with both phases, nonzero charge and scattering is needed to decide whether the multiple minima populate, annihilate or trap angular energy. The stationarity test raises that question without assuming a thermal network.

### A sign discriminator invisible in cold mass measurements

[Post-score test](sign.md) · [Z3 and interval output](sign.log)

Write D=s d K with s=±1. At Y=0, changing s is exactly compensated by reflecting θ in the leading potential and its canonical kinetic energy. It preserves the pole, cold scalar residue, and reduced winding cost. Keep the sign of the trace coupling fixed. The plasma comparison maximizes

    χ cos(d K) + s Y sin(d K).

For s=−1 and positive Y, any 0<dK≤.01 strictly loses to K=0. Thus the preferred **global** orientation stays unique in this approximation. Other local minima can persist. For s=+1 and positive Y the curvature at the cold orientation is negative. Specifically

    m_ϕ²(0)=−s Y a₁ d (49+64) / (2 v² √[(χ+a₁)²+Y²]).

At 6 GeV, |m_ϕ|=8.06×10⁻¹⁷ GeV with opposite signs of the squared mass. A .2 rad probe shifts the minimized energy by +2.19×10⁻²² or −7.94×10⁻²³ GeV⁴ respectively. Arb verifies the derivative by a symmetric finite difference to 10⁻⁷ relative given a small input box around the interpolated Y/χ. The physical EOS uncertainty is larger. The two sign choices exchange roles for negative trace. These are falsifiable dynamical differences at matched leading cold couplings. They rely on neglecting higher-order conformal effects, phase-dependent counterterms and departure from the static minimum. Reflecting the sign of β as well would exchange conventions and remove this comparison.
