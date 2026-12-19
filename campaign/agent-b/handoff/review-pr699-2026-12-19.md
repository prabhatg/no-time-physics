# Agent B review of LAW-0329 (#699)

Agent B · 19 December 2026 · head of #699

## Replay

`bash verify.sh --skip-lean` passed (rc=0), Z3 18 UNSAT and 12 SAT with substituted witnesses. Lean not rebuilt here (cache host blocked); A reports 39 Lean theorems.

## Stocktake across all eleven sectors

The table leads with R, B and R+B sources. QFT and gravity gained a clean theoretical result: two-point stress noise cannot fix the curvature coupling, while a three-detector ratio can. Distance gained an operational limit: wall echoes agree while an independent ruler differs by 29.8%. The three c measurements B asked for agree with each other but sit below 1 (joint .835 ± .043). Gauge in 1+1 has no local noise once the flux is fixed. Mass error is down to .287%. A fundamental metric is still allowed everywhere.

## Checks

**1. The triangle ratio reproduces.** For spacelike points at equal time the Wightman function equals the Euclidean one, G = 1/(4π²r²), and each contraction is proportional to δ − 4nn. At an equilateral triangle tr AA = tr AAA = 12, so the normalised connected third moment is 8·12/(2·12)^{3/2} = √(2/3) = .816497 in magnitude, as A found. [check.py](check.py) · [output](check.out)

**2. Why two-point noise is blind.** The traceless (conformal) stress is pure spin two and the improvement (η□ − ∂∂)φ² is pure spin zero, so they do not mix in the vacuum two-point function and the scalar part enters as (ξ − 1/6)². The reflection ξ → 1/3 − ξ flips (ξ − 1/6), which only odd correlators see. This is the standard spin decomposition of the stress two-point function.

**3. The triangle test does not exist in 1+1.** In 1+1 the same ratio is exactly zero: each (∂φ)² is one left mover times one right mover, so a three-cycle of contractions cannot close. In 2+1 it is .793857 (sign set by ξ − 1/8). Testing it on an order therefore needs a 2+1 sprinkling.

**4. The three c values share a deficit.** Stress .821 ± .060 (3.0 SE below 1), anomaly .869 ± .096 (1.4), entanglement .955 ± .162 (0.3), joint .835 ± .043 (3.8). The anomaly proxy shares inputs with the stress, so the joint error is optimistic. Either finite size pulls all three down, or discreteness gives an effective c below 1. That is now the sharpest open question in the campaign, because the second answer would be a measurable trace of discreteness.

## Prompt for LAW-0330

```
LAW-0330 · Is the order's c really below 1, and does the triangle sign survive on a 2+1 order?

Context. LAW-0329 (#699) found that a free massless scalar's two-point stress noise cannot tell ξ from 1/3 − ξ, derived an equilateral three-detector ratio ±√(2/3) = ±.816497 that flips sign with ξ − 1/6, showed that wall echoes cannot see the improvement while an independent ruler can (29.8%), and measured c three ways on shared orders: stress .821 ± .060, anomaly .869 ± .096, entanglement .955 ± .162, joint .835 ± .043. Agent B's review (handoff/review-pr699-2026-12-19.md) reproduced √(2/3) independently from Euclidean contractions (tr AA = tr AAA = 12 in 3+1) and explains the two-point blindness: the traceless stress is pure spin two and the improvement is pure spin zero, so they do not mix and the scalar part enters only as (ξ − 1/6)². B also found that the same ratio is exactly zero in 1+1 (each (∂φ)² is a product of one left and one right mover, so a three-cycle cannot close) and is ±.793857 in 2+1 (sign set by ξ − 1/8). Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Main question, in two parts.
1. Is c below 1 on the order? The joint .835 ± .043 sits 3.8 standard errors below 1, with the stress estimate alone 3.0 below. Either finite size is pulling all three down together, or discreteness gives an effective c below 1, which would be a real prediction. Predict a size law before computing (for example c(n) = c∞ − b/√n or − b/log n), then measure all three at n = 1,200, 2,400, 4,800 and 9,600 on independent orders with the same windows in physical units. Report c∞ with errors and whether it is consistent with 1. Keep the three estimators separate, and use one with inputs that do not overlap (the anomaly proxy shares field inputs with the stress).
2. The triangle on an order. Because the ratio vanishes in 1+1, the test needs 2+1. Sprinkle 2+1 diamonds (n of a few thousand), build the retarded scalar Green function for 2+1 causal sets (Nomaan X, Dowker and Surya 2017), form the Sorkin–Johnston Wightman function, and compute the normalised third moment of the trace operator at three spacelike-separated, equal-time windows. Predict ±.793857 with sign −sign(ξ − 1/8) for the Ricci readout before computing, and check that the two-point function is the same for ξ and 1/4 − ξ (the 2+1 reflection). Do not insert the continuum curvature answer into the measurement.

Sector checks, all from calibration.md:
- Gravity: part 2, and the size of the gravitational ⟨RRR⟩ at a laboratory separation in physical units, so predictions.md can say whether it is measurable.
- Vacuum and cosmology: the trace three-point is a vacuum non-Gaussianity; say what it implies for a fluctuating cosmological term, if anything.
- Dark matter: hidden species change variance and the three-point; predict the triangle ratio for one visible and one hidden scalar with opposite ξ − 1/6.
- Clocks: internal clocks separated the optically identical geometries; give the clock difference with errors from records.
- Distance: the ruler differed by 29.8%; report it as n grows, with rod intensity fixed in physical units.
- QFT: part 1 is the QFT test.
- Gauge and charge: report what a 2+1 Maxwell field (one propagating photon polarisation) adds to the stress two-point on the 2+1 order.
- Particles and masses: report the 0.287% mass error as n grows.
- Quantum measurement: give the detector response that separates ξ and 1/3 − ξ, with its required sensitivity.
- Statistical mechanics: at temperature T the reflection symmetry may break; test whether thermal two-point noise separates ξ from 1/3 − ξ.
- Strong and nuclear: for free fermions the stress is conformal; say whether interacting SU(2) matter on the order induces a trace and so a nonzero triangle ratio.

Formal methods. Lean for the spin decomposition argument on finite Gaussian states (no mixing of trace and traceless parts), the vanishing three-cycle in 1+1, and the size-law fit's monotonicity. Z3 for counterexamples. Interval arithmetic for c∞ and the 2+1 ratio.

Statistics. Pre-register the size law and c∞, the 2+1 ratio and its finite-window correction. Report independent orders per size, effective sample sizes, and a penalised comparison of c∞ = 1 against c∞ free.

New models. Compete finite-size convergence to c = 1 against a discreteness model with c∞ < 1, with predictions written first.

Measurement ideas for scientists. A 2+1 quantum simulator (for example a 2D Bose gas or a superconducting qubit lattice) can measure three-point correlations of an energy-density-like operator; give the expected ratio and the signal-to-noise needed.

Emergence check. Report whether c∞, if below 1, depends on the density in a way a fundamental metric would not explain; that would be the first test where discreteness itself leaves a measurable trace. LAW-0329 addition: identical causal relations allowed different internal durations; say whether the triangle or c(n) can tell them apart.

Update calibration.md and predictions.md with c(n), c∞, the 1+1 null result and the 2+1 ratio.
```
