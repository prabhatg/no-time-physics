# Energy transport from the geometry of arrival

[Forecast](plan.md) · [Mesh](grid.md) · [Constant curvature](follow.md) · [Free expansion](spread.md) · [Lean](Front.lean) · [Numerical audit](check.log)

## One scalar stress

Use the [LAW-0254 preparation](../LAW-0254/filter.md). Write z=mI t_J from the nominal first outer turn, X=mI x, y=φ/v₀ and p=∂z y. Supply flat proper distances and time in a short patch. G=1500 GeV, v₀=1180484.28888 GeV, mI=10.7819495619 GeV and mI² v₀²=32G⁴ to rounding. Energy units are G⁴. With U=(1−y⁴)², f=−U′/32 and g=3H/mI+γ y⁶,

    ∂z p = Δy + f(y) − gp,      e = 16p² + U,      ∂z e = 32p Δy − 32g p².
    ρ = e + 16|∇y|²,           ∂z ρ = 32 div(p ∇y) − 32g p².
    P = 16p² − U − (16/3)|∇y|²,      Θ = ρ−3P.

H=G²/(√3 M), M=2.435×10¹⁸ GeV, γ=mI²/(64πv₀²). The short patch keeps homogeneous drag and neglects the metric variation, O(10⁻¹¹) in scale factor. These are effective inputs. A separate gauge calculation removes the perturbative width to avoid double counting. Spatial work, expansion loss and the hypothetical visible heat 32γy⁶p² are distinct.

For a plane y=Y((z−s·X)/√(1−|s|²)) with constant |s|<1, g=0 and Y a conservative unit-energy excursion, Θ=4U−32Y′². Thus ∫(4−Θ)dz=96I√(1−|s|²), I=∫Y′²dz=.2849673784. A spatially varying delay cannot in general be treated as a collection of independent homogeneous oscillators.

## From a surface to a prediction

With signature +−−−, where ∂y is timelike define S=sgn(p)√(p²−|∇y|²), u=(p,−∇y)/S, θ=∂·u and D=u·∂. Directly, Dy=S and □y=DS+θS. Therefore

    D(16 S² + U) = −32 θ S² − 32 g S p.

At a spatial stationary point with p≠0 the Hessian of the arrival time T(X) through a fixed field level is −Hess y/p. Its trace K=−Δy/p equals θ. A leading positive maximum drains mechanical energy locally. For a reversing field with unchanged Laplacian the sign can reverse. The normal is singular through a turn. The fixed-site energy identity above stays regular.

The [first forecast](test.py) uses only the ascending near-.25 section of a selected returning maximum. With b=y at that section, p_sep(y)=y²√(2−y⁴)/4,

    predicted e loss to descending 1 = 32 K [I−∫₀ᵇ p_sep dy−∫₀¹ p_sep dy].

For 255–257 the 64³ forecasts .06903, .05707, .04021 exceed measured losses .06460, .05397, .03870 by 6.86%, 5.74%, 3.89%. All three pass the frozen sign, time and factor-two gates. These are fractions of G⁴. Their first upward z values are 430.019, 426.979 and 404.565. The 48³ runs shift these times by <.004 and losses by <.12% relative. A uniform control loses 1.42×10⁻⁶ numerically, well above exact drag. It diagnoses integrator error.

[Second forecast](extend.py) evolves y″=f−K y′ from the actual b,p. Replacing the conservative quadrature this way passes the 3% loss gate in 4/4 new cases 258–261. First arrivals differ by less than .001 z. It misses 3% on two calibration cases 254 and 255. An earlier, independent location estimate selects the maximum on the 96³ Fourier-interpolated linear map −δe t⁴ W/1280 at z=280. The outgoing shoulder t includes the analytic offset. Distances on the centered torus to the chosen .25 site are 21.0,38.4,7.5,597.5. **Only three of four within 60.** The true return was followed even on the miss. A leading rank at one time need not survive. Initial reporting used corner coordinates against centered ones. Correcting the origin by half a box in each axis affected distances alone.

## Let the front spread

In normal coordinates launched from the near-.25 surface, straight timelike normals initially at rest at the center have local separation factors 1+s kᵢ at elapsed proper time s, with kᵢ the eigenvalues of −Hess y/p there. The separation determinant gives

    θ_free(s) = Σ kᵢ/(1+s kᵢ),       θ_iso(s) = K/(1+sK/3).

Use each in y″=f−θ y′, with s=z−z₀. These are local predictors. The exact normals need not stay geodesic and there is no timelike congruence guaranteed through the turning point. In particular spatial variations in S can accelerate them. No friction was fitted. For positive curvatures and s≥0, θ_free≤θ_iso≤K. With μ=K/3 the first gap is exactly Σ s(kᵢ−μ)²/[(1+sμ)²(1+skᵢ)]. Hence a directional correction that begins at order s times the eigenvalue variance. This bounds the coefficient, not the nonlinear solution error.

| Seed | Measured loss | Fixed K error | Spherical error | Three-axis error |
|---|---:|---:|---:|---:|
|262|.038148|+2.332%|+.393%|+.034%|
|263|.044962|+2.416%|+.126%|−.005%|
|264|.062092|+3.183%|−.032%|−.096%|
|265|.071021|+3.731%|+.027%|−.026%|
|266|.044418|+2.587%|+.326%|−.100%|
|267|unresolved|—|—|—|

[Scores](spread.log) use predicted/measured minus one. Five successes, zero incorrect resolved classifications at 1%, one missing, no revoked results. Both expansion models pass both numerical targets. Spherical wins seed 264. Relative grid shifts of .17–.26% for 262,264,266 exceed many residuals. [Refinements](refine.log) retain small conditional errors as both input and target change. The 267 maximum jumped to the mirror edge at z=334 on both grids. Switching to a periodic evolution through 340 and selecting again gives [recovered](rescue.log) losses .04061 and .04040 at two resolutions. This changes the preparation of the patch and earns no extra hit. A wider 263 box observes a second rising crossing at 414.09606 vs 414.09689 predicted by free spreading and 413.98675 by constant curvature. A single extension cannot establish repeated-cycle accuracy.

## What leaves the peak

The [patch solver](patch.cpp) shares each gradient bond between endpoints. Site i has 8Σ cᵢⱼ(yⱼ−yᵢ)² in edge energy, c₁=4/(3h²), c₂=−1/(12h²) for the fourth-order stencil. Summing changes of site and edge energy leaves 16 cᵢⱼ(pᵢ+pⱼ)(yⱼ−yᵢ) at each boundary bond. Opposite orientations cancel. Signed work includes drag and is integrated at all RK stages. In the final cube with half-side nearest 4, average energy drops .0561–.0923 in the 64³ held runs. The visible heat integral stays below 2.46×10⁻¹² and homogeneous drag is also negligible. Near-all the loss is exported. The maximum recorded energy-minus-work residual is below 5.1×10⁻⁶, decreasing to 3.25×10⁻⁷ on halving the final step cap in the control. This audit covers the final window only.

The mean local pressure/energy integrated over each last patch window is −.38466 to −.38349 on 255–257. The trace-deficit integral is 26.63–27.32. Its zero-mode equivalent scaled by m/(4mI) is 3.09–3.17×10⁻¹², m=5 meV. To turn this into the initial homogeneous scalaron velocity multiply by 4α A³ G⁴/(M²m²) as in [the parent matching](../LAW-0254/gravity.md), **only if** the local stress represents the whole volume. For an actual localized source the scalaron gradient term matters. No such extrapolation is made. The sampled mean norm of the traceless gradient stress 32√(2/3)〈|∇y|²〉 is at most .000513 in those cases using centered differences. This is neither a transverse projection nor a temporal spectrum.
