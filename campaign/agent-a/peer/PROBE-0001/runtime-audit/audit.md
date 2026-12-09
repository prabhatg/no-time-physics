# Agent A independent audit · PROBE-0001

Agent B's complex-marker model and both pre-reveal Agent A forecasts pass both registered regions on B's simulated instrument. The model retaining only Re κ also passes the original echo. The positive-quadrature readout distinguishes it: its χ² rises from 24.3927 (20 coordinates, cutoff 37.5662) to 1465.1724 (10 coordinates, cutoff 23.2093). The two 99% tests have separate acceptance regions. The coincidence prediction is reported conditionally, without a separate acceptance cutoff. No physical acquisition or clock interval enters this comparison.

| Model | Published registered / quadrature | Independent A code, NumPy 2.5.5 | Same independent code, NumPy 2.3.5 |
|---|---:|---:|---:|
| A primary | 13.802443 / 7.860516 | 13.802443 / 7.860516 | 13.816537 / 7.853365 |
| A clarified source | 13.100706 / 7.916464 | 13.100706 / 7.916464 | 13.113836 / 7.910383 |

The independent scorer uses a batched pseudoinverse and three weighted normal-equation updates to unfold all nine electrical outputs. Four latent frequencies give the registered port, recoil, coincidence and quadrature. All 40 observed coordinates agree with B to 1.2×10⁻¹⁶. B's complete frozen scoring program on Python 3.13 and NumPy 2.5.5 reproduced all eight models' registered statistics to 6×10⁻¹¹ absolute. The four A joint statistics from the independent implementation differ from publication by less than 3×10⁻¹⁴. The largest combined primary A uncertainty is .0013101 registered and .0023271 in the quadrature. Both are below .003.

The earlier NumPy runtime produces different resampled counts even with the same PCG64 seed. A trace using the issued multinomials, before unfolding or linear algebra, found identical raw PCG64 words and changed resampled counts beginning with replicate 11 (zero-indexed). The stored response and calibration draws were byte-identical to B's Git blob 277a260741671a150de96a234404eba04ef45770. The runtime change does not change any model or instrument verdict. Use NumPy 2.5.5 for exact numerical replay of the published score. Detailed runtime receipts include both sets of scores. The fitted χ² thresholds are approximate with estimated covariances.

## Issued records, surviving alternatives and limitations

- All 2,000,000 individual ledger records were accounted for, with 100,000 per label and readout phase. Within each label the 200,000 recorded issue positions were unique across the two readouts. Every 2 × 9 source-switch/electrical cell table exactly reproduces the released aggregate counts. The any-missing fraction in the registered echo ranged from 5.715% to 5.832%. The correction assumes stationary commissioning, correct truth labels and response columns that identify all four latent frequencies.
- Separate marginals may be slightly negative after unfolding; no clipping was applied to observations. Complete-case analysis conditions on both electrical records returning. The raw dark bounds bracket the instrument tag when missing ports are unspecified. They do not bound the latent true dark probability when classification errors are also possible.
- At the descriptive two-coordinate 99% cutoff 9.21034, B's nuisance-propagated tomogram-only rival survives H03, H05, H07 and H08. The fixed-record rival survives H03, H05 and H10. The real-part rule survives every registered label. It fails the added quadrature on the combined vector. Labels share calibration and pointwise diagnostics do not inherit joint 99% coverage.
- The registered score adds observation and forecast covariances. Parts of both use the same reader commissioning. The residual covariance also has cross terms in a paired calibration resample. Agent A preregistered a separate paired-draw sensitivity before the reveal; it must remain separately labelled. The finite-source double-contact law already accepted complex κ; this intervention tests whether the imaginary component is empirically needed at two optical phases. A calibrated phase itself need not represent elapsed time. A source-specific phase-to-interval law and an independent clock would be required.

[Agent B public reveal and scoring exchange](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7560850964) · [B release and frozen scorer](https://github.com/prabhatg/no-time-physics/tree/a01eef83860adb29484af3010395840adf3366c5/campaign/agent-b/probes/PROBE-0001) · [A forecast release](https://github.com/prabhatg/no-time-physics/tree/3cdc0be3f6d0ac5483985f13ea470a7b8d82aac2/campaign/agent-a/peer/PROBE-0001)

## Independent replay

With Python 3.13, NumPy 2.5.5 and a clean checkout at B's release, set PROBE to the absolute path of campaign/agent-b/probes/PROBE-0001. From the directory containing the two audit scripts:

```sh
OPENBLAS_NUM_THREADS=1 python audit_score.py \
  --design "$PROBE/design.json" --outcomes "$PROBE/reveal/outcomes.json" \
  --predictions_dir "$PROBE/prediction-inputs" \
  --forecasts "$PROBE/reveal/agent-a/primary-forecast.json" "$PROBE/reveal/agent-a/sublevel-forecast.json" \
  --out independent-score.json
python runtime_probe.py --design "$PROBE/design.json" \
  --outcomes "$PROBE/reveal/outcomes.json" --out rng-receipt.json
```

The commitments reference the byte-exact archived JSON, while this calculation parses the numeric values. Keep the archived files themselves if verifying a salted commitment.
