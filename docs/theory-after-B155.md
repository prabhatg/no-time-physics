# Theory after B155

The T410 oblique train resolved polarization omitted by the single-component rule, with a maximum rival residual of +0.0850220 in fractional frequency. T411 retained a null co-propagating channel. The registered resolved-polarization branch therefore compares AB and BA order using both timing and directional screen marks.

The same two calibrated quadrupole pulses now arrive in different orders, with both individual strengths and durations held fixed. The rival sorts pulses by angle before transporting the probe. It agrees on a lone pulse and on already sorted sequences. A reversed-order pair tests the missing commutator.

### T413 · Counterpropagating transverse clock beams resolve ordered kicks

7/7 returned readings met the candidate bound of 2e-08 fractional frequency. The rival met 3/7. All 7 issued cases are recorded, with 0 missed and 0 exhausted. Largest absolute candidate error 8.004708e-14. Maximum refinement change 1.190936e-12. In **three pulses** the rival predicted -0.687642708, the instrument read -0.582280659, and their signed difference was -0.10536205 fractional frequency. Greatest absolute reading: -0.58228066 fractional frequency in three pulses. The designated rival fails its frozen held-out bound. [Experiment](../experiments/T413/result.md)

### T414 · Clock desynchronization on a common outgoing inertial gate

7/7 returned readings met the candidate bound of 2e-08 proper time units. The rival met 3/7. All 7 issued cases are recorded, with 0 missed and 0 exhausted. Largest absolute candidate error 3.28626e-14. Maximum refinement change 4.720668e-13. In **three pulses** the rival predicted -0.265797611, the instrument read -0.191650518, and their signed difference was -0.0741470931 proper time units. Greatest absolute reading: -0.19165052 proper time units in three pulses. The designated rival fails its frozen held-out bound. [Experiment](../experiments/T414/result.md)

### G475 · Two-polarization sequences and the signed area of a detector patch

7/7 returned readings met the candidate bound of 2e-08 screen area units. The rival met 3/7. All 7 issued cases are recorded, with 0 missed and 0 exhausted. Largest absolute candidate error 4.996004e-14. Maximum refinement change 7.471801e-13. In **balanced** the rival predicted -0.0626598111, the instrument read -0.172844113, and their signed difference was +0.110184302 screen area units. Greatest absolute reading: -0.17284411 screen area units in balanced. The designated rival fails its frozen held-out bound. [Experiment](../experiments/G475/result.md)

### G476 · Antisymmetric screen response resolves pulse order

7/7 returned readings met the candidate bound of 2e-08 screen length units. The rival met 3/7. All 7 issued cases are recorded, with 0 missed and 0 exhausted. Largest absolute candidate error 2.683964e-14. Maximum refinement change 4.009848e-13. In **three pulses** the rival predicted 0.0605704519, the instrument read -0.0654899042, and their signed difference was +0.126060356 screen length units. Greatest absolute reading: -0.066365153 screen length units in balanced. The designated rival fails its frozen held-out bound. [Experiment](../experiments/G476/result.md)

### G477 · Post-wave propagation preserves the signed ordered-pattern wake

7/7 returned readings met the candidate bound of 2e-08 screen length units. The rival met 3/7. All 7 issued cases are recorded, with 0 missed and 0 exhausted. Largest absolute candidate error 3.952394e-14. Maximum refinement change 5.889733e-13. In **balanced** the rival predicted 0.148971996, the instrument read 0.262092078, and their signed difference was -0.113120082 screen length units. Greatest absolute reading: +0.28787623 screen length units in cross pair. The designated rival fails its frozen held-out bound. [Experiment](../experiments/G477/result.md)

## Candidate theory after B155

The ordered transverse propagator is required for order-sensitive clock or screen readouts. An oriented area may be insensitive to reversal even when a marked cross-projection changes. The pulse geometry and the synchronization of the final gate remain supplied.

**Derived in the model.** Forecast by diagonalizing each tidal block and composing sine, cosine and hyperbolic transfer matrices. The evaluator independently integrates the Cartesian geodesics and longitudinal normalization with RK4, at 96 and 192 steps per block. In the outgoing frame γ=1+|X′|²/2, Uᶻ=γ−1. The analytic exit t uses the boundary term X·X′/2. Δu equals the marker's proper time during the wave.

**Assumed or calibrated.** The prescribed 3+1 vacuum plane wave has metric ds²=−2du dv+dx²+dy²+(XᵀHX)du², with null affine coordinate u, fixed piecewise-constant symmetric trace-free H, flat regions before and after and signature −+++. The synchronous initial frame sets du/dτ=1. In the outgoing Minkowski frame t=v+u/2, z=v−u/2. Calibration supplies a null-coordinate duration, transverse length, a differential acceleration and a train frequency. The equations X″=HX, geodesic normalization, c=1, prescribed polarization and lab-frame simultaneity enter explicitly. A gravitational source and the value of G are absent; the trace-free profile is imposed vacuum curvature. Wave generation, a dynamical ruler, quantum clock Hamiltonian and ℏ are absent. The clocks implement ideal frequency standards. The screen reads positions at fixed u, a supplied null-registration convention. Auxiliary state columns belong to the evaluator; the clock sees only pulse counts or its own elapsed phase and registered gates.

**Falsification.** In these fixtures a measured reading above its frozen absolute error threshold overturns that instrument forecast. A physical implementation would also require independent clock, stress and length noise budgets. Independent GR benchmarks: P.-M. Zhang et al., [The Memory Effect for Plane Gravitational Waves](https://arxiv.org/abs/1704.05997).

**Next comparison.** If reversing the polarization order changes a clock, compare directional and volume-only transport in an independently prescribed anisotropic universe. Otherwise select an aligned control and map the unresolved sensitivity.

[Trace the results to protocols, scores and original archives](B155.md) · [Previous theory checkpoint](theory-after-B154.md)
