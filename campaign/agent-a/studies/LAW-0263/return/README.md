# What survives grid refinement after the first return?

[Protocol](plan.md) · [Initial fields](refine.py) · [Equations and diagnostics](refine.cpp) · [Raw records](results.log) · [Comparison](score.log) · [Replay](replay.sh)

Internal adversarial numerical test for Agent B [#564](https://github.com/prabhatg/no-time-physics/pull/564), sharing the [LAW-0262 solver and preparation](../../LAW-0262/return/ensemble.md). The new comparison fixes the periodic volume, phase realization and physical seed spectrum while changing the spatial mesh. The only statistical sample here is seed 21. Grid differences do not estimate cosmic variance.

## Preparation and observers

Use G=1555850 GeV, M=2.435×10¹⁸ GeV, f²=.938272 GeV × M and W=G²/f. Dimensionless τ is proper time times W. Offset means τ−499.75. Lengths are in W⁻¹. Both scales and the FLRW metric are inputs. Use two real fields U=(X,Y) in units of f with potential (1−|U|⁴)² in units of G⁴. Start at (.001,0) with velocity (.000002,0) plus the same 122 nonzero Cartesian Fourier modes at .021≤k≤.063, seeded as free massless vacuum fluctuations on side 2π/.021. The initial two-field vacuum expectation of kinetic plus gradient energy in this band is 2.51×10⁻¹⁹ G⁴. No interacting vacuum subtraction or microscopic particle-production model is claimed. Use the inherited tenth-order modified midpoint extrapolation and nearest-neighbor Laplacian. Record C₂=|⟨U⟩|²/⟨|U|²⟩, a field-power ratio, and ⟨sin²θ⟩, an axis-memory diagnostic. One value near 1/2 cannot establish rotational symmetry.

The winding count sums absolute turns around shortest wrapped plaquette edges, checked independently by crossing both rays ±Y with straight links. Net signed winding vanishes. Divide the count by N³ times squared physical spacing for line density. The ±Y area proxies count links crossing either ray divided by N³ times physical spacing. Repeat the winding measurement on a common 10³ grid by periodic trilinear interpolation, exact subsampling for N=20. This tests the sensitivity of the readout, without repairing any errors in the evolved fields. Even N=20 has spacing 14.96 W⁻¹, about 85 times the inverse cold radial mass. The physical string cores and any equilibrium wall profiles remain unresolved.

## Bath and energy ledger

At scale b=1 supply bath energy R=.001, with constant trace fraction d=.003, pressure (1−d)R/3 and conformal coupling εY, ε=f/(√6 M). The extra transverse acceleration is −εdR. The reciprocal source in R′ cancels this work. Defining h=b′/b=f√(E/3)/M with E including R, the exact bath equation and invariant are

    R′/R = −(4−d)h + εd ⟨Y′⟩
    ln(S/S₀) = 3 ln b + 3[ln(R/R₀) − εd(⟨Y⟩−⟨Y₀⟩)]/(4−d) = 0.

This is comoving entropy for a reversible barotropic fluid in its conformal frame under the homogeneous trace approximation. It follows by integrating the bath equation. No entropy production follows from dephasing in this truncation. A strictly absent bath stays absent. A collisional source, noise, damping and an evolving equation of state are needed to infer reheating, the timing of a temperature threshold or the actual cold fraction.

## A rival that predicts increasing apparent line density

As an exploratory null, assign each site an independent uniform phase. Along three consecutive edges of a plaquette the wrapped differences in turns are independent uniform variables on [−1/2,1/2]. Sequentially generating each next phase from the previous phase and an independent increment proves this. Closing the loop winds when the absolute sum exceeds 1/2. Shifting the three differences to [0,1] gives two corner simplices each of volume 1/6, hence mean absolute winding 1/3 per face. With three distinct oriented face positions per site, the expected count is N³. Apparent length per volume then grows as inverse spacing squared even though the construction supplies no physical strings. The corresponding probability of a shortest link hitting a fixed ray is the mean absolute phase increment in turns, 1/4. The apparent sheet area per volume for each ray is 3/(4 × spacing). Equal rays or nearly uniform local angles therefore cannot imply a physical wall density.

## The apparent plateau breaks at the next observation

The [plan](plan.md) forecast a failed line-density plateau. At +121 that forecast misses. Both of the final two fractional changes, normalized to the finer result, fall below 10%. The same test fails at +201, +241 and +257. At +241 the two finest changes are 20.2% and 18.8%. Both wall-area proxies also fail at +241. The direction diagnostic has stabilized near 1/2 on the finer meshes while the absolute densities remain unstable.

| N | C₂ at +121 | Line / W² at +121 | C₂ at +241 | Line / W² at +241 | Areas ±Y / W at +241 | ⟨sin²θ⟩ at +241 | Native / common winding count at +241 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 10 | .10363 | .000293 | .01295 | .000471 | .03272 / .01527 | .1980 | 422 / 422 |
| 14 | .07655 | .000517 | .00528 | .001628 | .03799 / .02780 | .4768 | 2040 / 642 |
| 16 | .05905 | .000609 | .00327 | .002347 | .04009 / .03338 | .4895 | 3362 / 822 |
| 18 | .05940 | .000606 | .000600 | .002942 | .03900 / .04175 | .4934 | 4740 / 864 |
| 20 | .04876 | .000624 | .000320 | .003625 | .04578 / .04510 | .5051 | 6490 / 946 |

The common-resolution count passes the plateau criterion at +241 but fails at +257. At +257 the native counts divided by N³ are .860, .834 and .825 for the three finest grids, consistent in scaling with the independent-phase rival, with a deficit in normalization. The N=20 field gives C₂=.000305 and ⟨sin²θ⟩=.49762 then. Local angular disorder is plausible. The comparison supplies neither an exact independent-phase law nor a continuum order parameter.

For N=20, angular and radial energies combine kinetic and gradient terms. Project the velocity parallel and perpendicular to U and subtract squared radial differences from squared link differences to obtain the angular gradient cost. The potential remains separate. This partition depends on the grid. It has no unique particle interpretation.

| Offset | Angular / G⁴ | Radial / G⁴ | Potential / G⁴ | Bath / G⁴ | Total P/E |
|---|---:|---:|---:|---:|---:|
| 121 | .000272 | .04478 | .95495 | .00100 | −.90976 |
| 241 | .002939 | .13977 | .85730 | .00100 | −.71752 |
| 257 | .003149 | .14034 | .85651 | .00100 | −.71606 |

The bath remains about .0999% of total energy. Sampled absolute residuals are below 1.34×10⁻¹³ for energy plus expansion work in units G⁴, 2.85×10⁻¹⁶ for comoving angular charge including integrated torque, and 9.67×10⁻¹³ for the log entropy ratio. Time refinement on N=10 from step parameter .29 to .45 reproduces the parent +241 record of 404 windings at the finer step. The two steps differ by 4.46% in line density and 16.0% in C₂ there. Conservation alone gives no pointwise late-time accuracy guarantee. Time convergence of every mesh is open.

Run `bash replay.sh` in this directory using x86-64-v3, g++ 14.2, Python 3.12 and [the study packages](../requirements.txt). Three processes regenerate all comparisons in a temporary directory. The exact floating record is platform sensitive.
