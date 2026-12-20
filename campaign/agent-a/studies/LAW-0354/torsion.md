# Does the ring survive a short-range force test?

[Independent calculation](torsion.py) · [Force, calibrated limits and all 85 ranges](torsion.log) · [Lee et al., PRL 124, 101101 (2020), Fig. 5 and last page](https://arxiv.org/pdf/2002.11761#page=4) · [J. G. Lee, University of Washington dissertation (2020), §11.4 and Table 11.4, printed p. 134](https://digital.lib.washington.edu/researchworks/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download)

## Extra assumptions

Suppose one canonically normalized mode couples to ordinary mass with the same dimensionless strength β on both bodies, through a linear trace coupling $βφ T/M_{\rm red}$. Then the extra static potential is $-GmMα e^{-r/λ}/r$ with $α=2β^2$ and $λ=ℏc/m_0$ in energy units. This follows from single scalar exchange and $M_{\rm red}^{-2}=8πG$. Use the gravitational-strength benchmark α=1. Ignore screening and any other poles. For degenerate states α is the summed strength at that pole. This portal costs new physics. An unbroken charge on the twisted fields forbids a linear coupling of a charged scalar to neutral mass. One must supply a neutral realization or break the symmetry and recheck masses and vacuum energy. Pure gravitational coupling of a scalar's stress does not imply this force.

## Existing experimental screen

Use the published absolute-strength limit and the corresponding dissertation table. Interpolate log strength linearly in log range, bracketing 24.8 by 22 and 25 μm and 31 by 28 and 32 μm. The tabulated absolute bounds are consistent within .6% with the symmetric interval containing the Gaussian two-sigma probability about zero using the quoted fit and uncertainty. Enforcing exactly .9500 rather than .9545 misses the rounded table by up to 1.92%. Retain the authors' values. The separate positive contour uses the dissertation's joint Δχ²=6.17 convention. These numbers refer to this experiment only.

|λ in μm|Approximate 95% limit on abs(α)|Equivalent abs(β) ceiling|Positive joint contour α|Power for α=1, fixed range|
|---:|---:|---:|---:|---:|
|24.8|6.67|1.83|8.24|.077|
|31|2.39|1.09|2.93|.262|
|40|.877|.662|1.06|.938|
|50|.419|.458|.494|>.999|
|100|.0766|.196|.0813|>.999|

The power column uses a two-sided Gaussian 5% test with the interpolated standard error. It is a design diagnostic, separate from the published limits. The short-range points are underpowered to rule out α=1. The interpolated unit crossing at 38.63 μm checks the published 38.6 μm, which takes precedence. Positive joint contour crossing is approximately 40.66 μm.

If the gravitating ring supplies the full reference and α=1, the absolute limit implies **5.112 < m₀ < 7.962 meV** to the displayed precision. With $F=ρ L^4$ and $m_0 L<π$, a necessary condition is $F<ρ_Λ(π\,38.6\,μ{\rm m}/ℏ c)^4=3.5922$. The response length L itself is not the force range. Independently diagonalize the seeded difference operators by singular values. In hopping units with log-mass vacuum difference z and dimensionless gap b, scaling to the reference gives $λ=(ℏ c/b)(z/ρ_Λ)^{1/4}$.

|Sites|Uniform λ in μm|Disordered range in μm|Pass absolute α=1 test|
|---:|---:|---:|---:|
|3|30.946|35.57–49.19|8/16|
|4|27.767|31.00–42.99|13/16|
|5|26.585|29.28–38.06|16/16|
|8|25.449|28.00–35.36|16/16|
|12|25.075|26.10–31.64|16/16|

All five uniform cases and 69 of 80 disordered cases survive this screen. The positive joint contour keeps two additional disordered cases. This exploratory count depends on the specified disorder ensemble. No laboratory evidence for the ring follows. A compensated constant, fixed-volume gravity or absent portal breaks the inference from the reference density.

## A finite-body torque calculation

Choose two uniform tungsten test spheres of radius R=.5 mm centered at (±b,0) and two fixed source spheres of radius S=1 mm centered at ±(b,d). Take b=20 mm, density 19,300 kg/m³, $d=R+S+52$ μm and $G=6.67430×10^{-11}$ SI. Rotation is about the central vertical axis. This is a hypothetical balance with calibrated or subtracted support response. Lee et al. used patterned disks, so we use their published exclusion for inference, with no attempt to refit their apparatus.

Spherical angular integration gives an exterior potential form factor $3(x\cosh x-\sinh x)/x^3$ for each body with x its radius over λ. Strip off the surface exponential by defining $f(x)=3[(x-1)+(x+1)e^{-2x}]/(2x^3)$. For center distance r and cross distance $D=\sqrt{4b^2+d^2}$ the extra attraction and signed torque are

$$
F(r)=\frac{GmMα}{r^2}(1+r/λ)e^{-(r-R-S)/λ}f(R/λ)f(S/λ),\qquad
N_z=2b[F(d)-(d/D)F(D)].
$$

The code independently integrates the radial form factors. Forces and torque vanish at α=0. Reversing both source offsets reverses the torque. The Newtonian near force is $2.26×10^{-14}$ N.

|Range μm|Extra near force N|Extra net torque N m|
|---:|---:|---:|
|24.8|5.58×10⁻¹⁹|2.23×10⁻²⁰|
|31|1.63×10⁻¹⁸|6.53×10⁻²⁰|
|38.6|4.30×10⁻¹⁸|1.72×10⁻¹⁹|
|50|1.23×10⁻¹⁷|4.93×10⁻¹⁹|
|100|1.44×10⁻¹⁶|5.76×10⁻¹⁸|

These are static predictions. Surface forces, shields, torsional response and integration time require a separate instrument model. Geometry, mass density and ℏc are supplied. No clock or ruler emerges from this test.
