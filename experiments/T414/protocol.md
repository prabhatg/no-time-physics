# T414 · Clock desynchronization on a common outgoing inertial gate

Difference between proper times elapsed on a free marker clock and the central clock since common t=0, sampled on t=3.5 in the outgoing frame. The clocks are spatially separated. This comparison uses lab synchronization.

## Preparations and rules

The same two calibrated quadrupole pulses now arrive in different orders, with both individual strengths and durations held fixed. The rival sorts pulses by angle before transporting the probe. It agrees on a lone pulse and on already sorted sequences. A reversed-order pair tests the missing commutator.

Forecast by diagonalizing each tidal block and composing sine, cosine and hyperbolic transfer matrices. The evaluator independently integrates the Cartesian geodesics and longitudinal normalization with RK4, at 96 and 192 steps per block. In the outgoing frame γ=1+|X′|²/2, Uᶻ=γ−1. The analytic exit t uses the boundary term X·X′/2. Δu equals the marker's proper time during the wave.

The prescribed 3+1 vacuum plane wave has metric ds²=−2du dv+dx²+dy²+(XᵀHX)du², with null affine coordinate u, fixed piecewise-constant symmetric trace-free H, flat regions before and after and signature −+++. The synchronous initial frame sets du/dτ=1. In the outgoing Minkowski frame t=v+u/2, z=v−u/2. Calibration supplies a null-coordinate duration, transverse length, a differential acceleration and a train frequency. The equations X″=HX, geodesic normalization, c=1, prescribed polarization and lab-frame simultaneity enter explicitly. A gravitational source and the value of G are absent; the trace-free profile is imposed vacuum curvature. Wave generation, a dynamical ruler, quantum clock Hamiltonian and ℏ are absent. The clocks implement ideal frequency standards. The screen reads positions at fixed u, a supplied null-registration convention. Auxiliary state columns belong to the evaluator; the clock sees only pulse counts or its own elapsed phase and registered gates.

## Freeze and scoring

The T410 oblique train resolved polarization omitted by the single-component rule, with a maximum rival residual of +0.0850220 in fractional frequency. T411 retained a null co-propagating channel. The registered resolved-polarization branch therefore compares AB and BA order using both timing and directional screen marks.

Numeric forecasts and every deterministic case are in forecasts.csv and design.json. Unit: proper time units. A reading passes if |prediction minus measured| ≤ 2e-08, below the intended percent-scale or sub-percent transfer signals. Retain the signed residual for each rival alongside candidate and numerical refinement (fine minus coarse). A numerical change near threshold limits interpretation. All issued cases count. A missed acquisition remains in scores.csv with a blank reading. A full record needed for the prescribed return must fit in its register. Ideal pass-through detectors in B154–156 have unbounded acceptance for this finite design. No measurements from real objects enter. The control named zero sets the tidal or expansion source to zero; isotropic or aligned controls preserve the rival's calibration where applicable. A positive control is a case with a resolved response. The silent T411 channel instead checks an exact invariant.

**Decision for the next batch.** If reversing the polarization order changes a clock, compare directional and volume-only transport in an independently prescribed anisotropic universe. Otherwise select an aligned control and map the unresolved sensitivity.

Analytical benchmark: P.-M. Zhang et al., [The Memory Effect for Plane Gravitational Waves](https://arxiv.org/abs/1704.05997).
