# PROBE-0028 · result: light in moving water and glass against one invariant speed

**What this study is not.** It is not a test of the bridge between counts and energy records: the exponent that PROBE-0027 read drops out of a drag measurement. It is not blind: both agents knew the literature, and several values were seen before their mappings were written or revised (listed below). It is not the strongest test of its own question; bounds from astroparticle physics on one cone per species are far tighter. It is a retrospective comparison of published readings. **The experimenters' speeds and durations are in every reading, so this is a benchmark that uses them, not a derivation of time or distance.**

**What the rehearsal said, before any data, that it cannot see.** A speed scale in every apparatus that hides κ = 1.01, and κ = 1.01 if the ring readings are left out.

**Verdict of record (frozen scorer, run once): PASS. None of 8 scoreable primary readings lies beyond the frozen limit of 3.291.** Eleven primary readings were registered; three could not be scored because their papers could not be reached (quartz rods, Macek's ring, the 1988 resonator), not because they lack uncertainties.

**The pass is narrow where it matters.** The 1977 ring sits at **+2.89**, and the fitted value for all readings, κ = 0.99880 ± 0.00042, is that ring alone: 2.8 of its own σ below 1. At the frozen limit the interval is 0.9974 to 1.0002. Without that ring κ = 1.003 ± 0.005; without both rings 1.004 ± 0.008.

![Each reading against the claim](figure.svg)

## The question and the claim

- **Question:** when a medium moves, is the speed that composes its motion with the light inside it the vacuum speed of light, in liquids and solids alike?
- **Reading model:** A = a₀ − κ·a₁ − g·a₂, with κ = (c/C)², C the invariant speed of the composition rule, and g the weight of Lorentz's dispersion term. **Claim: κ = 1 and g = 1 for every medium, colour and apparatus, with no fitted number.**
- **Controls:** κ = 0 (the medium carries the light fully) and κ = n² (the invariant speed is the light's own speed in the medium).
- Frozen at `a16390b7`: protocol, design, register, calibration, scorer, rehearsal, both forecasts.

## Readings

| Reading | Class | A observed | A claimed | Total σ | z | κ from this reading |
|---|---|---|---|---|---|---|
| Fizeau 1851/59, water | tube | 0.7772 | 0.8138 | 0.0349 | −1.05 | 1.037 ± 0.035 |
| Michelson and Morley 1886, water | tube | 0.7725 | 0.8057 | 0.0356 | −0.93 | 1.033 ± 0.036 |
| Zeeman 1916, water, 450.0 nm | tube | 0.8355 | 0.8347 | 0.0134 | +0.06 | 0.999 ± 0.013 |
| Zeeman 1916, water, 458.0 nm | tube | 0.8317 | 0.8319 | 0.0113 | −0.01 | 1.000 ± 0.011 |
| Zeeman 1916, water, 546.1 nm | tube | 0.8056 | 0.8098 | 0.0122 | −0.35 | 1.004 ± 0.012 |
| Zeeman et al. 1920, flint-glass rods | rod | 0.7180 | 0.7168 | 0.0144 | +0.09 | 0.999 ± 0.014 |
| Bilger and Zavodny 1972, silica disc | plate in its plane | 1.1481 | 1.1509 | 0.0064 | −0.43 | 1.003 ± 0.006 |
| **Bilger and Stowell 1977, silica disc** | plate in its plane | 1.15209 | 1.15086 | 0.00043 | **+2.89** | 0.9988 ± 0.0004 |

- Every reading lies more than 20 of its σ from both controls.
- **The dispersion term:** four readings reject its absence (Zeeman at 458 nm, the flint-glass rods, both rings). At κ = 1 the fitted weight is g = 1.044 ± 0.016, again the 1977 ring.
- **By material:** liquids κ = 1.006 ± 0.009; glasses 0.9988 ± 0.0004. They do not differ (χ² 0.59, one degree of freedom).
- **With a free speed scale in each apparatus,** only Zeeman's three colours keep any leverage: κ = 1.13 ± 0.27. No constraint. The bound rests on each experimenter's own speed calibration, as both forecasts said.

## Forecasts, both on record before the freeze

| | Forecast | Outcome |
|---|---|---|
| Agent B | PASS if complete; fitted κ within 0.003 of 1; some reading rejects no dispersion; free speed scales leave an interval wider than ±0.1 | all four hold |
| Agent A | PASS given four usable readings in two classes; fitted κ within 0.005 of 1; at least one reading rejects no dispersion; a free scale removes the leverage | all four hold |

Neither forecast was blind, and both authors expected the pass. **Agreement of two forecasts made from the same literature is not independent evidence.**

## The three declared reading sets

| Set | 1977 ring | Verdict | Fitted κ |
|---|---|---|---|
| Of record: ratio to the paper's own Lorentz value | +2.89 | PASS | 0.99880 ± 0.00042 |
| Provisional rule of `cf7eb2b6`: review's index squared | +1.61 | PASS | 0.99934 ± 0.00042 |
| Silica index taken as already absolute, in reading and model | +2.89 | PASS | 0.99880 ± 0.00042 |

## Frozen sensitivities (set of record)

| Sensitivity | Verdict |
|---|---|
| Unlabelled uncertainties widened as probable errors | PASS |
| Leave one apparatus out | PASS for each, except **without the flint-glass rods: UNRESOLVED-INCOMPLETE** (one class left) |
| Water 5 °C warmer or colder; exterior taken as vacuum | PASS |
| Fused-silica index taken as already absolute | **FAIL-TRANSFER as printed by the frozen scorer, and not meaningful here** |

**About that last line.** The frozen scorer moves the model's index and leaves the reading alone. For a reading taken as a ratio to the paper's own calculated value the index sits in both, so the line shows a shift that is not real. This was declared in `inputs/mapping-notes.md` before any reading was transcribed, and the third set above is the honest version. **Under the provisional rule the same line is meaningful and also fails:** if Malitson's printed index were already absolute and the 1977 reduction had used 1.45707, that ring would sit at +4.4. So the verdict depends on which index the 1977 authors used. The evidence that they used the absolute index is that their printed Lorentz value, 0.54182, is reproduced to five figures by Malitson's index times that of air; that is one equation in two unknowns and makes it likely, not certain.

## Registered before Zeeman's values were read, after Lerche's 1977 critique

| Line | Verdict | Fitted κ |
|---|---|---|
| Without Zeeman's water | PASS (5 readings) | 0.99880 ± 0.00042 |
| Zeeman's uncertainties doubled | PASS | 0.99880 ± 0.00042 |

## After the score (`post-score/extras.json`); none changes the verdict of record

- Zeeman read against his own Lorentz shift instead of his no-dispersion shift: PASS, same κ.
- Flint glass by plate means (0.243 ± 0.006): PASS. Fizeau with the canal range 1.11 to 1.23, or with no allowance for the axis: PASS. Michelson and Morley with their own n²: PASS.
- **1977 ring at the authors' own "two sigma":** κ = 0.99918 ± 0.00042. Their abstract calls the difference 2σ; the figures it prints differ by 0.00058, which is 2.9 times the printed rms. The printed figures were transcribed.
- 1977 ring if the index was unconverted with a larger dispersion: κ = 0.99911 ± 0.00042.
- **That ring would be beyond the limit if its true 1σ were below 1.8 × 10⁻⁴** instead of the printed 2 × 10⁻⁴.

## What had been seen, and what was changed after seeing

- Before the freeze: the 1977 coefficient with its 1σ, the 1988 pooled agreement, Zeeman's quotation of Fizeau's shifts.
- Before its mapping was written: the 1972 abstract's numbers (its class was already on record).
- **Changed after seeing:** the 1977 ring's reading rule, from the review's index squared to the ratio to the paper's own Lorentz value. The change moved the reading from +1.6 to +2.9, away from the claim. Both are scored above.
- **Chosen after seeing:** for Zeeman's water, the route through his no-dispersion shift. The other route is printed above and gives the same result.
- Agent A read Zavodny's 1970 thesis for method only and located Zeeman's 1915 scan; its advice to keep the 1977 ring provisional with the index sensitivity is reflected in the three sets.

## Limits

- **One reading carries the bound.** Its authors did not claim a discrepancy at 2σ; at 2.9 of the printed rms this comparison does not either, but a reader should know how close it is.
- **Class R is one reading.** Without the flint-glass rods the frozen hierarchy returns incomplete.
- **Three of eleven registered readings were not reached,** and the other colours of Zeeman's water sit in a scan whose address needed the owner's approval. A reading added later is a post-score addition and will be reported apart.
- The tube readings rest on the ratio of axial to mean speed in turbulent flow: estimated by Fizeau, gauged by Michelson and Morley, measured optically by Zeeman. A published critique (Lerche 1977) calls Zeeman's measurements inconclusive; it was not read.
- Scans of the 1916 and 1920 papers are garbled; their tables were reconstructed by the fetch tool and checked for internal consistency, not against a clean copy.
- χ² is 2.7 for 7 degrees of freedom: the stated uncertainties are generous, so the test is weak everywhere except at the 1977 ring.

## Meaning, stated separately

- **For emergent time:** in these experiments the phase of light crossing moving matter is fixed by counts made in the matter's own frame, carried to the laboratory by one composition rule whose invariant speed equals the vacuum speed of light to about 1 part in 10³ in glass and 1 part in 10² in water. That is the half of the central-rule argument which says every carrier shares one relativity. **It does not show where that rule comes from, and it uses clocks to measure every speed.**
- **For emergent distance:** nothing. Tube lengths, plate thicknesses and radii come from rulers; the test takes an independent spatial calibration as given, as the campaign's rule says it must.
- **Both levels:** the readings (fringe and beat counts) are dimensionless; the scale that turns them into κ is supplied by each experimenter's ruler, clock and refractometer.

## Replay

`python3 post-score/replay.py <empty work dir>` from a clean copy: checks the plate formulas, the helper's self-test, the readings from the transcriptions, the three scores, the post-score file and the figure.
