# Does counting both radiation sectors recover their curvature split?

[Review of #501](https://github.com/prabhatg/no-time-physics/blob/main/campaign/agent-b/handoff/review-pr501-2026-12-16.md) · [Design](volume-plan.md) · [Arb certificate](volume.py) · [Log](volume.log) · [Local records](README.md)

**Two expanding solutions have the same ratio of proper four-volumes at a selected event and opposite signs of the L curvature.** Even the entire L radiation phase, shift current and causal order on a finite common patch can agree between these solutions. Additional cross-sector data can recover the curvature split under the homogeneous tree equations.

## Three ratios

Take the spatially flat homogeneous branch from [LAW-0233](../../LAW-0233/scalar.md). Let u=y_L, v=y_R here denote positive metric scale ratios, distinct from the material velocity symbols in the [record study](README.md). The leaf lapses are n_i and the relative light speeds in hub units are w_i=n_i/y_i. Match the **same infinitesimal spacetime cell** in both sectors. Set

    Y=v/u,      W=w_R/w_L,      χ=e_R/e_L,      V=dVol_R/dVol_L=Y⁴W.

For the two links S_i=√(g_i⁻¹g_hub), det S_i=1/(n_i y_i³). Their determinant ratio det S_L/det S_R is V. A direct √(g_L⁻¹g_R) in the diagonal homogeneous frame has determinant V as well. This is a dimensionless ratio even when a common physical scale is unknown.

1. For events with proper intensity λ_i, the ratio of expected counts is (λ_R/λ_L)V. A calibrated intensity ratio is essential. Two independent ensembles at the same coordinate tags require a joint identification map. Ratios of raw finite counts have missing denominators and sampling noise.
2. A supplied physical alternative uses radiation events proportional to shift flux times phase. Their four-density is C_i^(matter) (2X_i)²=4ρ_i/3 for P_i=C_i^(matter) X_i². This is a postulated sampling law motivated by the conserved current. With equal efficiency their intensity ratio on the common cell is J=(ρ_R/ρ_L)V=χW. This differs from V, even on exact solutions. Sampling per unit proper volume would require separate standards.
3. A joint causal comparison of the two cones on common infinitesimal coordinate displacements gives W. In the exact model the left and right trace readings satisfy

       2−C_L = W(2−C_R),       C_i=R_i/(3 H_i²).

   This follows by substituting C_i=2+(2−g)/w_i with g=−d ln(3H²)/d ln B. Thus a known conserved ratio χ and paired radiation counts give one linear relation between the two curvatures. If C_L is independently known this determines C_R. The relation by itself leaves a free amplitude. A joint clock or readout bridge would be a new resource in this setup.

## Equal geometric count ratios with different curvatures

For the given p and c=p/(1−2p), choose u,v, then set x=c(u³+v³−2) and e_i=p y_i²[x+3 y_i(y_i−1)]. This specifies each instantaneous solution, with its local continuation fixed by the two radiation conservation laws.

| Solution | u | v | V | C_L | C_R | W | χ | J |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 1 | 1.2 | 1.15415842 | .826258 | −.108785 | .556596 | 163.1542 | 90.8111 |
| B | 1.35 | ≈1.458128428 | 1.15415842 | −.152931 | −.538708 | .848042 | 1.63887 | 1.38983 |

**Certified conditional counterexample.** At 150-bit precision Arb brackets V_A strictly between the endpoint values V_B at v=1.4581284279003741 and 1.4581284280866385 as represented in binary64, then encloses the entire interval. All denominators, radiation amounts and lapses needed by the construction stay positive. Continuity gives a v with exactly V_B=V_A. C_L−C_R exceeds .92 in A and is below .6 in B. Both pass the parent pointwise positive G,S₀,S₁ criteria. Those checks concern the local action only. The ratio V alone cannot determine the split without additional information about the loading or history. In particular the table changes χ. It does not refute identification with independently calibrated χ.

**Exact single-leaf indistinguishability for radiation records.** Work in the L conformal coordinates (η_L,x) in each solution. Normalize the comoving coordinates so e_L B⁴ is the same conserved constant in both. This is possible because the arbitrary origin of ln B can be shifted by a spatial normalization. Set the origin of η_L and the phase offset at the matched event. Then g_L=a_L² η_flat and φ_L=const+v₀ η_L with the same v₀, since 3 C_L^(matter) v₀⁴/4=e_L B⁴ in the chosen gravitational units. On any common finite conformal patch the L causal orders, phase values, comoving charge fluxes, angles, ideal comoving labels and the full material Poisson intensity C_L^(matter) v₀⁴ dη_L d³x coincide. One can use the very same realization. Hence every statistic of these records has the same law on A and B, including adaptive readouts depending only on the recorded history. The counterexample is inside the tree for homogeneous backgrounds. Changing the allowed probes to include known constant proper density, pressure in fixed units, massive test bodies, resolved gravitational disturbances, global boundary data or independent prior composition can invalidate the premise.

## A constructive inversion with stronger records

Now grant V from matched volume counts with known relative proper intensity, J from matched radiation records with equal calibrated efficiency, and W from relative cones. Then Y=(V/W)^(1/4), χ=J/W. For b=χ/Y² and Y>1, b>Y, the homogeneous equations imply

    c(1+Y³)u³ + 3(b−Y²)u²/(b−1) − 3(b−Y)u/(b−1) − 2c = 0.

Indeed b[x+3u(u−1)]=x+3Yu(Yu−1). The cubic has one sign change, regardless of the quadratic coefficient. Its constant term is negative and its leading coefficient positive. Therefore it has exactly one positive root. On admissible data, v=Yu then fixes x, both loads, their logarithmic derivatives and both C_i as in the [evaluator](volume.py). Check the reconstructed W to test consistency. Both rows satisfy this domain. The inversion is conditional on this action and data access. Equal leaves (Y=b=1) lose this inversion. No absolute duration, length or energy unit follows from the three dimensionless ratios. A fundamental metric rival with equal joint statistics remains allowed.
