# A compressible source, an unstable shell and a light path

[Profile calculation](core.py) · [Numerical results](core.log) · [Central and exterior enclosures](dense.log) · [Delay and orbit](response.log)

## A source with pressure

Use a minimally coupled cold barotrope on L, empty R, and a regular center. One covariant realization is a shift field with proper gradient norm σ=√(2X) and P=C(σ−μ)² for σ>μ>0. Use vacuum outside. Then ρ=C(σ²−μ²), dP/dρ=1−μ/σ and the relativistic enthalpy integral is ln(σ/μ). This equation of state is compressible, with a real sound speed on the positive-density branch. Its weak cold limit is the n=1 polytrope P=ρ²/(4Cμ²) with specific enthalpy H=ρ/(2Cμ²). The approximation assumes H≪1. Neither the vacuum interface nor a microscopic solar model follows from the fluid. At the interface the sound speed vanishes, so the interior principal calculation cannot be used there.

Keep the [k=4 static solution](../LAW-0235/deform/README.md). For T=2GM(<R)/(p m²R³), δ=b_L−1, the slow acceleration factor is F=1+(−δ+4δ³/3)/T. Use ρ=ρ₀θ, x=R/R₀, R₀²=2H₀ pM²/ρ₀, I=∫θ x² dx and T₀=ρ₀/(3p M²m²). Hydrostatic balance and the spherical mass equation become

    I′=x²θ,    θ′=−F(3T₀ I/x³) I/x²,    θ(0)=1.

Take T₀=100. DOP853 integration with two maximum step sizes gives the first surface at x≈3.13120, I≈3.11779. A compactness of 2.12×10⁻⁶ fixes H₀≈2.12911×10⁻⁶. Central pressure is about 1.06×10⁻⁶ of the density. The surface T≈30.4675 places the tested vacuum shell T=10 at 1.44970 surface radii. The density normalization and stiffness were chosen for this test. No measured equation of state was fitted.

In the core, evaluate the [same quadratic response](tide/README.md) with zero derivative of the mean load at the center. The time-axis coefficient gives the kinetic matrix after multiplying by −4 in the imaginary-frequency convention. Isotropy separates the scalar and tensor representations. For k=0 this independent calculation matches the [moving-center formula](action.md) at T=.1,1,1.8. Small loads can have positive gravitational kinetic and gradient matrices. At k=4,T=100 the minimum kinetic eigenvalue is about −9071.27, with minimum gradient eigenvalue +2.857. Independent interval arithmetic at central T=10 gives K_LL<−566, det K<−1645, G_LL>75 and det G>220. The [whole-family test](family.md) explains the sign. These central and exterior tests use different background derivatives even at equal T. Matter fluctuations are regular at the center. At finite sound speed require q well above the inverse density scale and the local Jeans wave number of order m√(3T)/c_s in leaf units. The limit is nonuniform as c_s tends to zero.

## A separate exterior failure

At exterior T=10, [eliminating the Einstein responses](tide/README.md) gives a positive temporal Schur block with entries K_LL≈116.937, K_RR≈2.926 and determinant ≈342.188. This high imaginary-frequency test does not certify the inertia of every mode at every wave number. The radial static Lagrangian is negative definite numerically. The angular static determinant is strictly negative. [Arb](tide/pole.log) encloses a zero for positive w=(Im ω/q_hub)² with no zero Einstein denominator, giving .4830078 < Im ω/q_hub < .4830080. This is a local instability in the leading equations. The core kinetic failure and this exterior pole are distinct.

The nominal scale is Λ₃=(m²M√p)^(1/3). It is a power-counting estimate before background field normalization. With M√p=2.435×10²⁷ eV, R_s=6.957×10⁸ m, and U=b_L R at T=10, choose q_hub U=1000. The corresponding wavelength is 2πU/1000 and q_L=b_L q_hub. For a sphere scaled to the same radius and compactness, [the arithmetic](dense.py) gives

| m (eV) | Λ₃ (eV) | R at T=10 (m) | q_hub (eV) | Formal e-fold time |
|---:|---:|---:|---:|---:|
| 1.0581×10⁻¹⁹ | 3.01×10⁻⁴ | 1.009×10⁹ | 3.58×10⁻¹³ | .00381 s |
| 1.36×10⁻³² | 7.67×10⁻¹³ | 3.96×10¹⁷ | 9.12×10⁻²² | 17.3 days |
| 3.17×10⁻²⁸ | 6.25×10⁻¹⁰ | 4.85×10¹⁴ | 7.44×10⁻¹⁹ | 30.5 min |

Only the first row uses the computed polytrope. The others rescale its mass and radius as prescribed exterior data. All three give Λ₃/q≈8.4×10⁸. The cancellation of m follows from R∝m^(−2/3). The example would fit below a local cutoff even if it were reduced to 10⁻⁷ of the nominal scale. No such lower bound on the true cutoff was established. A collapsing kinetic coefficient can invalidate the expansion. The solar inverse radius is about 2.84×10⁻¹⁶ eV. An inverse millimetre is about 1.97×10⁻⁴ eV, already above the two light-mass vacuum estimates. Microscopic probe energy and gravitational momentum transfer are different tests. A weakly dispersing background at one wave number cannot license a laboratory calculation at every energy.

## Why the radial profile alone misleads

The following numbers are **counterfactual diagnostics** from the failed weak branch. They are not predictions of a viable solar solution. Put μ=GM_body/p, T=2μ/(m²R³). Deep on the lower k=4 branch δ→−1/2, so the lapse and spatial acceleration factors relative to μ/R² are 1+1/(3T) and 1−2/(3T) to first inverse-load order. Thus γ_loc−1≈−1/T. The sum of isotropic weak potentials is −2μ/R−m²R²/12 plus a constant. A fixed proper-rate clock between R and 2R reads μ/(2R) plus m²R²/4. For nearly circular motion κ²/Ω²=1+d ln F/d ln R, so 1−κ/Ω≈−1/(2T). These terms sit beneath omitted weak-field and matching corrections at the light benchmark. A bound on local slip alone does not imply a Cassini bound on a trajectory.

Define two parallel test chords with the same longitudinal endpoints −z₁,z₂ and impact b₁,b₂. The common additive potential cancels. To first weak order the one-way differential delay is

    Δt=2μ [I(b₁)−I(b₂)]+m²(b₁²−b₂²)(z₁+z₂)/12,
    I(b)=asinh(z₁/b)+asinh(z₂/b).

This is the line integral of the negative potential sum in a prescribed static geometry. Fit μ_cal=μ[1+1/(3T_cal)] at one slow orbit. Form γ_fit=Δt/{μ_cal[I(b₁)−I(b₂)]}−1. With 1.36×10⁻³² eV, z₁=1 AU, z₂=8 AU, b₁=1.6 and b₂=4 solar radii and calibration at 1 AU, [response.py](response.py) gives a reference 18.05 μs, a direct correction −1.16×10⁻²⁹ s and γ_fit−1≈−3.59×10⁻²¹. A second slow orbit at the Mercury radius changes by −1.69×10⁻²¹ fractionally after that calibration. The extra nearly circular apsidal fraction there is −1.56×10⁻²². The formal isolated Earth-source lunar value is −1.52×10⁻²³. No eccentric, multi-body, plasma, path endpoint or ephemeris fit has been made.

For comparison [Cassini](https://pubmed.ncbi.nlm.nih.gov/14508481/) reports γ−1=(2.1±2.3)×10⁻⁵. The unscreened dilute γ=.503252 conflicts with it at long range. [Lee et al.](https://pubmed.ncbi.nlm.nih.gov/32216404/) give 38.6 μm at 95% for unit Yukawa strength. The tree instead has two linear strengths totaling 152.73. The [earlier orbital proof and response proxies](../LAW-0235/windows/README.md) retain the negative epicyclic band and a 12–16 meV sensitivity estimate. Nonlinear superposition cannot be inferred for the actual apparatus. No revised experimental limit follows.
