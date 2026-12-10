# Preserved forecast-metadata error

The frozen `forecast.json` lists three convenience values under `observed_99_halfwidths_khz`: 40.111, 21.292 and 24.845 kHz. Those values do not reproduce the protocol's stated rule or the separately frozen executable scorer.

Using `2.5758293035489004` times the published statistical and thermal-systematic uncertainties in quadrature, the executable scorer returns 22.7224355 kHz for F7-F5, 11.8467147 kHz for F3-F1 and 19.3687292 kHz for F5. The original file remains unchanged. This note is post-score.

The defect does not change the registered decisions. The full-harmonic band overlaps the observation with either width. Zero is excluded with either width. The reversal control overlaps its null band with either width. The error is nevertheless material to interval reporting and must not be silently corrected in the prospective history.
