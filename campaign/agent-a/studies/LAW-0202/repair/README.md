# Is a small Maxwell addition enough?

**Exploratory exclusion with certified bounds.** An arbitrarily small positive bare stiffness removes the infinite-frequency contact of the [calibrated photon](../static/README.md). If the same inducing matter must keep its measured soft charge, the leading chiral mass logarithm per ultraviolet decade is already larger than one. This is a perturbation-theory warning under specific hypotheses. It does not establish the exact mass at strong coupling.

[Forecast](plan.md) · [Exact and interval checks](tests.py) · [Output](tests.log)

## General positive additions

Write q₀=.12500066639… for the old soft charge squared, Z(0)=1/q₀, Z(∞)=0. Multiply the inducing vertices by √r and add a positive Maxwell term plus any positive unsubtracted Stieltjes contribution. In units of the old soft stiffness let their total infrared value be f and ultraviolet limit b, with f≥b>0. Keep N=28 and the original loop shapes. The inverse is X times the new stiffness. A unit probe now measures s=q₀/(r+f), inducing matter measures r s, and these same inducing fields couple to the high-momentum pole coefficient h=r q₀/b. A common bare Maxwell term has f=b. If r s≥.99/8, then

    b/r ≤ q₀/(.99/8)−1,     h ≥ q₀/[q₀/(.99/8)−1] > 12.36.

The old 1% gate on the charge of the sources alone need not enforce this. [Z3](tests.log) checks the bound including the rounded calibration interval. Assuming the [overlap pole logarithm](../spin/README.md) and a photon that approaches h/X at high momentum, its first-order coefficient for one asymptotic decade is 3h log(10)/(8π²) > 1.08. This follows by taking the logarithmic average over scales in the relativistic window much above the crossover and much below the lattice edge. It assumes the specified Gaussian reservoir persists and additional vacuum polarization from the chiral probes is omitted. A massless fermion still has no additive term. The perturbative check fails for the massive fermion. With b=0 and no addition the original power-sensitive contact remains. New high-frequency dynamics, changed matter content or a new renormalization condition could alter this conclusion.

## Tests and rivals

The new local term leaves the neutral per-copy input costs unchanged. Its classical stress in the prescribed zero-field background vanishes, with a new Maxwell stress in a field. The earlier pure-induced identification of G from the limiting photon contact no longer applies. A change in N rescales the induced gravitational coefficient and is a separate control.

[Rows](tests.log) marked bare use b=f=k/1000, r=1. Matched rows use r=1−f and hold the probe charge precisely at q₀. N rows remove copies at fixed unit charge and compensate by adding f=1−N/28. Every N<28 fails the 1% test of the four inverse changes, even though one can preserve soft strength. N=0 is a null control. The hidden-species test uses charge ratio 249/250 and f=.016. It passes soft probe charge, the four work readings and inverse changes, with a unit-probe logarithm .68351 or less. Its inducing charge squared .12301656 misses the 1% gate. In a compact realization this needs a finer charge unit. Scattering from the actual inducing field distinguishes it.

Fields after the label are r,f,s, the matter charge squared (or unit charge reading in N controls), four work ratios in order X=1/16,1/4,1,4 and the unit-probe decade coefficient, all lower bounds rounded down at 10⁻⁹. Flags check probe and matter charge, inverse changes, four work ratios and a unit-probe coefficient below one. The exact 1% matched10 row uses a strict rational comparison after an interval straddled the boundary. Static work is D/2 at the specified symbol. The mixed readings are spacelike continuations. The inverse changes refer to Z(0)−Z(X) and scale exactly with the loop coefficient for a local addition. Neither a small change in work nor the absence of the contact alone certifies weak dynamics.
