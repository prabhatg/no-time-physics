# G235 · A neutron spectral clock compared with local gravimetry

Classical Grenoble gravimetry and the published gravity fit from neutron mirror resonances differ by 1.451 combined standard deviations. A 2% passive-response shift at fixed neutron action misses by 3.218σ. A 4% reduction in neutron action at fixed passive response misses by 3.363σ.

| Instrument | Acceleration (m/s²) | Standard uncertainty (m/s²) |
|---|---|---|
| local_meter | 9.80507 | 2e-05 |
| neutron_Rabi | 9.866 | 0.042 |

## Frozen numerical comparisons

| Device world | Forecast | Within criterion | Largest error / threshold | Reading |
|---|---|---|---|---|
| empirical | action_minus_4pct | 0 / 1 | 1.68164 | effective_g |
| empirical | degenerate | 1 / 1 | 0.72536 | effective_g |
| empirical | passive_plus_2pct | 0 / 1 | 1.60918 | effective_g |
| empirical | universal | 1 / 1 | 0.72536 | effective_g |

For these levels, the effective gravity prediction is proportional to (m_g/m_i)/√(ħ_n/ħ_ref). Setting the two ratios to 1.02 and 1.02² gives exactly the same prediction as the universal law. This instrument constrains the combination. Separating the factors would require, for example, an independent neutron recoil/action measurement with a separate momentum standard. The two published line frequencies derive from the reported gravity fit and were not assigned independent statistical weight. The experiment was published before selection; this is a retrospective cross-instrument comparison.

The empirical comparison uses the neutron fit and independent local classical value quoted by Cronenberg et al. The synthetic spring-meter slope has no role in these SI predictions. [Journal article](https://doi.org/10.1038/s41567-018-0205-x) · [Author manuscript with both accelerations and errors](https://arxiv.org/abs/1902.08775) · [Transcribed data](empirical.json).

[Physical assumptions and registered tests](protocol.md) · [Raw instrument readings](raw.csv) · [Numerical forecasts](predictions.csv) · [All scores](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The protocol/code freeze was `66aa3d9b218d25b4c5a45a12fe3a3d9eec0c9314` and the numerical forecast commit was `b34544de4c9b0a055f4a0679a4cf02defd687d21`.
