# Phase information missing from the realized joint spectrum

**Primary test passed. The equal-energy extension failed its large-response test.** A separate local obstruction survives exact energy matching. These concern a deterministic forecast for a fixed finite realization. An ensemble calculation integrating over phases remains viable.

## Preparation and observable

Reuse [LAW-0256](../../LAW-0256/audit.md)'s frozen-background plane, including its initial mode functions, scalar normalization and C++ solvers. For the launch at mean field 0.1 write the departures as q and v in y and p = dy/dz. Mode 0 keeps both departures, mode 1 reverses both, and mode 2 translates both by half a box. All three hold the means, each modal power and every complex cross-product yₖ pₖ* fixed. Consequently the entire spatial covariance function of both fields and their linear derivatives agrees. Nonlinear one-point histograms and full joint probability distributions at pairs of points need not agree. A translation cancels from T = q₁₀ q₀₁ q₁₁* while reversal negates it. The normalized real and imaginary parts in table.log would distinguish these rivals. No general sufficiency theorem for T follows. The centered Gaussian preparation itself is invariant in law under reversal. Paired runs count as two underlying seed draws in total.

Distances and durations use supplied metric coordinates in units of 1/mI, mI = 10.7819495619 GeV. Neither is inferred from order counts or records. A metric twin remains possible. With energies scaled by (1500 GeV)⁴, define

- U = (1−y⁴)², K = 16p², D = 16|∇y|², ρ = U+K+D, P = K−U−D/3.
- p′ = Δy + f − gp, f = y³(1−y⁴)/4, g = 3H/mI + γy⁶, γ = mI²/(64π v₀²), v₀ = 1180484.28888 GeV.

The wavevectors are integer multiples of .01 through norm .04. Integrate the periodic 48² launch to z = 200 with the DOP853 tableau and a field-dependent step cap. Fourier interpolate both coordinates to the indicated meshes and continue with fourth-order splitting at step .125. Every 20 units from 300 through 1100, form w as the ratio of averaged P and ρ using spatial means and a triangular 100-unit window sampled every .5. The first endpoint with w > −1/3 diagnoses a pressure criterion only. The background does not evolve self-consistently.

## Numerical outcomes

| Seed | Mesh | First original → reversed | w original → reversed at 820 |
|---|---|---|---|
| 274 | 144² | 900 → 820 | −.78876 → −.30911 |
| 274 | 216² | 900 → 820 | −.78810 → −.28411 |
| 275 | 144² | 840 → 800 | −.41136 → −.21402 |
| 275 | 216² | 840 → 800 | −.38833 → −.18225 |

The translated 274 control gives 900 at 144². Seed 274 meets both primary criteria. Seed 275 misses the 60-unit shift and meets the .20 contrast at 760 on both meshes. At 820 the 274 fine-mesh gap implies any common point forecast incurs at least .25199 absolute error on one member. This bound is conditional on the simulated values.

In table.log, diffE records the cubic and higher contribution to mean U at launch. Lower orders, kinetic and gradient means coincide. Pair differences are below 8×10⁻²⁰ numerically. Drift from the respective refined-grid starting energy stays below 5×10⁻⁵. At 1100, 67–75% of velocity power has at least one component at or above half Nyquist. The late tail, mesh dependence of final w, common coarse launch and absence of a temporal refinement preclude a continuum claim. The N column of path.log and balanced.log tracks the averaged eighth moment of y.

## Post-primary stress and interval result

After the primary scoring, rotate all positive representatives of seed 274 by α and conjugates by −α, then compare the rotated and reversed preparations. The shared rotation preserves the full spectral matrix. At Y = 0.1 their potential difference is

Δ〈U〉 = 2〈−.79944 q³ + .056 q⁵ + .8 q⁷〉,

since the linear term averages to zero. All relevant products have maximum axial harmonic ≤32, so the periodic 48² quadrature integrates their means exactly. With the rounded binary launch coefficients treated as inputs, Arb at 128 and 192 bits gives opposite signs (about ±6.43×10⁻³⁰) at 1.7449174386081694 ± 10⁻¹⁰. Continuity gives an exactly matched solution inside. This condition selects phases and changes the sampling law. At the numerical central angle both 144² runs cross at 880 and the largest contrast .007358 falls short of .10. There is no enclosure of those trajectories at the exact root.

After that failure, test the initial derivative only. For Θ = ρ−3P, periodic integration by parts gives

〈Θ′〉 = 〈−192pf −128pΔy +64gp²〉, 〈ρ′〉 = −32〈gp²〉.

In the rotated-minus-reversed difference, the Laplacian term and constant drag contribution cancel by spectral equality. For both 〈Θ′〉 and −3〈P′〉, bound the difference of means of −48p(y³−y⁷)+cγy⁶p² with c spanning [64,96]. Expand in q and v, cancel even terms and use vanishing linear means before interval summation. Over the enlarged angular bracket ±1.01×10⁻¹⁰, p₀ = .00353545 ± 10⁻⁷ and γ in [0,5×10⁻¹³], both differences lie strictly between 3.58 and 3.62 times 10⁻²². This tiny conditional obstruction to identical pressure evolution at matched initial energy gives no lower bound on the shift of the late crossing. No empirical likelihood or detector sensitivity follows.

## Replay

Run `bash replay.sh` with Lean 4.19 and MATHLIB_ROOT, or `bash replay.sh --skip-lean`. GNU C++, NumPy, SciPy, python-flint and z3-solver are required. The three SHA lists bind the primary plan and subsequent tests to their inputs. The script rebuilds and compares logs in a temporary directory. Lean checks ten algebraic statements after the analytic reductions. Z3 checks four contradictions and two witnesses. Arb in balance.py and slope.py bounds analytic initial-data expressions. The intervals in check.py only audit margins in rounded solver output. No PDE error bound is claimed.
