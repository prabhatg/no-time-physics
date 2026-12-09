# Denominators for B158–B177

All 100 numbered studies are represented in the [machine-readable ledger](../supplements/B177-accounting/denominators.json), with counts for every study and batch. Their units include individual receiver records, enumerated histories, deterministic detector issues, normalized ensemble weights, and a previously published astronomical fit. Adding these quantities would give a total with no common physical interpretation.

## Primary records

| Batches | Counted unit | Issued | Returned | Missed | Record exhausted |
|---|---|---:|---:|---:|---:|
| B158–B161 | Simulated instrument preparations, including control rows | 240 | 190 | 30 | 20 |
| B162–B164 | Case/port cohorts | 360 | 120 | 120 | 120 |
| B162–B164 | Enumerated source histories inside those same cohorts | 2,001 | 667 | 667 | 667 |
| B165–B167 | Finite-receiver study/case rows | 120 | 90 | 15 | 15 |
| B168–B170 | Deterministic simulated detector issues | 622,592 | 594,472 | 16,720 | 11,400 |
| B171–B173 | Normalized probability mass, counting each shared preparation once per batch | 22 | 9.216294 | 5.511416 | 7.272290 |
| B171–B173 | Probability mass summed across the five readouts of each preparation | 110 | 46.081469 | 27.557082 | 36.361450 |
| B174–B177 | Simulated instrument configurations across 19 IDs | 152 | 131 | 2 | 19 |
| B177 G532 | Previously measured pulsar system, primary published fit | 1 | 1 fit available | — | — |

The 512 single-status simulated study/case rows across B158–B161, B165–B167 and B174–B177 include 411 returns, 47 misses and 54 exhausted records. In B159–B160 ten of the 20 misses came from a physical home crossing after the detector gate. The other ten came from the relay control. The ineligible physical crossings can have evaluator traces but have no registered reading.

The three causal-history batches contributed 411, 1,470 and 120 histories respectively. Word and path multiplicities describe an enumeration. Some studies inspect distinct instruments or interventions on a shared word or avalanche. T435 and T436 have common intact source settings; their terminal and intermediate readouts differ. G498 adds a loaded ruler. The integer counts and supplementary termination argument share these preparations.

B168–B170 used 4,096 deterministic quantile issues per detector profile. T448, T449, G510 and G512 each have two profiles per setting. Of the 594,472 returned issues, 192,867 were accepted positive and 401,605 accepted negative, with zero vetoes. The reciprocal appearance comparison in T449 actually issued its paired detector profiles. Its algebraic analysis and the separate T445 color-algebra calculation add zero detector issues.

Within each of B171, B172 and B173, the five instruments use the same respective seven, seven and eight normalized preparation ensembles. The audit verifies agreement of their three outcome masses by preparation. The five numerical channels or reports per preparation do not generate five new random samples. The G532 reanalysis uses one marginalized timing interval from one pulsar system. Two later noise-model bounds on the same system contribute sensitivity checks. No new arrival times were obtained.

**T459 first-event follow-up.** A separately registered stopping rule applied to ten normalized preparations yielded 6.142574 mass of recorded exchanges, 0.849310 of termination without exchange, 1.105169 missed and 1.902948 exhausted. Its 70 scalar output channels comprise seven readouts per preparation. It is separate from both versions of the B171–B173 mass total above.

## Unnumbered evidence

The optical calibration supplement reanalyzes 38 published ratios from ten clocks. Nine calibration edges generate forecasts for 29 closure observations. Shared ratio and calibration uncertainties induce covariance. Neither the covariance audit nor its alternate diagonal treatment adds an independent optical campaign.

The field-to-gravity supplement reuses G507's observed tag weights and link energies. Ten constructed shell configurations yield eight returns, one missed return and one exhausted recorder. The branch table has 18 rows, including zero-weight or unobserved branches, and the output has 40 sensor rows. This transfer adds zero electric-link shots. The associated exact algebra and solver checks add zero gravity measurements.

## B158 refinement at the controlled speed

T420's eight returned rows at **v = 0.6** provide two finite-packet measurements at each of four spacings. The table uses the primary phase difference B−A after each species' independent finite-packet rest calibration. The two widths are physical envelope scales in the same length units. The controls at zero speed and 0.3, and the cases with unavailable records, do not enter this comparison.

| Site/step spacing | Published ideal monochromatic gap | Measured gap, width 12 | Measured gap, width 24 |
|---:|---:|---:|---:|
| 1 | −0.066614662411 | −0.063961206832 | −0.065760100226 |
| 1/2 | −0.011837205515 | −0.009155350638 | −0.010970461494 |
| 1/4 | −0.002765875118 | −0.000088367866 | −0.001898971237 |
| 1/8 | −0.000680375518 | +0.001995716794 | +0.000186484574 |

At spacing 1/8 the width-12 difference exceeds zero by more than the registered 0.0002 tolerance. The width-24 difference is within 0.0002 of zero, while exceeding the ideal forecast by 0.00086686. At spacing 1/4 the width-12 difference also lies within 0.0002 of zero. All eight controlled finite-packet readings differ from the corresponding plane-wave forecasts by more than 0.0002. The frozen finite-packet forecasts reproduce their own position-space observations to within 3.8 × 10⁻¹⁴ across all ten readable holdouts. The data distinguish the measured finite instrument from the monochromatic limit without inferring a physical lattice scale.

**Provenance of the ideal comparison.** T379 previously measured the spacing-1 single-mode comparison. B157 published theoretical ideal-reversal forecasts for the three smaller spacings. T420 carried the published forecast CSV forward; its detector actually propagated finite packets. For this accounting supplement, [ideal_walk.py](../supplements/B177-accounting/ideal_walk.py) independently tunes each single-mode momentum using the numerical right-minus-left current, propagates the two-component unitary through both legs, and measures successive phase increments along the moving reference. Its four **post-score numerical checks** agree with the published A rate, B rate and gap to within 2 × 10⁻¹². They add no detector preparations to T420 and are not four prospectively acquired monochromatic experiments. The JSON retains the archival predictions, post-score comparator and separate T420 A/B rates for each width.

## Reproduction

From the root of a full project checkout containing the B177 supplements, run

```sh
python3 supplements/B177-accounting/audit.py . --output /tmp/B158-B177-denominators.json
```

The program reads the original CSV/JSON ledgers and recomputes the supplementary unitary comparison. It requires the Python standard library only. The saved report is [denominators.json](../supplements/B177-accounting/denominators.json).

[Download the audit programs and companion files](../supplements/B177-accounting/README.md)
