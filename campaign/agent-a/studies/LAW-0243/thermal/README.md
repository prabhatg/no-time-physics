# Electroweak trace excitation without fitting a release time

**The 20 meV case misses the cold density by a factor of about 2,560. Both lighter mass fits inherited from the abrupt-release model now overproduce it.** With no incoming free oscillation, fitting the mass to a resolved crossover yields **5.43 meV**, force range **36.33 μm** and rest frequency **1.313 THz**. This is an inverse fit to the dark abundance. A thermal crossover determines when the source changes. Nothing here requires that the early homogeneous scalar was in its adiabatic state.

[Initial protocol](plan.md) · [Evolution](heat.py) · [Results](heat.log) · [Backward check](dual.py) · [Exploratory branch](fit.md) · [Torque fit](fit.log) · [Rivals](rival.log) · [Precision](sensitivity.log)

## Thermal inputs

Use the [D'Onofrio–Rummukainen thermodynamic table](https://www.mv.helsinki.fi/home/rummukai/sm_data.txt), [arXiv:1508.07161](https://arxiv.org/abs/1508.07161), Section V, Fig. 7 and reference 39. [plasma.csv](plasma.csv) retains columns 2 and 8–17 of all 901 reported temperature rows from 139.754 to 170.763 GeV, in their original units, with column names added. These numbers are the authors' interpolated continuum and perturbative results. They simulated at 24 temperatures. The displayed grid is not 901 independent simulations. The published errors omit a thermodynamic normalization systematic of order 1%. There is no full covariance here. This is calculated plasma input rather than observed expansion data.

The proposal to excite the scalaron using this rapidly changing trace is due to [Shtanov](https://arxiv.org/abs/2409.05027), especially Fig. 1 and Sections 4 and 6. Our contribution is a numerical test of the specific constrained Jordan evolution, a matched pressure sensitivity test, and the link to the previous torsion analysis. The masses of 3.82804 and 4.36633 meV were chosen by the [earlier abrupt release](../../LAW-0242/dark/README.md), not by Shtanov.

Write E=ρ/T⁴, P=p/T⁴, S=s/T³=E+P, D=Θ/T⁴=E−3P, C=C_V/T³. At zero chemical potentials let

    G=(dΘ/dT)/T³ = C−3S,    dS/d ln T=G,    dD/d ln T=G−4D.

Rather than differentiate the Higgs condensate, use the heat capacity built from the susceptibility. Interpolate G from the table with a cubic spline. Integrate S and T⁴D from the low endpoint and recover E=(3S+D)/4, P=(S−D)/4. With E and P so reconstructed, dρ/dT=C T³ and dp/dT=S T³ for C=3S+G. The adiabatic cooling law is dT/d ln a=A=−3T S/C. All temperatures differentiating this expression use GeV. We convert densities to eV units separately.

The reconstruction reproduces the tabulated c_s² within .0000024. The maximum absolute mismatch in D is .00760 and that in E is .00927. Taking the directly differentiated spline of T⁴D instead reproduces D but changes c_s² by up to .000624, material to a derivative-sensitive source. The fitted derivative R=Θ̇/(HΘ) in the primary reconstruction is −2.451 at 161 GeV and −5.934 at 159.5 GeV, consistent with Shtanov's rapid change.

## Equations and the two endpoints

Use M=2.435×10²⁷ eV, C₀=3M²m², x=m t, h=H/m, r=ρ/C₀, F=Θ/C₀, Y=Φ−1, V=dY/dx and U=A dF/dT. The [parent](../../LAW-0242/dark/README.md) expanding constraint and source equation are

    (1+Y)h²+hV=r+Y²/4,    V′=F−Y−3hV,   F′=hU,   h′=Y/2−2h².

Use T as the independent variable and evolve p₁=Y−F and V. This removes the large forced offset from the numerical subtraction. In the slow regions on either side use the leading adiabatic offset

    p₀=−F″−3hF′ ≈ −r(U+A dU/dT)−F U/2,
    V₀≈√r (U + A dp₀/dT).

Here one evaluates h′ on Y≈F and h²≈r. Use local polynomial differentiation over ±.5 GeV away from the crossover. Initialize at 170 GeV with (p₀,V₀), and remove the adiabatic vector evaluated at 140 GeV. The slowly varying particular solution is approximate. Higher adiabatic orders and unresolved incoming oscillations are not fixed. Simply imposing V=0 generates a spurious pulse when F is already moving. The conversion to a cold component follows the parent's small-oscillation projection

    ρ_c,0 ≈ C₀ [(p₁−p₀)²+(V−V₀)²/(1+Y)] s_today / [4√(1+Y) s(T)].

Use T_today=.0002348 eV and g_s,today=3.91. This assumes entropy conservation, survival and no significant later excitation or dilution. The baryon density comes from [Planck's base ΛCDM analysis](https://arxiv.org/abs/1807.06209). The target ratio is .1200/.02237≈5.36433. The earlier rectangle 5.18747–5.54599 uses marginal two-standard-deviation extremes with no joint confidence interpretation.

| Mass (meV) | Primary ratio | At 145 GeV | Start at 168 | Start at rest | Use direct derivative |
|---:|---:|---:|---:|---:|---:|
| 3.82804 | 22.9253 | 22.6042 | 22.9251 | 26.0852 | 24.8430 |
| 4.36633 | 13.2814 | 13.4631 | 13.3011 | 16.8641 | 14.6894 |
| 20 | .002096 | .002098 | .002097 | .004698 | .003340 |

All three fail in the primary and alternative calculations. The 10% precision criterion fails at 4.366 and 20 meV. The numerical convergence criterion passes. The [backward calculation](dual.log) independently propagates a homogeneous adjoint on the prescribed background h=√r and integrates the forcing by quadrature. For a′=b, b′=3hb−a, the derivative of a p₁+bV is −a h U. Propagate two terminal unit vectors backward, include the initial and terminal offsets with separate symmetric differences, and compare to forward evolution with the same prescribed background. Ratios agree within .1%. This is an independent evaluator of the linear control using the same plasma reconstruction.

## Fitting and testing the new mass

[Root search](fit.py) on 4–8 meV gives a crossing at 5.43157 meV. There is no claim of a unique solution across all masses. The central projection varies from 5.343 at 142 GeV to 5.375 at 145 GeV. Crossings for the earlier lower and upper ratio targets are 5.471 and 5.392 meV. Replacing G by the direct derivative, shifting C by its printed uncertainty in both directions or Gaussian smoothing G at .1 and .25 GeV gives central crossings spanning 5.362–5.538 meV. These are sensitivity ranges, not confidence intervals.

A more targeted [attack](rival.py) perturbs physical pressure by a compact function φ on 154.5–164.5 GeV, with δρ=Tφ′−φ, δΘ=Tφ′−4φ, δs=φ′ and δC_V=Tφ″. The envelope is (1−u²)⁶ on |u|<1 with u=(T−159.5)/5. Multiply by a cosine or sine at the local phase rate m/|H A| in temperature units. Both signs agree exactly on the external equilibrium curves and the incoming state. At the primary fitted mass, the cosine pair gives 5.54239 and 5.18924. At 20 meV the two phase choices and signs span .001347–.003193. The perturbations themselves use at most half a printed pointwise error scale in each of five thermodynamic variables on the dense grid. That constraint applies to displacements from our reconstructed baseline, which already differs from the original table. It does not establish simultaneous compatibility with a correlated lattice calculation. The unknown covariance and any earlier free mode could dominate the quoted precision.

## A separation scan for the thermal branch

Test the universal Yukawa term −G m₁m₂ exp(−d/λ)/(3d) with a modulated source and an identical-composition detection mass, scanning from about 50 μm to several hundred μm with a long-distance control. The conditional fit predicts λ=36.33 μm and α=1/3. [Lee et al. Fig. 5](https://arxiv.org/pdf/2002.11761#page=4) gives an order-unity two-sigma absolute strength scale near this range and a unit-strength 95% boundary at 38.6 μm. This is a factor of several in strength from α=1/3. The unit-strength range limit cannot be used directly for α=1/3.

The test here reconstructs the [historical 95-run data and geometry](../../LAW-0238/range/README.md) with three independent fitted harmonic gains and diagonal torque errors. At the fitted thermal mass Δχ²=−2.447 versus Newton, changing by less than .006 under common ±1 μm shifts. No discovery follows. In the [local design estimate](sensitivity.py), whiten the α and ln λ derivatives at the candidate and project off the three gain columns. The squared norms give Fisher information 7.294 and 9.699, respectively. Profiling α by projection drops the latter to .1247. At fixed α this is a local width of 11.67 μm. The predicted signal projected off the best Newton template is .903 in noise units. A nominal signal-to-noise target of five needs 5.53 times lower errors or about 31 independent repeats with purely statistical improvement. The older validation found underestimated errors in the simplified fit. These are optimistic conditional design factors. A better near-gap torque experiment can test this branch without waiting for a phonon line. If a line is available, the same mass predicts 1.31335 THz with a nominal .657 MHz width at fractional width 5×10⁻⁷.

This test imports thermal calibration, Jordan metric time, cosmological volume and physical gap metrology. No order-only duration or distance has been derived. A fundamental metric with the same record statistics remains possible.

Run `bash replay.sh` or `bash replay.sh --skip-lean` in the parent environment. Six [Lean implications](Heat.lean) and [Z3](checks.py) verify the reduced identities and algebraic controls. The crossover, mass fit, grid checks, torque response and precision estimates are numerical. The historical torque data and code are copied from LAW-0242. The [checksums](freeze.sha256) fix the primary input and design before our scores.
