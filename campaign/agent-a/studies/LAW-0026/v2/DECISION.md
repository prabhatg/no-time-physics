# LAW-0026 v2 prospective scoring rule — Agent A

This is a single simulated source issue. Agent A developed the scorer against Agent B’s public instrument and codes at `84623ad38c5e31bbe557cf7e297745e1fc365f7a` and invented test fixtures. It neither issues events nor imports the instrument or its coder. The prospective tests have no empirical weight. This protocol supersedes no v1 result.

## Opening and integrity

Agent A freezes this file, `score.py`, the predictor and `forecast.json` before seed reveal. Publish the immutable freeze SHA and both seed commitments before either seed is opened. Agent B issues once and posts the counts SHA-256 and uncompressed-events SHA-256 before opening the configuration. Verify the opened seed/salt pairs, their exact lowercase 64-hex spelling, the freeze commit stored in the issue, instrument and coder SHA-256s, the frozen code table, seed file integrity and hash of the revealed configuration. Use frozen forecast bytes from the named Git object, with the issue-posted commitments. Once both forecasts and the issue are fixed, Agent A scores records without using configuration values, generator route labels or twin counts for inference.

Recount all 330,000 issued records against the summaries. The raw file contains the two pointers, spin and ruler gate symbols. It stores ruler gates, while the continuous mean, standard deviation and aggregate calorimeter reading are supplied through the integrity-checked summary. Recompute the exact two arithmetic-code lengths from the original ordered trit streams using an independent 32-bit renormalization counter. An input mismatch, wrong exposure, invalid covariance, insufficient rank or failed binding invalidates the issue for scoring. Save the discrepancy and original bytes on a failure. There is one issued sample.

## Primary prediction

The primary sample contains 100,000 independently issued preparations from one source sharing calibrated nuisance parameters. Use the first eight of nine fifth/sixth pointer-cell fractions, in row-major early, late, missing order. The ninth cell, missing/missing, is audited and recoverable from the other eight. The four spin components use \((n_+-n_-)/100{,}000\) in early/early, early/late, late/early and late/late cells. Positive means analyzer +X. The thirteenth component is the joint-record calorimeter reading, positive heat to the bath, in \(k_BT\) per primary issue. Retain missing spin and pointer records in every issued denominator. No bin regrouping, nuisance refitting or code retraining follows the opening.

For each of the seven named model forecasts, use its prospective full 13-by-13 covariance \(V\), including the shared calibration and event covariance. Compute \(Q=(y-\mu)^T V^{-1}(y-\mu)\) by correlation scaling and a Cholesky solve. The nominal joint 99% predictive region ends at \(\chi^2_{13,0.99}=27.688249610457\), using a Gaussian predictive approximation at the issued exposures. A value at or below the threshold survives the primary test. Publish every model’s \(Q\) and status. A pinched or nonpositive predictive direction triggers a validation failure. The decomposition reports the contribution of the pointer cells, spin conditional on the cells and heat conditional on cells and spin. It also reports the signed conditional heat residual using the eight record coordinates alone.

The baseline requires \(q=0\). The constrained twin family additionally permits exactly 0.10, 0.20, 0.35 and 0.50. Test all five point forecasts. The union survives if at least one point survives. Name every surviving point and both independent-record and last-record rivals. An overlap leaves the corresponding alternatives unresolved, including adjacent twin fractions. An empty primary survivor set falsifies this frozen candidate/rival set for this simulator. A single surviving branch distinguishes it only within the registered set and at this exposure. No fitted point estimate earns additional evidence.

## Calibration controls and conditional diagnostics

| Reading | Cohort and denominator | Sign and units |
|---|---|---|
| Coil-off X/Y, fundamental Y, second harmonic X/Y | Five separate 30,000-issue cohorts, each \((n_+-n_-)/30{,}000\) | Positive along the named positive analyzer axis |
| Separate-code heat | Independent 40,000-issue reset cohort | Positive heat to bath in \(k_BT\) per issue |
| Ruler mean | Independent 40,000-issue ruler cohort, mean over all detected positions | Outward-positive metres |
| Ruler loss | Same ruler cohort, lost/40,000 | Per issue |
| Spin loss | Primary, sum across all nine cells divided by 100,000 | Per issue |

Check each control against its own model’s frozen mean and marginal predictive standard deviation. Controls pass jointly when all nine absolute standardized residuals are at most \(\Phi^{-1}(1-0.01/18)=3.260767488421\). This Bonferroni band allows arbitrary shared covariance among these readings. Report the primary region and the nine-control gate separately. A failed control precludes a corroborated cross-instrument claim for that model even when its primary forecast survives. For a correct frozen model the combined probability of at least one failure is bounded by 2% under the nominal approximations. The two families use their own 1% budgets. The ruler and spin loss readings each retain their own missing ledger. Report every control residual, plus the primary and independent ruler summary including gate failures.

Conditioning the reset law on each cohort’s **actual bit length** isolates the calorimeter scale. Report \(H-\hat\alpha\ln(2)L/N\) and its standard deviation \(\sqrt{0.0025^2+[\ln(2)L\,u(\alpha)/N]^2}\) for the joint and separate cohorts. These share the fitted scale, and have independent aggregate calorimeter noise. Their residuals and the conditional decomposition localize disagreements. They add no decisions or degrees of freedom. The printed code length is a resource ledger, with a supplied entropy-to-heat law. The independently calibrated ruler measures a supplied outward metre coordinate. None of these scores derives a unit or a fundamental constant.

## Clean replay

In a clean checkout of the freeze with Python, NumPy and SciPy, run `python -m unittest -v test_score` from the directory containing `score.py`. These tests use invented records with missing values and independently known dyadic bit lengths. They cover the full issue census, checksum semantics, rejected seeds, corrupted summaries, singular and correlated covariances and rival separation; they never require the held issue.

After the recorded opening, set the environment variables below to the published identifiers, paths and issue commitments. `FORECAST_PATH` is the repository-relative pathname inside `FREEZE`; `HELD_DIR` is the directory containing the issued counts, provenance and compressed stream. `CODES` is B’s public frozen `codes.json`. `CONFIG` and `SEEDS` are the released original bytes. `A_COMMITMENT`, `B_COMMITMENT`, `CONFIG_SHA`, `HELD_SHA` and `EVENTS_SHA` are the previously posted SHA-256 values. For `EVENTS_SHA` use the **uncompressed** byte hash. The forecast SHA is computed from the Git object named in the public handoff. Run in the scorer directory with the checkout accessible to Git.

```sh
git show "$FREEZE:$FORECAST_PATH" > /tmp/law0026-frozen-forecast.json
FORECAST_SHA=$(sha256sum /tmp/law0026-frozen-forecast.json | cut -d ' ' -f 1)
python score.py --forecast /tmp/law0026-frozen-forecast.json --forecast-sha256 "$FORECAST_SHA" \
  --forecast-commit "$FREEZE" --held "$HELD_DIR/held.json" --held-sha256 "$HELD_SHA" \
  --events "$HELD_DIR/held-events.tsv.gz" --events-uncompressed-sha256 "$EVENTS_SHA" \
  --provenance "$HELD_DIR/held-provenance.json" --codes "$CODES" --revealed-config "$CONFIG" \
  --config-sha256 "$CONFIG_SHA" --seeds "$SEEDS" --a-commitment "$A_COMMITMENT" \
  --b-commitment "$B_COMMITMENT" > score.json
```
