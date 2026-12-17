# Can a single calibration survive the plasma response?

[Review #537](https://github.com/prabhatg/no-time-physics/pull/537) · [Previous fit](../../LAW-0250/scale/README.md) · [Frozen plan](plan.md) · [Numerical endpoints](waves.log) · [Checks](check.log)

**The central calibration relies on destructive interference.** At the previously fitted H_inf/m = .0623193, the rolling and thermal terms separately exceed the target. Dropping their cross term changes the central ratio from 1.000 to 8.326. A coherent plasma deformation can bring the full ratio to 6.33. A common additive adjustment to the outgoing wave fails even when both its components are arbitrary, under the finite and conditional test below.

## Numerical results

All ratios use the prior cold energy per entropy target .4374643 eV. Each row uses the same 161 values of u = H_inf/m from .050 to .066 by .0001 and the prior fitted point. Brackets count sampled sign reversals of C−1 on the regular grid. They give no guarantee about other roots.

| Pressure | Brackets | Within 1% | Decisions reversed if cross omitted | C at old fit | Roll | Thermal | Cross |
|---|---:|---:|---:|---:|---:|---:|---:|
| Central | 3 | 2 | 37 | .999987 | 4.89734 | 3.42853 | −7.32588 |
| Plus | 4 | 1 | 27 | 1.02204 | 4.97898 | 10.33298 | −14.28992 |
| Minus | 1 | 0 | 1 | 6.33016 | 4.81432 | 1.87833 | −.36249 |
| Wide | 3 | 1 | 38 | 1.55770 | 4.89426 | 2.23158 | −5.56815 |

Each bracket persists on step halving. The central lower ends .0512, .0593 and .0623 become .0575, .0600, .0623 and .0634 for plus, .0512 alone for minus, and .0512, .0588, .0620 for wide. For u below .055 the thermal quadratic term exceeds the rolling one by over 123 times centrally and over 40 times even in the least favorable curve. Across the grid the smallest worst absolute error |C−1| is .34857 for the first three curves and .35454 across all four, both at .0510. This is a sensitivity test on a finite sample. A separate refit can still work on each curve. The pressure choices are synthetic stress cases without a covariance likelihood. The dark abundance already entered the calibration.

## Joint integration and signed sources

[Solver](tilt.cpp) · [Endpoint and grid](run.py) · [Pressure](flow.py) · [Electroweak reconstruction](heat.py)

With proper time x = m t_J, m = 5 meV, M = 2.435 × 10¹⁸ GeV and densities divided by 3 M² m², use q = φ/(2M), l = q′, U = u²(1−q²)², K = 2l²/3, g = √6 u q²/(2π), b the bath density and F the bath trace. Integrate log q and the following system to x=3400.

- l′ = 3u² q(1−q²)−(3h+g)l and b′ = 2gK−h(4b−F).
- Y = Yᵣ+Yₜ, V = Y′. Use the positive root of (1+Y)h²+hV = U+K+b+Y²/4 and N′ = h.
- The operator d²/dx² + 3h d/dx + 1 acts on Yᵣ and Yₜ with sources 4U−2K and F respectively. Both use the **same evolving h**. This split partitions the response along a jointly determined solution. Removing a source dynamically would also change h.
- Initially q=10⁻¹⁶, l=uq(√21−3)/2, Yᵣ=4u², with zero bath, N, Yₜ and curvature velocities. No resets. Duration uses metric proper time and length uses an assumed background metric. Neither emerges from counts here. Identical records still allow a fundamental metric.

Set X=(Yᵣ,Yᵣ′), W=(Yₜ−F,Yₜ′), (p,v)=X+W and S=3T/[4 target (4b−F)]. The inherited endpoint convention retains the full velocity. Evaluate C=S[p²+v²+3hpv−(p/2+3F/4)p²]. The two quadratics are S times the form a²+b²+3hab on each vector. The signed term is S[2 X·W+3h(X₁W₂+X₂W₁)]. The remaining cubic contribution is below 2×10⁻⁹ in absolute value at the four fitted-site checks. This endpoint diagnostic has no new late QCD propagation or perturbation calculation. It cannot establish a viable friction action.

The inherited pressure primitive ties heating and cooling to one curve. The [electroweak input](https://arxiv.org/abs/1508.07161) changes by ± the tabulated heat capacity error in the trace derivative. Above 170 GeV the [high temperature table](https://arxiv.org/abs/1803.01038) supplies gρ π²(1−3w±3δw)/30 with matched sign, blended with the electroweak continuation by a cubic over Δln T=.12. Wide doubles this width at zero shift. The low temperature construction stays fixed. These deformations do not span the full plasma uncertainty.

The independent fixed step DOP853 implementation takes its coefficients from SciPy. The pressure code, three tables and prior validation logs are copied from LAW-0250/scale. On 76 comparisons of steps .2 and .1, |ΔC|/(1+C) stays below 6.3×10⁻⁶. Thirteen comparisons to inherited adaptive scores stay below 6.9×10⁻⁶. This tests numerical convergence without bounding the ODE error rigorously.

## Conditional exclusion of a common wave correction

[Exploratory design after scoring](annulus.md) · [Lean proofs](Wave.lean) · [Axioms](Wave.log) · [Z3 and Arb](check.py)

At each u freeze h, F and S at the printed coarse endpoints of central and ±. Write Aᵢ=√S₀ (pᵢ,vᵢ) using the central normalization. Allow arbitrary Z common to the three and independent errors ‖eᵢ‖≤.01. The adjusted vectors Bᵢ=Aᵢ+Z+eᵢ correspond to physical coordinates Bᵢ/√S₀. Require adjusted |pᵢ|≤.001. The errors are allowances, without a claim that the solver lies within them.

1. Lean proves the linear split, quadratic identity, correction bound, radius bound and final scalar inequality. With |F|≤.001 and |h|≤1/3000 the combined tilt and cubic change the squared norm by at most .002 times itself. Sᵢ/S₀ lies between .999 and 1.001. Hence .9969 ‖Bᵢ‖² ≤ Cᵢ ≤ 1.0031 ‖Bᵢ‖². A 1% fit implies |‖Bᵢ‖−1|≤.007.
2. Choose the nearest of 512 unit directions a to the direction of B₀. Chord length is at most angular separation, so ‖B₀−a‖≤.007+π/512<.014. By the triangle inequality both side curves must satisfy |‖a+Aᵢ−A₀‖−1|≤.014+.020+.007=.041.
3. At 112 and 176 bits Arb verifies the endpoint bounds and shows that for every one of 82,944 grid and direction pairs, at least one side has residual greater than .043. Z3 separately checks three incompatibilities and two feasible algebraic controls. The geometric covering argument uses the ordinary Euclidean triangle inequality outside Lean.

Thus no such common correction fits all three on the printed grid. Distinct pressure dependent shifts, changed expansion or launch, unsampled u and other actions remain open. The three curves are rival descriptions of one plasma. Robustness across them is stronger than fitting the physical curve.

Run `bash replay.sh` with Lean 4.19, MATHLIB_ROOT set to a built Mathlib checkout, g++, Python, NumPy, SciPy, python-flint and z3-solver. `bash replay.sh --skip-lean` checks the saved axiom output and reruns the numerical and arithmetic tests.
