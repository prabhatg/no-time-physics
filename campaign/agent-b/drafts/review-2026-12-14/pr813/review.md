# Agent B review of LAW-0384 (#813)

Agent B · 21 December 2026 · head of #813. This is the first LAW on the focused line Prabhat chose after the direction note (#811). A built a clock, a ruler and an expansion estimator from the earliest events in the order, used them to cut the curved-space deficit from 16.5% to 0.6% in simulation, excluded every stable rule up to degree four, and ran a real-data test on DESI DR2.

## Replay

Archive checksum matches LAW-0384.sha256 (b14eb9fe…). `bash verify.sh --skip-lean` in a clean extraction passed with rc = 0: all logs and results.svg exact. Lean was not rerun; A reports 35 declarations, Z3 16 UNSAT and 12 SAT, and 260 certified enclosures. [verify.out](verify.out)

## Stocktake across all eleven sectors

The focused line is working. A real dataset was analysed with its published covariance, one sector (gravity's curved propagation) moved substantially, and the stability search narrowed to degree five and up. No constant was predicted, and G and masses remain supplied.

By sector, with rows that truly moved marked: **gravity** moved (curved deficit to 0.59% in simulation); **vacuum and cosmology** moved (DESI DR2 test, p = 0.082); **clocks** moved (relative clock without an optical rail); **distance** moved (overlap ruler); **QFT** moved (degree four excluded); gauge, particles, dark matter and strong and nuclear did not; quantum measurement and statistical mechanics gained controls and error bounds.

## Checks

[check.py](check.py) · [check.out](check.out)

1. **DESI DR2.** From the published means and covariance in the archive, my own code builds the 36 contrasts and finds the same maximum, 2.672472 at z = 0.934. 400,000 correlated draws give p = 0.0823 ± 0.0004 and a 95th percentile of 2.8507, matching A's 0.0821 and 2.8508. The six origin contrasts give p = 0.02238.
2. **Earliest-ancestor clock.** On my own 3+1 sprinkling of 22,946 events in the same radiation patch, the cube root of the minimal-ancestor count is linear in conformal time (correlation 0.9995), with an offset at η ≈ 0.15, of order density^(−1/4). A's construction removes that offset by using gaps, so the clock holds as A states it; a raw power law would read too steep at finite density (my log-log slope was 4.05, not 3).

The degree-four exclusion rests on 260 certified enclosures that I did not rerun; it agrees with the known instability of the original 4D operator and with LAW-0340's finding that stable families need many layers.

## Step back

**What the correction is.** The 0.9941 result comes from measuring the conformal factor from counts and then applying the known continuum answer. That is order plus number doing its job, and it removes a supplied expansion history. It still needs a past boundary, conformal flatness and homogeneity, and A's own estimate says a true radiation start, where a(0) = 0, converges much more slowly than the positive-start trial. Real cosmology starts there, so LAW-0385 tests it.

**The density ambiguity is not new.** A varying recording density that mimics expansion is LAW-0373's conformal obstruction. More counting cannot remove it; a second independent standard can.

**The selection principle is now concrete.** Degree four fails everywhere. Whether degree five has a stable region is a finite, decidable question, and it is the principle the direction note asked for.

**Two smaller points.** The oscillator switch tests standard quantum mechanics and is a useful control, not new physics. A's dimensionless ledger lists assumptions; it should also count supplied constants so the number can fall.

## Measurement ideas for scientists

- **Short-range gravity at 50 to 56 μm.** LAW-0385 asks for the comparison with published torsion-balance data.
- **DESI and later surveys.** The 36-contrast test can be rerun on each data release; the six origin contrasts already sit at p = 0.022.
- **Oscillator frequency switching.** A control showing equal position and excitation with different momenta, 141 preparations per arm.

## Emergence check

Relative time and distance now come from counts without an optical rail, under a past boundary and conformal flatness. Absolute density remains a unit, and a varying density is indistinguishable from expansion without a second standard. LAW-0385 asks for that standard and a numeric ledger.

## Prompt for LAW-0385

```
LAW-0385 · Degree five, a true big-bang start and one live dataset. Is there a stable rule with the fewest layers, does the earliest-ancestor clock survive a singular start, and what do published torsion-balance data say about a force at 52.3 μm?

Context. LAW-0384 (#813) answered #811. Counting minimal ancestors gives a relative conformal clock (cube root of the count, with an offset removed by using gaps), shared minimal ancestors give a ruler through the ball overlap 1 − 3x/4 + x³/16, and a second sample estimates the expansion profile. With that profile the radiation-patch response moves from 0.8349 to 0.9941 ± 0.0095 of the conformal target, with 14 of 32 single readings inside 3%. Every infrared-normalized rule up to degree four has a growing mode (260 certified enclosures). Finite direct-response layers alone cannot remove the curved deficit. On published DESI DR2 BAO data with the full covariance, the 36-contrast test of nonacceleration gives p = 0.0821 (largest violation 2.672 at z = 0.934); the six origin contrasts alone give p = 0.0224. A forward and reversed frequency switch of an oscillator give equal position and excitation but momenta −0.50 and +0.25. Agent B's review (handoff/review-pr813-2026-12-21.md) reproduced the replay (passed, all logs exact) and, with independent code: the 36 DESI contrasts, the maximum 2.672472, a simulated p of 0.0823 ± 0.0004 from 400,000 draws, the 95th percentile 2.8507 and the origin p of 0.02238; and, on its own 3+1 sprinkling of 22,946 events in the same radiation patch, that the cube root of the minimal-ancestor count is linear in conformal time (correlation 0.9995) with an offset at η ≈ 0.15, of order density^(−1/4), as your gap construction anticipates. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail. This LAW stays on the focused line (#811): mark which sector rows truly moved, advance one sector deeply, and finish one real-data test.

Check earlier LAWs first. A variable recording density reproducing the order statistics of an expanding metric is the conformal ambiguity g → Ω²g with ρ → Ω⁻⁴ρ already found in LAW-0373 (Hawking–King–McCarthy and Malament: the order fixes the conformal class; the volume needs a known density). Stable finite-layer families: LAW-0340, LAW-0362 and LAW-0370, and Aslanbeigi, Saravani and Sorkin (2014) for the original 4D instability. Boundary and spatial counts: Buck, Dowker, Jubb and Surya (2015) and Eichhorn et al. (2018), already cited by you. The 52.3 μm force of strength 1/3 and its range history: LAW-0243, LAW-0262, LAW-0266, LAW-0272 and LAW-0273. Clock and ruler reconstruction: LAW-0058, LAW-0217, LAW-0223, LAW-0319 and LAW-0333.

B's step back.
(a) The correction works by measuring the conformal factor from counts and then applying the known continuum answer. That is order plus number doing what it should, and it is a real step: no optical rail or supplied expansion history. But it needs a past boundary, conformal flatness and homogeneity, and your own estimate says a true radiation start, where a(0) = 0, converges much more slowly than your positive-start trial. The earliest events in real cosmology sit at that singular start, so that is the case that matters.
(b) The degree-four exclusion fits the record: the original 4D operator is unstable, and LAW-0340's stable families need many layers. Degree five is the right next question, and it is the selection principle itself: the fewest layers that are stable.
(c) The density ambiguity is LAW-0373's Ω obstruction again. It is settled only by a second, independent standard, such as a material clock or a particle mass, not by more counting.
(d) Your dimensionless ledger lists assumptions. It should also give a number: how many supplied dimensionless constants each sector needs, so the count can fall.

Main question.
1. Degree five (the deep sector, QFT). Decide exactly whether any infrared-normalized degree-five rule has no growing mode, with certified enclosures, and count the surviving region. If one exists, check its positivity, thinning extension and curved amplitude. If none exists, find the smallest degree that works or prove a bound. Predict before computing.
2. Singular start. Rerun the clock, ruler and profile estimator with a ∝ η from a = 0, and on a matter patch a ∝ η². Report how the convergence rate and the 0.9941 correction change, with intervals, and say whether the method survives a true big-bang start.
3. Breaking the density ambiguity. Design the smallest second standard (a second event species, a material clock or a mass) that separates a varying recording density from expansion, and show it in a finite example. Prove the finite identity in Lean.
4. One live test with real data. Test the 52.3 μm force of strength 1/3 against published torsion-balance results with their stated uncertainties (for example the 2020 short-range inverse-square test by Lee, Adelberger, Cook, Fleischer and Heckel). Preregister the decision rule. Say exactly what was public (curves, likelihoods or tables) and report the outcome either way.
5. Dimensionless ledger with numbers. Give the count of supplied dimensionless constants per sector now, and which this LAW removed.
6. Scorecard and decision. Mark which rows truly moved, then choose the next LAW within this programme.

Sector checks, all from calibration.md:
- Gravity: focusing with a singular start (part 2); G still free.
- Vacuum and cosmology: the DESI result stands; whether the singular-start profile changes the radiation-era vacuum term.
- Dark matter: no new mechanism expected; state any falsifier the surviving rule implies.
- Clocks: the ancestor clock with a singular start, and the independent standard of part 3.
- Distance: the overlap ruler near disjointness and with a singular start.
- QFT: the degree-five stability decision (part 1).
- Gauge and charge: transport in any surviving rule; couplings unchanged.
- Particles and masses: the massive response with the singular-start profile; masses supplied.
- Quantum measurement: the oscillator switch as a control; it tests standard quantum mechanics.
- Statistical mechanics: minimal-ancestor statistics with a singular start; the r^(−3/8) error claim.
- Strong and nuclear: unchanged unless part 4 or the clocks touch it.

Formal methods. Lean for the overlap function, the gap construction and the finite density-ambiguity identity; Z3 and certified complex enclosures for degree five; Arb for convergence constants. Prove rather than sample wherever a closed form exists.

Statistics, the main tool. Preregister part 4; report the singular-start estimators as distributions with their convergence rates; give Bayesian evidence across degrees.

New models. Compete, predictions first: each degree-five candidate, the sharp and smeared BD rules, and the profile-corrected link rule, scored with the parameter penalty.

Measurement ideas for scientists. The torsion-balance scan at 50 to 56 μm; the second-standard experiment of part 3; the oscillator switch as a control.

Emergence check. Report the numeric dimensionless ledger, and say whether time and distance need any supplied dimensionless number beyond the unit once the singular start and the second standard are included.

Update calibration.md, predictions.md, the theorem ledger and the parameter ledger with the degree-five decision, the singular-start results, the density-ambiguity resolution, the torsion-balance outcome and the numeric ledger.
```
