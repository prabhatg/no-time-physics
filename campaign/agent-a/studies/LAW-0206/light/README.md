# Light charge changes the gravity prediction

**Certified under the inherited free cuts.** The original .52601150 Planck-mass crossover applies to the five masses alone. Adding the light multiplets of [review #447](https://github.com/prabhatg/no-time-physics/pull/447) moves it to about .204 or .217 even with no change in soft G. This is a conditional model result. No physical charged spectrum or fine-structure constant has been inferred.

[Plan](plan.md) · [Exact algebra](guard.py) · [Lean](Charge.lean) · [Arb verifier](shear.py) · [Outward ticks](shear.log)

Use squared timelike mass t, spacelike Q=k², ℏ=c=1 and the [tower conventions](../../LAW-0204/spectral.md). The smooth four-metric and all units are supplied. For each equal-mass pair of complex scalars plus one Dirac at ξ=1/4 the vacuum and linear-curvature coefficients vanish. Write n for the number of these multiplets and j for the sum of squared charges. For β=√(1−4μ²/t) above threshold, zero below, the extra spectral densities simplify to

    T = n β³/6,       J = 2j β.

Thus n controls stress and j controls current. Eight unit charges have n=j=8. Taking one charged lepton, three up and three down colors gives n=7 and j=8/3. These are proposed degenerate multiplets with additional scalars. The actual fermion mass spectrum, neutral particles and weak gauge dynamics are absent. The unregulated magnetic logarithm rises from 75 to 75+j, while the magnitude of the shear logarithm rises from 25/2 to 25/2+n/6. The old ratio of six survives equal unit charges. Lean checks finite charge counts and the inequality. Z3 and exact rational identities preceded scoring.

## Two-wave shear

Let B=8 log(2)/3 and M=√(B/(2π)). The 1% shear minimax boundary at k and 2k allows a common free slope. It is the first p=.05 with p the integral of 12Q²T/[B(t+Q)(t+4Q)]. Compare the full tower plus light states against a common low-only retention t≤U, applied to stress and current alike. The latter excludes all five old cuts, whose lowest threshold is 2. This alternate control permits independent bare soft gravity and prices its fraction 1−∫T/B. It is separate from optimizing the hierarchy. A free slope for the paired diagnostic does not imply that the actual filtered action supplies that slope.

| n, j | Full k/M | U=1 k/M | U=1/2 k/M | Bare gravity fraction at U=1 |
|---|---|---|---|---|
| 8, 8 | .2037363741 | .2089668892 | .2118957464 | .27865248 |
| 7, 8/3 | .2170609449 | .2238359327 | .2274402135 | .36882092 |

Counting squared charges for stress would instead give .3282711796 for the full second case. The full comparison reuses the old exact alternating series through degree 40, bounding its tail by the next term at 4Q<.2. The new light integral with β=1 is 4Q log[4(U+Q)/(U+4Q)] times n/(6B), taking the bracket to 4 for infinite U. For every 0<μ≤10⁻²⁰ the error before multiplying by n/(6B) is below 4×10⁻¹⁸. Split at t=10⁻¹⁸. Below it the kernel is at most 3. Above it 1−β³≤6μ²/t≤6×10⁻²², and the kernel integrates to at most 4Q log 4. The same bound suffices on the filtered stress budget. Increasing k strictly increases the positive integrated kernel. Near zero the light correction is linear in Q only in the effectively massless band Q≫μ². At fixed positive μ the ultimate infrared law remains quadratic in Q.

## Positive photon or a subtraction pole?

**Certified alternate calibration.** For either step, set the bare electric term to zero and impose z(0)=1722 as a rounded input. Integrating J/t gives 4j(τ−tanh τ), where μ=√U/(2 cosh τ). The root lies between 1+1722/(4j) and that value minus 10⁻²⁰ by the exponential bound on 1−tanh τ. Both masses satisfy the preceding smallness condition. This equation is specific to the low-only filter.

The retained z(Q)=∫₀ᵁ J/(t+Q) is positive. At Q=.25 its value is 25.7510 or 8.5837 for U=1. Neither is within 1% of 1722. The verifier uses 2j log(1+4U) with error below 2j·5×10⁻¹⁸ by the same split. For discrete positive cuts the derivative of Qz between poles is positive. Its real interlacing zeros yield positive residues of 1/(Qz), including the massless pole. Positive quadratures approach the compact cut, leaving a positive large-Q propagator contact 1/∫J. Strict decay would require an additional kinetic term. The finite cut removes the asymptotic magnetic logarithm of the unfiltered tower.

**Analytical sign with a certified negative witness.** Restore the full cuts while subtracting to that same z(0). The omitted light tail subtracts ∫[U,∞) J(t)Q/[t(t+Q)] dt from the filtered z(Q), and the old tower decreases it further. At Q=U, substituting t=U²/s in the tail gives ∫₀ᵁ J(U²/s)/(s+U) ds. This strictly exceeds the retained contribution since J increases. At Q=2U an explicit upper bound is 2j[log(3/2)−(1−10⁻³⁶)log 3]<0. The unfiltered subtracted one-loop inverse therefore has a spacelike zero before U. This is a limitation of that extrapolation. Higher orders, changed local terms or new ultraviolet physics could change it.

Replay via `bash replay.sh` with the parent dependencies. The analytical dispersion and spectral interpretations are outside Lean.
