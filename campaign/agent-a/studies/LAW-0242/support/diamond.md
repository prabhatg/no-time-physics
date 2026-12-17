# A count and three optical axes separate two curvature contractions

[Agent B proposal for LAW-0242](https://github.com/prabhatg/no-time-physics/pull/521) · [Design](diamond-plan.md) · [Scoring](diamond.py) · [Log](diamond.log) · [Algebra](Rod.lean)

**The homogeneous ratio cannot be applied to an ordinary material density.** An ideal, properly supported three-axis arm average gives −5/8 instead of −5/16 for weak, pressureless Einstein matter. Even at laboratory densities the fractional count correction is tiny.

## Small causal intervals

Use signature −+++, c=ℏ=1, a geodesic observer of unit tangent u, and full timelike tip separation τ. Count events throughout a normal neighborhood, sampled at stable intensity λ per metric four-volume. Define R=Ricci scalar, U=R_ab uᵃuᵇ, G_uu=U+R/2 at the midpoint. Use the curvature convention R=12H² in de Sitter. The 4D small-interval mean from [Gibbons and Solodukhin](https://arxiv.org/abs/hep-th/0703098) and [Roy, Sinha and Surya, Eqs. 31–32](https://arxiv.org/pdf/1212.0631#page=9) is

    E N = λ π τ⁴/24 × (1+n+…),       n=τ²(U/30−R/180)=τ²(G_uu/30−R/45).

The ellipsis denotes higher derivative and higher curvature terms. Require weak curvature and slow variation across the diamond. The formula is for the spacetime order, not a photon cone slowed by glass. In Einstein gravity G_uu=ρ_u/M² plus any vacuum term treated consistently as stress, with M the reduced Planck mass. For a rest-frame perfect fluid with no other source, n=τ²(ρ+6p)/(90M²). In a linear source-free homogeneous scalar perturbation the first-order G_uu vanishes, giving the earlier −Rτ²/45 term. A matter density cannot be included by changing R while holding G_uu at zero.

An independent observable uses Fermi coordinates around the same freely falling center, with ideal mirrors held at fixed proper radial length L=τ/2 on three orthogonal axes. Along radial lines g_00=−1−R_0i0i r² to this order. The spatial and mixed corrections along the ray vanish by Riemann antisymmetry. In a quasi-static gate the straight path gives the first travel correction: the first variation of flat travel time with respect to a path deformation at fixed endpoints vanishes. Integrate (1−R_0i0i r²/2)dr. Thus the mean over axes of the fractional round-trip residual is y=−τ²U/72. This removes directional Weyl contributions at this order. Simultaneous fixed Fermi and fixed cosmological proper lengths agree to first order for the weak homogeneous case. A finite elastic support needs the [material correction](README.md), even at short L. Solving,

    τ²G_uu = −288 y−90 n,        τ²R = −432 y−180 n.

An optical clock array could test the inferred density and curvature if mechanical, refractive, loading, acceleration, and synchronization terms were controlled. A single diamond count does not measure both.

## Order-only comparison at fixed ensemble means

Let C_k count ordered k-chains, C₁=N, and define d_k=E C_k/[χ_k (E N)ᵏ]−1. For a Poisson sample the flat 4D coefficients are χ₂=1/20 and χ₃=1/2100. Use [Roy, Sinha and Surya](https://arxiv.org/abs/1212.0631) for the relative k-chain correction kτ²[U−R/(4k+2)]/[3(4k+6)] to the flat mean. Removing k times the count correction leaves

    315 d₂ = τ²(2R−6U),            315 d₃ = τ²(4R−14U),
    8 n = 35 d₂−21 d₃,            16 y = −70 d₂+35 d₃.

These last two combinations predict a relative volume and ideal three-axis radar residual at the same scale. There is no order determination of the scale τ itself. This is a consistency relation for the small-diamond continuum approximation. A different count-based curvature construction is [Benincasa and Dowker](https://arxiv.org/abs/1001.2725), based on weighted causal layers and a discrete wave operator.

Uniform independent thinning cancels in the moment ratios. Differential acceptance, missing causal links or clustering need new calculations. These are ratios of expectations. A finite-sample estimator can use independent panels for normalization or factorial moments with modeled noise. Chains sharing an event are not independent observations. A useful falsifier would compare the two chain shapes to the supported optical array and count-clock response on many independently prepared diamonds. A disagreement could disfavor uniform Poisson sprinkling of that metric or an instrument premise. A metric theory with the identical full order and record law evades every such comparison. An exclusion of that unrestricted rival is logically impossible on these records.

## Screened matter in the repaired action

In [LAW-0239](../../LAW-0239/action.md) take Φ=1+R/(3m²), zero vacuum integration constant and weak fields. The trace gives

    (1−□/m²) R = (ρ−3p)/M².

The linear metric equation gives G_uu=ρ/M²+∇²R/(3m²) in a local comoving frame. For static sources this becomes G_uu=[(2ρ+3p)/M²+R]/3, hence

    n = τ²[(2ρ+3p)/M²−R]/90.

A static Fourier component of the trace has multiplier m²/(k²+m²). The long-scale limit recovers Einstein. In a homogeneous dust sphere of radius B with regular center and decaying exterior, the Yukawa kernel m² exp(−mr)/(4πr) gives R(0)=ρ[1−(1+mB)exp(−mB)]/M². At the center the dust volume term relative to Einstein lies between 1 and 2. Material support or pressure cannot be dropped for arbitrarily strong sources. Here the static dust profile is a weak leading density control with pressure and confining stresses negligible in comparison to rest energy.

Numerical illustration with mass density 10⁴ kg/m³, ρ/M²=8πG_N ρ_mass/c² in inverse square metres, and m=.020 eV. Use full light length cτ. The uniform retained budget is 3.333×10⁻¹⁰ eV⁴ from [LAW-0241](../../LAW-0241/cells/README.md).

| cτ | B | R/(ρ/M²) | n | y/n | Expected flat count | Ideal count SNR |
|---|---|---:|---:|---:|---:|---:|
| .01 m | .1 m | ≈1 | 2.074×10⁻²⁸ | −.625 | 2.878×10⁸ | 3.52×10⁻²⁴ |
| 1 μm | 10 μm | .2692 | 3.589×10⁻³⁶ | −.4491 | 2.878×10⁻⁸ | 6.09×10⁻⁴⁰ |

The estimates keep only the leading curvature term, treating the interior as a continuum. The first diamond is well inside the uniform bulk, and the second has m cτ/2≈.051 in natural light units. Differing source profiles change the coefficients. SNR=|n|√(flat mean) assumes perfect reference calibration, Poisson sampling and zero background error. Unknown count normalization can absorb the entire effect. Actual ordinary matter has electromagnetic dispersion and molecular structure. An evacuated optical channel changes the stress at the sampling points and cannot silently reuse the homogeneous interior result.

## Time and distance carried separately

Using the same conditional mean rate, the [LAW-0239 de Sitter design](../../LAW-0239/counts/README.md) with C=λ_ret/H⁴ remains possible at the nominal H₀=1.43772×10⁻³³ eV as far as storage alone is concerned. C=10⁸ needs 1.282×10⁻¹¹⁴ of the assumed cap. Its 99% simultaneous forward envelope gives 223.61–226.40 cycles around 225 for the second tagged clock but .4902–.5376 around .514396 for the independent arm. At C=10¹⁰, requiring 1.282×10⁻¹¹² of the cap, the arm envelope .5120–.5168 passes 1% too. The calibrated clock, frequency ratio, geometry, event labels and constant thinning remain inputs. C is a dimensionless intensity coefficient, not an event count. Applying the horizon average uniformly to a laboratory is an additional assumption. Neither demonstration identifies a fundamental ontology.

SymPy checks the 4D coefficient system and inverse. Four Lean statements check the reduced density, radar and shape implications. Four Z3 exclusions and one witness test the algebra, including a single-volume ambiguity. The continuum expansion is imported, and experimental feasibility is unestablished.
