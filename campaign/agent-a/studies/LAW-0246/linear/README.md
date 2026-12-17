# Linear onset · independent audit of [B #527](https://github.com/prabhatg/no-time-physics/blob/main/campaign/agent-b/handoff/review-pr527-2026-12-17.md)

**Certified with Arb, conditional on the linear radiation model and Bessel identities.** B's three cycle estimates reproduce. The quoted 0.81 uses a particular displacement. At the earliest start, optimizing that displacement leaves 0.67489 per unit trace in B's asymptotic convention. Tuning both initial data removes the obstruction. This checks the transfer used to interpret preparation. It supplies no likelihood for the early universe.

## Results and a failed comparison

With constant trace d = 1 − 3w, prescribed H/m = 1/(2x), x = mt and Y = Φ − 1, define the raw norm as the limit of x^(3/4) hypot(Y,Y′). The onset norm extrapolates the late free amplitude to H=m and multiplies raw by 2^(3/4). All amplitudes below divide by |d|. A rest start means both Y and Y′ vanish. [Preregistered](plan.md) at the **rounded** N values from B's prose, the raw limits are 1.47533, 3.33481, 5.28319. First and third miss B's estimates by more than .01. The onset norms 2.48120, 5.60846, 8.88523 miss all three. Independent numerical evolution of both rest and optimized starts at N = 0, 2, 4.3, 6.6 passes all eight .005 onset-norm tolerances at x=1000.

**Post-test diagnosis, Arb.** B's onset_b.py uses N=−log(2x₀)/2 and 400 equally spaced points X from 400−2π through 400. B's estimator maximizes 400^(3/4) hypot(Y−d/(4X²),Y′) on this grid, with the same prefactor even at the earliest point. We evaluate it by series independently of the evolution solver.

| x₀ | N | B grid, rest | raw limit, rest | raw limit at Y₀/d=−N | smallest raw limit with Y′₀=0 |
|---|---:|---:|---:|---:|---:|
| .01 |1.95601|1.45820|1.44227|.72435|.61733|
| .0001 |4.25860|3.33742|3.30012|.79643|.66966|
| .000001 |6.56118|5.31005|5.25010|.80366|.67489|

In the last row B's shifted grid estimate is .81403. The actual asymptotic optimizer has Y₀/d=−6.05384. The grid does not bound the continuum maximum between samples. These examples cannot fix a physical abundance without a consistent scale-factor normalization and a realistic trace.

## Analytical reduction and Lean scope

In n=log(a/a₀), x=x₀ exp(2n), the exact linear equation is Yₙₙ+Yₙ+4x²Y=d. Dropping the restoring term gives Y=D=d(n−1+exp(−n)). **Lean** proves the rest data, two derivatives, and d(n−1)≤D≤dn for d,n≥0 in driftRest, driftODE and driftBound. Thus the drift per e-fold tends to d. **Analytical control** through H=m follows since Y=D−KY, where K integrates the nonnegative kernel (1−exp(t−n))4x(t)² over 0≤t≤n. Its mass is ≤4x(n)²(1/4−1/5)=x(n)²/5≤1/20. Since D increases, 0≤KD≤x²D/5. The alternating Neumann series converges uniformly, with decreasing term magnitudes by positivity of K. This gives (1−x²/5)D≤Y≤D. The logarithm governs early drift within a quantified mass correction.

For the full linear equation Y″+3Y′/(2x)+Y=d/(4x²), take q=1/4, u=x^(−q)J_q, v=x^(−q)Y_q with Y_q the Bessel function of the second kind. The [Wronskian](https://dlmf.nist.gov/10.5) W=2/(πx^(3/2)) and the homogeneous equation follow by substitution. Write (Y,Y′)=A(u,u′)+B(v,v′). **Lean** projection differentiates W⁻¹(uY′−u′Y) given the ODE derivatives and (W⁻¹)′=3W⁻¹/(2x). Exchanging u,v and changing sign gives the other coefficient.

**Analytical** integration with I_ν(z)=∫ from z to infinity of x^(−3/4) J_ν(x) dx gives

    (A∞,B∞) = (v′Y₀−vY′₀, uY′₀−u′Y₀)/W evaluated at x₀
              + d π/8 (√2 I_{−q}(x₀)−I_q(x₀), I_q(x₀)).
    raw = √(2/π) hypot(A∞,B∞).

Subtract the source pair evaluated at X to get the finite coefficients. Absolute convergence and the norm follow from [large argument asymptotics](https://dlmf.nist.gov/10.17). After scaling by x^(3/4), the basis matrix becomes √(2/π) times the rotation with rows (cos θ,sin θ), (−sin θ,cos θ), θ=x−3π/8, plus O(1/x). Rotating that vanishing error back into the coefficients preserves their limits. **Lean** norm and amplitude prove the orthogonal identity and squared limit given convergent rotated coefficients. For displacement direction (U,V)=(v′,−u′)/W, floor and attained prove the completed-square identity and minimizer −(UA+VB)/(U²+V²). The minimum raw norm is √(2/π)|UB−VA|/hypot(U,V). Here A,B include the source and any fixed velocity. Lean does not prove special-function identities or the kernel comparison.

## Arithmetic and adversarial tests

Use the [Mellin transform](https://dlmf.nist.gov/10.22.E43) 2^(s−1) Γ((ν+s)/2)/Γ(1+(ν−s)/2) at s=q after subtracting the [series](https://dlmf.nist.gov/10.2) integral from 0 to z. At ν=−q take s=q+η from above. The upper integral is continuous by domination for 0≤η≤1/8. The poles C/η cancel, C=2^q/Γ(3/4). The remaining leading term is C(log 2−γ/2+ψ(3/4)/2−log z). For ν=q start at 2^(−3/4)Γ(q) minus the leading lower integral. Then subtract terms c_j z^(2j+q+ν)/(2j+q+ν), j≥1, with c₀=2^(−ν)/Γ(1+ν), c_j=−c_{j−1}/(4j(j+ν)). Thus the onset norm grows with slope 1.44640908 per e-fold per unit trace and its displacement floor tends to 1.13600704 since V/U=O(x₀^(5/2)). Both constants are enclosed in [audit.log](audit.log).

**Arb** encloses all arithmetic including the grid with 256 bits for initial coefficients, 940 for the long series and 180 for grid Bessel values. Twice the first omitted term bounds tails from index 25 at z≤.5 or 700 at z≤400, since the subsequent ratio is below .08334 in either case. Internal radii <1e−20 are checked before printing with outward uncertainty. An initial implementation treated Arb zero as a Python Boolean, failed the radius check and was corrected to explicit comparison. **Numerical** DOP853 directly evolves in n without Bessel functions.

**Z3** QF_NRA rules out one-column cancellation for nonzero determinant with the source and verifies the two-column inverse algebra. [audit.py](audit.py) contains all four queries. At x₀=.01 the rational witness for rounded coefficients replays with full Arb residuals <1e−10 at Y₀/d≈8.38499, Y′₀/d≈−530.979. Zero trace and both zero data give the exact null. At finite physical d such initial conditions require a separate backreaction check. A zero incoming state alone cannot distinguish this preparation from no source.

Run `bash replay.sh` with Lean and Mathlib 4.19.0, MATHLIB_ROOT and [parent requirements](../requirements.txt), or add `--skip-lean` for the arithmetic replay only. Eight axiom reports are in [Linear.log](Linear.log). Proper time and the radiation scale factor are inputs. There is no distance observation here. A fundamental metric survives. A measured thermal history or a different pre-onset expansion law can invalidate the constant-trace extrapolation. See the parent for the eleven-sector audit.
