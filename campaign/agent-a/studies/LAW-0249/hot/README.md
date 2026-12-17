# Can a hot-interval trace measurement determine the incoming wave?

**No for the tested class.** In the older 10 TeV rest experiment, [annulus100](annulus100.csv) changes the incoming scalar amplitude from roughly 565 target units to less than 1.82×10⁻⁸. It changes the equation of state only between **462.11 GeV and 3.8692 TeV** (rounded boundaries). Even inside that interval its dimensionless trace matches the reference at 700 GeV, 2 TeV and 3 TeV within 10⁻⁸. It fits all 779 marginal bands. It pays for the cancellation with rapid structure and some sound speed squared above 1/3, though always below .334458. This is an adversarial fit to a known target. No microscopic theory has been shown to generate it.

[Design](plan.md) · [Exploratory high interval](interval.md) · [Adaptive probe](discriminator.md) · [Second interval](rematch.md) · [Arb certificates](certify.log) · [Cold projection](bridge.log) · [Z3 and probe arithmetic](readout.log)

## What was held fixed

This review revisits [LAW-0248's pressure attack](../../LAW-0248/pressure/README.md). I received its results and used its plasma tables, scalaron normalization and interval integrator. I changed the function space and optimization method. All cases start at zero displacement and velocity at 10 TeV in metric R+R²/(6m²) gravity at m=5.43157422 meV. The earlier 140 GeV projection and normalization are held fixed. A≈565 for the [central curve](../../LAW-0246/trace.md). The actual cosmological initial conditions and the coupled reheating evolution in LAW-0249 are separate tests. No time or distance emerges in this calculation. Proper time, metric lengths and equilibrium energy scales are supplied. A fundamental metric with identical records remains possible.

Write x=ln(T/170 GeV), p=P/T⁴, f=p′, e=ρ/T⁴=3p+f and G=4f+f′. Then c_s²=1/[3+G/(4p+f)]. Since p>11 and f>0, G≥0 suffices for a sub-conformal sound speed, and G>−1 suffices for causal positive sound speed. An exact third reading supplements the two temperatures entering W=f(700)−1.46 f(2000). The [Saikawa–Shirai EOS2018](https://member.ipmu.jp/satoshi.shirai/EOS2018) input bands lack a measured joint covariance. The hot equilibrium pressure at 170 GeV is common to all histories. The f values, slopes, and pressure at that boundary are fixed.

## First challenge, predeclared

[Search](seek.py) varies f and f′ independently at 131 knots x=j/32 beyond the initial one. Cubic Hermite joining ensures continuous f and f′. A global C² spline through values alone restricted the earlier search. Each new linear program maximizes a lower bound for f over every cubic segment intersecting 5–10 TeV. The solver enforces bounds via Bernstein controls and reserves 3% of each tabular error band. Numerical gradients use complex perturbations through a fixed-step DOP853 integration of the reverse Jordan problem. The two remaining scalar residuals are polished in directions projected off the matching conditions. The certificates test the resulting curves, without relying on the optimizer to prove an optimum.

| Extra reading | Floor achieved with G≥0 | Floor achieved allowing G>−.951 |
|---|---:|---:|
| None | [>.01240](sub0.csv) | [>.02479](free0.csv) |
| W | [>.0010046](subw.csv) | [>.02260](freew.csv) |
| Both 700 GeV and 2 TeV | [>.0007333](sub2.csv) | [>.02229](free2.csv) |
| All three | [Linearized problem infeasible](sub3.log) | [>.02192](free3.csv) |

The G≥0 two-point solution removes the earlier need for superconformal speed in that test. With G≥0 and W constrained, the optimizer still missed the .004 floor goal. The other class satisfies c_s²<.33576 throughout. Some numerical iterations failed to converge monotonically, especially [free2](free2.log). Their polished curves were checked directly. Infeasible linearizations give no general exclusion.

## Stronger challenge, exploratory

[lock.py](lock.py) forces every knot and slope above x=j/32 to be exactly the reference and imposes one integral equality so the pressure itself also matches. All three f readings are held. The objective now raises the lower bound on G. For [lock80](lock80.csv), everything from 170 exp(80/32)=2071.024 GeV (rounded) to 10 TeV agrees exactly with the reference, including f, p, e, entropy, derivatives where defined and sound speed. This needs c_s²<.335708 as a sufficient upper bound. [lock110](lock110.csv) starts that exact agreement at 5288.545 GeV with c_s²<.333444. The j=70 attempt failed the initial linearized constraints. Failure at one band edge is not an optimality certificate.

**Measurement test.** Selecting the largest worst-case absolute trace gap among the first eleven curves on the integer-GeV grid from 180 to 2070 picks 439 GeV. [Arb](readout.py) proves f<.032 for the reference and f>.075 for all eleven throughout 437–441 GeV. With separate horizontal errors of ±2 GeV and vertical errors of ±.021 for both readings, the allowed intervals remain disjoint. At ±.022 the coarse envelope alone permits overlap. The nearest w-only tabular uncertainty at fixed e is .07039, so this design needs a factor **3.35** improvement. This is a proposed joint thermal calculation. It is not a measured cosmological likelihood.

**Attack on that measurement.** [annulus.py](annulus.py) repeats the search with the entire pressure fixed below 170 exp(1) GeV too. Both [annulus100](annulus100.csv) and [annulus110](annulus110.csv) survive. Either now passes every possible thermal readout in the selected 437–441 GeV band. The tighter j=80,90 constraints failed in the linearized problem. A simultaneous uncertainty bound on the *middle* interval, including a physical model of rapid variations and correlated derivatives, would bear on this failure. A universal counterexample to all possible readouts has not been established.

## How the certificates work

The exact input for lock and annulus cases includes a small deterministic correction to the stored decimal values. A Hermite interval of width h contributes h[(f₀+f₁)/2+h(f′₀−f′₁)/12] to the pressure integral. The slopes telescope and the endpoints agree. Subtract the sum of all f-knot differences from a single internal f value (j=10 for lock, j=40 for annulus). [certify.py](certify.py) applies this correction as a rational, verifies exact integral equality using fractions and certifies the corrected curve. Each correction is below 10⁻¹⁰. The output CSV alone is the optimizer proposal. The code and CSV together specify the certificate.

Arb checks every segment's f and G via Bernstein controls and the inherited w, energy and entropy bands at all 779 temperatures. The inherited 112-bit Taylor propagation uses 1,146 steps with Picard containment, an order-14 remainder, and a symmetric Jacobian bound. All 13 achieve A<1.82×10⁻⁸ at 170 GeV. [bridge.py](bridge.py) encloses the entire larger common input box over a further 595 steps and certifies |C−1|<3×10⁻⁶ at the old 140 GeV projection. The thermal and ordinary differential equation reductions are analytical assumptions outside Lean. Arb controls the arithmetic. Z3 verifies the error-separation inequality and speed implications and provides an overlap witness for the broader envelopes. No new empirical likelihood or late-time abundance is inferred.

## Reproduction

Run `bash replay.sh` in this folder using the parent environment. Both replay modes recheck the certificates, the adaptive arithmetic and frozen hashes. The numerical search logs are preserved. For separate regeneration in a disposable copy with one BLAS thread run `python seek.py GRADE LOWER` for GRADE in 0, w, 2, 3 and LOWER in 0, −.95 (ASCII minus in the command), `python lock.py J` for J in 70, 80, 90, 100, 110, then `python annulus.py J` for J in 80, 90, 100, 110. Solver pivots and final digits may differ. Only the saved certificate inputs specify the reported claims.
