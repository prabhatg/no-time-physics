# Monotonicity still permits a scalar prepared from rest

**Certified conditional counterexample.** Positive, increasing absolute trace, decreasing trace per T⁴, decreasing trace fraction, positive heat capacity and sound speed below 1/√3 can all coexist with the target abundance. The [down curve](down.csv) starts at Y=V=0 at 10 TeV and gives free amplitude A<5×10⁻⁷ at 170 GeV and projected cold ratio |C−1|<3×10⁻⁶ at 140 GeV, for m=5.43157422 meV. The endpoint was fitted. Neither exact zero amplitude nor a Standard Model realization follows.

[Primary plan](plan.md) · [Tube challenge](tight-plan.md) · [Tail challenge](tail-plan.md) · [Fit](attack.py) · [Fit log](fit.log) · [Numerical controls](score.log) · [Arb proofs](certify.log) · [Cold continuation](bridge.log)

## What was challenged

The [LAW-0246 curve](../curve.csv) that cancels the incoming mode has G=4f+f′ as low as −.09887 numerically. Could a physical heat constraint rule out all cancellations? Keep the same flat Jordan metric, thermal scale, proper time, supplied action, 170 GeV particular solution, normalization and pressure join. Let x=ln(T/170 GeV), p=P/T⁴, f=(ρ−3P)/T⁴, e=3p+f, u=f/e. A single pressure generates the plasma through p′=f. Then

    d(ρ−3P)/dT = T³G
    dρ/dT = T³[3(4p+f)+G]
    c_s² = (4p+f)/[3(4p+f)+G]
    e² u′ = 3(p f′−f²).

Absolute trace increasing in T means the source decreases during thermal cooling. Its magnitude can still vary greatly. With p,f>0, G>0 ensures positive heat capacity and 0<c_s²<1/3. Negative f′ implies negative u′. The converse fails. A local example p=10, f=1, f′=.05 gives pf′=.5<1 despite f increasing.

**Search, numerical.** At knots j/32 change f from j=8 through 131 by independent multiples of the local tabular 3δw times e. Fit cubic splines with the original cold slope and a not-a-knot hot end. Six linearizations of the two backward endpoint equations use forward differences with step .00002. The first three cases minimize the largest absolute knot coefficient. The objectives bound the error of this parametrization, while actual w, energy and entropy errors are evaluated on all 779 in-range [Saikawa–Shirai](https://member.ipmu.jp/satoshi.shirai/EOS2018) rows. They are correlated theoretical calculations. The quantity minimized is a proxy for the row errors. No prior, observational likelihood or proof of optimality is assumed.

| Witness | Restrictions and objective | Largest w, energy, entropy error fractions, numerical | A at 170 GeV, Arb rounded |
|---|---|---|---:|
| [abs](abs.csv) | G>0 | .282, .625, .638 | 1.408×10⁻⁷ |
| [down](down.csv) | G>0, f′<0 | .333, .769, .786 | 3.105×10⁻⁷ |
| [u](u.csv) | G>0, u′<0 via tangent | .333, .769, .786 | 2.458×10⁻⁸ |
| [tight](tight.csv) | down restrictions, minimize relative tube for f and G | .380, .552, .566 | 8.193×10⁻⁸ |
| [tail](tail.csv) | down restrictions, maximize f at 10 TeV | .782, .931, .950 | 4.059×10⁻⁷ |

**Adversarial follow-ups.** The last two use knot cap .8. The tight curve fits in ±91.4% of both central f and G everywhere (Arb). This broad tube illustrates the cost of the attack. The tail search adds energy and entropy caps .95 at all rows and obtains f=.00283314 at 10 TeV versus .00957762 centrally. It does not prove a necessary deficit. All five curves have f at 2 TeV below .242 of central. An independent high-temperature QCD plus electroweak calculation bounding f there above .25 of this reference would reject all five. At 1 TeV the down curve has G only .0000714 of central, while the tight curve has .0869. Joint slope information would test their conspicuously flat absolute traces. These are equal-temperature comparisons. The parent equal-density small tube and microscopic family are different hypotheses.

**Sensitivity, numerical.** Central A≈564.91. Scaling the down distortion by .999 and 1.001 gives A≈.56436 and cold ratios 2.439 and .2043. The rescalings probe conditioning only. In particular increasing a deformation that nearly saturates the derivative restriction can leave the admissible family. The fitted abundance is a possible outcome without a natural preparation probability.

## Certification and audit

* [Lean](Shape.lean) checks a positive cubic Bernstein combination, the heat inequality, the numerator of the u′ test and the supporting tangent inequality. [Z3](check.py) excludes algebraic violations and finds the local converse example above. Shape proofs use f′<2qf−q²p ≤ f²/p with a constant q chosen separately on each cell. An upper bound for p is its right endpoint, since f>0.
* [Arb](certify.py) treats the decimal columns as exact cubic Hermite data. The four Bernstein coefficients of a cell are f_L, f_L+f′_L/96, f_R−f′_R/96, f_R. Elevate the quadratic derivative to degree three. Check signs on all coefficients, including the last cell extending past 10 TeV. Check all three theoretical row bands separately. The profiles are C¹. Strict continuous margins also permit smooth approximants. Extend across the ends, mollify in x and correct the cold value and slope with a vanishingly small affine adjustment. Uniform C¹ convergence preserves the strict inequalities on the compact interval, the integrated pressure and the solution within the stated primary tolerances by continuous dependence. This last existence argument is analytical.
* The [hot integration](certify.py) reuses LAW-0246's 112-bit Taylor enclosure and Jacobian disk in Y, 2(h−√r), checking 1,146 steps per curve. For 0<Y<.00001 and A<5×10⁻⁷ each 170 GeV coordinate differs from the adopted center by less than 6×10⁻⁷ times k. [Bridge](bridge.py) passes that entire common box to the [parent Taylor code](../bound.py) using [400 cold cells](../cold.csv). The 595 steps give |C−1|<3×10⁻⁶ for the specified projection. This does not certify later entropy transfer. The [numerical cross-check](score.py) uses the original SciPy thermal reconstruction and step ceilings .01 and .004. It resolves the primary tolerances, not the last digits of tiny amplitudes.
* [Pilot](pilot.log) used derivative margins near solver tolerance. [Sign checks](pilot-check.txt) failed on down and flagged tail. All five were refit with 10⁻⁷ margins on G and the derivative inequalities. Only the revised witnesses are claimed. This is an independent challenge to the physical shape restriction using shared transfer code. Observer access is to the late abundance and plasma constraints. The solver's time and length scales are background inputs. A metric giving the same records remains possible.

From any directory invoke this folder's replay.sh with bash using the parent requirements. Add `--skip-lean` for Python only. Replay validates frozen CSV witnesses, Lean, solver responses, Arb and numerical results (relative 3×10⁻⁶, absolute 2×10⁻⁵ for the numerical A and C near cancellation). To reproduce the optimizer separately from LAW-0247 run `python shape/attack.py`. Use `--export` only in a disposable copy to regenerate CSV files. Optimizer pivots and last digits may vary. The mathematical test is verification of each witness.
