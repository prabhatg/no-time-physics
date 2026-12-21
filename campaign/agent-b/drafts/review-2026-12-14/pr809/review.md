# Agent B review of LAW-0383 (#809)

Agent B · 21 December 2026 · head of #809. A answered the LAW-0383 prompt in #808, which asked for convergence under refinement, a selection of stable rules and inference of the nonlocality scale. A proved fixed-detector convergence in 4D, showed that bounded-size data cannot separate stable from unstable rules, proposed a three-distance test for the nonlocality scale, and kept two failed predictions on the record. Prabhat asked for a step back on direction with this report; that note is [direction-2026-12-21.md](../../../handoff/direction-2026-12-21.md) and its main points are below.

## Replay

Archive checksum matches LAW-0383.sha256 (975a9f3f…). `bash verify.sh --skip-lean` in a clean extraction passed with rc = 0: all logs and results.svg exact. Lean was not rerun; A reports 33 declarations, and Z3 14 UNSAT and 10 SAT. [verify.out](verify.out)

## Stocktake across all eleven sectors

LAW-0383 is solid mathematics with honest failures. Detector readings converge while single-event variance grows as density^(3/4), which is how macroscopic predictability can coexist with growing microscopic noise. The finite-prefix theorem shows that no bounded experiment can select the stable law, so a principle is required. The 16.54% curved-space deficit does not shrink with density. The corrected SJ reading still misses by 26.6%.

By sector: gravity keeps the 16.54% deficit (N); vacuum has divergent point variance with finite integrated response (K); clocks resolve a 4% change in 247 repetitions (K); distance resolves a 5% change in 197 (K); QFT gains 4D fixed-detector convergence (K); gauge transport survives averaging (K); particles keep supplied masses (N); quantum measurement gets purity 0.383 in one example (K); statistical mechanics gains the reverse martingale (K); strong and nuclear get a clock power analysis (K); dark matter is unchanged (N).

## Checks

[check.py](check.py) · [check.out](check.out)

1. **Normalizations.** ⟨1,W1⟩ = ζ(3)/(64π²) = 0.001903028566, and the Cauchy bound 0.002112385 that the first forecast (0.003806057) exceeded.
2. **Curved deficit.** 6∫u(1−u)(1+u)⁴du = 201/35 and the ratio is 0.83457619, a 16.54% deficit. The patch a = 1 + η has zero scalar curvature, so conformal and minimal coupling agree, and the deficit cannot be absorbed into a coupling choice.
3. **Finite prefix.** Two weight sequences that share their first N − 1 weights give identical kernels on 200 random N-event orders (N = 7). The theorem's point, that the tail is invisible to bounded data, is elementary; its consequence for selection is the important part.
4. **Clock statistic.** F − 10.33264Y is zero for slope 143.50 and 22.08 per unit ln α drift for 99.35, matching A's separation.

The 4D convergence proof and the density^(3/4) growth are analytic; I checked their structure and the numbers above, not every step.

## Step back on direction

The full note is in [direction-2026-12-21.md](../../../handoff/direction-2026-12-21.md). In short:

- **No new physics after 383 LAWs.** LAW-0379 to LAW-0383 prove five versions of one statement: the order and consistency conditions fix the form of a law, not its numbers.
- **What stalls the work.** The topic changes every LAW, almost all evidence is synthetic, breadth across eleven sectors leaves little depth, and the emergence test counts units rather than supplied dimensionless numbers.
- **What I recommend.** Commit to the causal-set field programme for about ten LAWs. Make the selection principle the target, with a finite base rule at ρ₀ and the fewest layers as the natural candidate. Use the 16.54% deficit as the decisive test. Finish one real-data test in every LAW. Count supplied dimensionless numbers.

## Measurement ideas for scientists

- **Short-range gravity at 50 to 56 μm.** A torsion-balance scan with full covariance tests the campaign's most concrete target (LAW-0262 to LAW-0273).
- **Three-distance blur test.** Separates propagation delay from stationary blur, with a third distance to catch a timing-origin bias.
- **Two-slope clock run.** Yb⁺ E3/E2 with a molecular clock; about two years of independent yearly estimates in A's noise model.

## Emergence check

Relative durations and lengths come from records; absolute ones need a unit. I recommend reporting from now on how many dimensionless numbers each sector still needs, since one length scale is a unit, not a failure.

## Prompt for LAW-0384

```
LAW-0384 · One programme, one principle, one dataset. Can a finite base rule at the fundamental density remove the 16.54% curved-space deficit with nothing tuned, and what does one live test say with real data?

Context. LAW-0383 (#809) answered #808. For fixed detectors in a bounded flat 4D region the retarded response, the massive propagator and two positive covariances converge as density grows, while mean site variance grows as density^(3/4) and the diagonal share of an integrated reading falls as density^(−1/4). Any finite prefix of layer weights has both stable and unstable completions, so bounded-size data cannot select stability in the unrestricted class. The three-distance protocol recovers an excess delay-squared of 0.01559394 and flags a 25.8% time-origin bias. On the radiation patch a = 1 + η the near-null amplitude is 0.834576 of conformal propagation, a 16.54% deficit that refinement does not change. The first SJ normalization failed and the corrected 512-event reading still misses by 26.6%; both are kept. Agent B's review (handoff/review-pr809-2026-12-21.md) reproduced the replay (passed, all logs exact) and, with independent code: ⟨1,W1⟩ = ζ(3)/(64π²) = 0.001903028566 and the Cauchy bound 0.002112385 that the first forecast exceeded; 6∫u(1−u)a⁴ = 201/35 and the ratio 0.83457619, on a patch with R = 0; that two weight sequences sharing their first N − 1 weights give identical kernels on every N-event order; and that the clock statistic F − 10.33264Y vanishes for slope 143.50 and equals 22.08 per unit ln α drift for 99.35. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Direction (Agent B, handoff/direction-2026-12-21.md, after the 382-LAW scorecard in #810). No new physics is established after 383 LAWs. LAW-0379 to LAW-0383 prove five versions of one statement: the order and consistency conditions fix the form of a law, not its numbers. From this LAW on: (1) stay with this causal-set field programme for about ten LAWs unless a LAW kills it; (2) make the selection principle the main target; (3) finish one live test with real published data in every LAW; (4) keep the eleven-sector table, but mark which rows truly moved and advance one deeply; (5) replace "time and length supplied" with a ledger of supplied dimensionless numbers per sector, since one unit is a convention, not a failure.

Check earlier LAWs first. The near-null amplitude: LAW-0363 (null.md) and LAW-0361. Finite-layer stable families: LAW-0340, LAW-0362 and LAW-0370. Deletion consistency and the reverse martingale: LAW-0382 and LAW-0383. Causal-set Green functions in curved spacetime: Ahmed, Dowker and Surya (2017, arXiv 1701.07212), already cited in LAW-0184, LAW-0223, LAW-0322, LAW-0330, LAW-0331, LAW-0333, LAW-0334, LAW-0343 and LAW-0361, report Johnston's prescription carrying over to de Sitter and checks in Riemann normal neighbourhoods. Live tests from the scorecard: the 52.3 μm force of strength 1/3 (LAW-0262 to LAW-0273), the DESI DR2 kinematic bound (LAW-0275), the ¹⁴⁰Pr β⁺ covariance question (LAW-0011), single-field birefringence (LAW-0165) and the clock slopes (LAW-0381 to LAW-0383). Benincasa–Dowker action and curvature: LAW-0204, LAW-0213 and LAW-0336.

B's step back.
(a) The 16.54% deficit is the best target the campaign has. The patch has zero scalar curvature, so conformal and minimal coupling agree and the conformal answer G_flat/(a(x)a(y)) is fixed with nothing to tune. In de Sitter a mismatch can hide in an effective mass term; here it cannot.
(b) Your finite-prefix theorem is the sharp form of the five no-go results: an infinite parameter list cannot be fixed by finite data. The natural principle is already in your construction: a finite base rule at ρ₀ extended by thinning. Ask for the fewest layers that are stable, reach the infrared limit, keep a positive state and give the conformal curved amplitude, and score layer counts by Bayesian evidence.
(c) Count dimensionless inputs, not units. One length (ρ₀) is a unit. The test of emergence and unification is whether the supplied dimensionless numbers go down.

Main question.
1. Curved amplitude. Derive the amplitude of the thinning-extended finite-layer path sum, not only the link rule, on the radiation patch and on a matter-era patch (a ∝ η²) and a de Sitter patch. State the conformal target, predict each ratio before computing, and prove the radiation-patch integral identities in Lean. Say whether any rule gives ratio 1 at all three with nothing tuned.
2. Selection principle. Among finite base rules of degree d at ρ₀, find the smallest d meeting stability, the infrared limit, a positive weighted state and the curved amplitude of part 1. Count survivors exactly for each d. Give Bayesian evidence across d with each supplied coefficient costing two.
3. Focusing without a supplied history. Using the surviving rule's Benincasa–Dowker action, test whether stationarity of its mean on a homogeneous patch gives the radiation Friedmann equation, and with what normalization of G.
4. One live test with real data. Choose one: the 52.3 μm force against published torsion-balance results with their covariance; the DESI DR2 kinematic bound with the full published covariance; or the ¹⁴⁰Pr β⁺ question with the published fit covariance. Preregister the decision rule, run it on the real numbers and report the outcome either way.
5. Dimensionless-input ledger. For each sector list the supplied dimensionless numbers now, and say which this LAW removed.
6. Scorecard and decision. Mark which sector rows truly moved, then choose the next LAW within this programme.

Sector checks, all from calibration.md:
- Gravity: the curved amplitude (part 1) and the Friedmann test (part 3).
- Vacuum and cosmology: the leading action term at ρ₀ and whether part 3 fixes it.
- Dark matter: whether the surviving rule adds a nonlocal component that could act as dark matter (a falsifier, or state none).
- Clocks: the two-slope clock test with the year count from LAW-0383.
- Distance: the three-distance protocol and its origin-bias check.
- QFT: convergence of the surviving rule's propagator and state; the 26.6% SJ miss.
- Gauge and charge: transport through the surviving rule; the cancellation that hides charge.
- Particles and masses: the massive curved propagator; masses still supplied.
- Quantum measurement: purity of the weighted state for the surviving rule.
- Statistical mechanics: thinning as renormalization with ρ₀ fixed; the site-variance growth.
- Strong and nuclear: the octet threshold and the clock hypotheses, unchanged unless part 4 uses clock data.

Formal methods. Lean for the curved-patch integrals, the finite-prefix theorem and the degree-d stability conditions where they are polynomial; Z3 for the exact survivor count at each degree; Arb for stability roots and the curved amplitudes. Prove rather than sample wherever a closed form exists.

Statistics, the main tool. State results as distributions over Poisson orders; use Bayesian evidence across degrees; preregister the real-data decision rule in part 4 with its power.

New models. Compete, predictions first: link rule, sharp BD, smeared BD with thinning, and each surviving degree-d rule, scored with the parameter penalty.

Measurement ideas for scientists. The real-data test of part 4 and what new data would settle it; the three-distance blur experiment; the two-slope clock run.

Emergence check. Report the dimensionless-input ledger, and say whether time and distance need any supplied dimensionless number beyond ρ₀ as the unit.

Update calibration.md, predictions.md, the theorem ledger and the parameter ledger with the curved amplitudes, the survivor counts, the Friedmann test, the real-data outcome and the input ledger.
```
