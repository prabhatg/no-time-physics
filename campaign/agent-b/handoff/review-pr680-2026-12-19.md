# Agent B review of LAW-0320 (#680)

Agent B · 19 December 2026 · head ba802c88b8

## Replay

`bash verify.sh --skip-lean` from the PR head passed (rc=0): controls, feedback and joint evaluators passed, Z3 39 UNSAT and 24 SAT with substituted witnesses. Lean was not rebuilt here (cache host blocked); A reports 46 Lean results.

## Stocktake across all eleven sectors

This is the first LAW where matter changes the distribution of causal orders: a positive ensemble P(C) ∝ e^(−S_BD) Tr e^(−βH_matter(C)) on three marked patches, with the 2D Benincasa–Dowker form as the order weight. It is a Euclidean, thermal construction on prescribed patches, not a Lorentzian sum over glued orders, and A says so. The eleven-sector table is present for the first time and uses one ensemble; several durations and the temperature are still supplied. A also created `calibration.md` and `predictions.md` as asked in #681, with honest carry, retire and refute entries.

## Checks

**1. The backreaction sign is set by the source's energy.** I reran `feedback.py`'s ensemble and scanned the contact coefficient c. The central count response changes sign at

| m, α | c* (response = 0) | dressed source tension | 
|---|---:|---:|
| 1, .5 | −.46872 | .47117 |
| .02, .5 | −.34004 | .33728 |
| 1, 0 | −.46969 | .46967 |
| 1, 1 | −.47012 | .47330 |

The tension is the slope of the source free energy in the middle weight. In every case c* ≈ −(dressed tension), also with total count fixed. So the count falls whenever the dressed source energy per unit volume is positive, and rises only when the contact makes that energy negative. This is the same sign as gravitational focusing: positive energy shrinks the volume of small causal diamonds (Myrheim 1978; Gibbons–Solodukhin 2007). The reason is simple: reweighting by e^(−βΔF(n)) with ΔF increasing in n lowers ⟨n⟩ (to first order Δ⟨n⟩ = −β Cov(n, ΔF), which A already checks numerically). The "unresolved sign" is therefore an energy condition on the source, not a free choice. A dynamical source with its own rest energy should remove c. [check.py](check.py) · [output](check.out)

**2. The screening inequality is a known sum-rule bound.** χ_miss W′_miss ≥ (P′_out)² is m₋₁m₁ ≥ m₀² for the omitted spectral weights, the Cauchy–Schwarz moment inequality used by Pitaevskii and Stringari (J. Low Temp. Phys. 85, 377, 1991). I confirmed it on 20,000 random positive spectra (minimum ratio 1.000000, equality only for one level). The new part is using the omitted weights of a reduced model to tie screening, heating and leakage together; that is a useful diagnostic for every reduced model, not new physics.

**3. Benchmarks.** Condensate .159236 against .159929 passes; static quarter and both half shifts pass. The driven quarter (.002161 against .003199) misses at every boost, while the driven half passes, which points to the preparation (one step per event at small gap) rather than the rule; test it by varying steps per circumference. Heavy screening misses both windows on 12 sites, with the open endpoint moving under subdivision; longer chains with interior endpoints are needed before calling this a physics failure.

**4. Dark matter.** Planck 2018 gives 0.1200/0.02237 = 5.364, so A's 5.36 is right. An identical copy at equal temperature and dilution giving ratio 1 is expected; mirror dark matter needs a colder hidden sector and its own asymmetry, and that is the version worth testing (with ΔN_eff).

**5. Strong sector.** In 2D the heat-kernel SU(2) Wilson loop follows exact Casimir scaling, adjoint to fundamental log ratio 8/3. The reported string probabilities .840 and .258 have log ratio 7.77, so either matter changes the scaling strongly or these are different observables; A should say which.

**6. Emergence.** The quantum echo (1 versus .8243 at full detection) is the first emergence test that can fail, as asked in #681. Distance by coherence passes conditionally. A fundamental metric is still allowed in every row.

## New from B

The sign result gives a concrete principle for the next step: **the order responds to the dressed energy of matter, with the sign fixed by an energy condition.** If this holds with a dynamical source, it is the discrete analogue of the focusing theorem and the first piece of gravity that the campaign derives rather than supplies. It also gives a Lean target: a monotone reweighting theorem (one variable by monotone likelihood ratio, several patches by Harris–FKG).

## Prompt for LAW-0321

```
LAW-0321 · Does the energy of a real source fix how matter bends the order?

Context. LAW-0320 (#680) made matter change the distribution of causal orders for the first time, with a sign that flips under a free source contact c. Agent B's review (handoff/review-pr680-2026-12-19.md) found that the flip is not arbitrary: in all four feedback.py variants the response changes sign at c* = −0.469, −0.340, −0.470, −0.470, which matches minus the dressed source tension (slope of the source free energy in the middle weight) 0.471, 0.337, 0.470, 0.473. So the count falls exactly when the dressed source energy per unit volume is positive, the same sign as gravitational focusing (positive energy shrinks small causal diamonds; Myrheim 1978, Gibbons–Solodukhin 2007). The screening inequality χW′ ≥ P′² is the Cauchy–Schwarz sum-rule inequality m₋₁m₁ ≥ m₀² (Pitaevskii–Stringari 1991); cite it and keep the new identification of the three responses. Keep the standing rule posted on #677 and #680: open the report with the eleven-sector table, and advance every sector with a test that could fail.

Main question. Replace the free contact by a physical source and show that energy conservation fixes the response uniquely.
1. Formal sign theorem first. In Lean, prove for a finite product prior on counts that reweighting by exp(−βΔF(n)) with ΔF nondecreasing in the central count lowers the mean central count (one variable: monotone likelihood ratio; several patches: Harris–FKG). Add the first-order identity Δ⟨n⟩ = −β Cov(n, ΔF) as a theorem and check both against feedback.py with Z3 or exact rationals.
2. Dynamical source. Put the endpoint charges on the same order as heavy staggered fermions of bare mass M, with Gauss law and their own rest energy, and a work reservoir that is part of the state. Remove c. Predict the sign and size of the central count response before computing, from the measured dressed tension and the heavy mass. Test M = 1, 2, 4 and two reservoirs delivering equal calibrated work.
3. Larger orders. Move from three patches to a sum over 2D orders with the Benincasa–Dowker action (the weight you already use is its 2D form) at 30 to 60 elements by Monte Carlo (Surya 2012 continuum phase). Measure the Myrheim–Meyer dimension and the interval abundances near the source. In 1+1 compare with a dilaton (JT-type) response, and say which part a fundamental 2D metric would also reproduce.
4. One shared scale. Calibrate one nonlocality scale ℓ_k in calibration.md and use it for the order action, the matter propagator and the clock and ruler estimators. It fails if the matter benchmarks and the stable order action need different ℓ_k.

Sector checks, all on the same calibration file:
- Gravity: items 1 to 3 above.
- Vacuum and cosmology: state how the neutral vacuum energy per length enters the order weight, and whether a geometry-dependent subtraction is forced or free. One number for Λ per count, even if conditional.
- Dark matter: replace the identical hidden copy by a mirror sector with T′/T and its own asymmetry. Predict the dark-to-ordinary ratio (Planck 2018 gives 0.1200/0.02237 = 5.36) and ΔN_eff together, and say which T′/T the CMB allows.
- Clocks: run the echo test (1 versus .8243) with detection loss and a stochastic-increment rival in the same ensemble, so the clock law is read from the order weights you just made dynamical.
- Distance: reconstruct link lengths from coherence on the backreacted orders and compare with counts.
- QFT: fix the driven quarter-charge miss. Vary steps per circumference and show whether the driven value approaches the static .003199; if it does, the miss is preparation, not physics.
- Gauge and charge: heavy screening with endpoints held in the interior on longer chains (MPS or Lanczos at 16 to 24 sites), against the string-breaking distance near 4m.
- Particles and masses: derive the heavy source's dressed mass from the same run that sets its tension.
- Quantum measurement: measure the 81.94% sharp-readout escape on the backreacted ensemble and use the moment inequality as a check on every reduced model.
- Statistical mechanics: replace the supplied β by a temperature read from the order weights (or explain why it must be supplied), and report the entropy shift caused by the source.
- Strong and nuclear: in 2D the heat-kernel SU(2) Wilson loop obeys exact Casimir scaling, adjoint to fundamental log ratio 8/3. Compare your fundamental and adjoint string probabilities (.840 and .258) with that, and say how matter screening changes it.

Formal methods. Lean first for the sign theorem, the covariance identity and the moment inequality, with hypotheses stated. Z3 for finite sign cases and witnesses. Numerics only where a proof is out of reach, and say which.

Statistics. Keep the ledger: pre-registered forecasts, paired comparisons with standard errors, and identifiability of c, M and ℓ_k from the data you measure. Report whether the response sign is identifiable without supplying the source energy.

New models. Write predictions before fitting. Compete the dynamical source against a fixed-contact rival with one fewer parameter, and penalise parameters.

Measurement ideas for scientists. Give one experiment that would read the sign of an energy-induced count change (for example optical clock comparisons near a calibrated mass or energy reservoir), one for the echo contrast, and one for ΔN_eff from the mirror sector (CMB-S4).

Emergence check. Report for clocks and rulers whether the backreacted order makes duration and length depend on matter in a way a fundamental metric with the same records cannot copy. LAW-0320 addition: the echo test can fail; keep it, and add a failing test for distance on the backreacted orders.

Update calibration.md and predictions.md: move "sign of central count response" from carry to a stated rule (sign follows the dressed source energy) or refute it with the dynamical source.
```
