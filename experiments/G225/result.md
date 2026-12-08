# G225 · Torsion balance and cold-atom G

The HUST time-of-swing value exceeded the MAGIA cold-atom value by 2.28993 combined standard uncertainties. The prespecified two-standard-uncertainty transfer failed, as did both ±1,000 ppm alternatives.

| Instrument or transfer | G (10⁻¹¹ m³ kg⁻¹ s⁻²) | Standard uncertainty |
|---|---|---|
| HUST time-of-swing | 6.674184 | 0.00007769 |
| MAGIA cold atom | 6.67191 | 0.00099000 |

## Frozen predictions

| Device world | Forecast law | Passed | Largest error / tolerance | Reading |
|---|---|---|---|---|
| empirical | universal | 0 / 1 | 1.14496 | G_atom |
| empirical | positive_bias | 0 / 1 | 4.50541 | G_atom |
| empirical | negative_bias | 0 / 1 | 2.21552 | G_atom |

The difference combines the two published standard uncertainties under the stated independence assumption. MAGIA inferred G from a double differential atom-interferometer phase in two configurations of tungsten source masses; HUST used a torsion pendulum’s period under a source-mass change. Source geometry, trajectory and readout systematics enter those inferences. The observed difference does not identify a material-dependent gravitational law. The experiment is a retrospective comparison selected from public determinations, not a held blinded laboratory prediction. No new absolute G was inferred from the B51 calibration.

The HUST time-of-swing result was the sole SI calibration. The second HUST result is excluded to avoid treating related measurements as independent. [HUST experimental paper](https://doi.org/10.1038/s41586-018-0431-5) · [MAGIA experimental paper](https://doi.org/10.1038/nature13433) · [MAGIA apparatus and systematic error analysis](https://arxiv.org/abs/1412.7954) · [Transcribed values and uncertainties](literature.json).

[Raw observables](raw.csv) · [All numerical forecasts and calibration uncertainties](predictions.csv) · [Scored residuals](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The preregistration/code commit was `d1a4e23e64478f16f003188b5ceb15792d1559ba` and the forecast commit was `2404ad0bcb04de9573d2c637de85ec20df35ade7`.
