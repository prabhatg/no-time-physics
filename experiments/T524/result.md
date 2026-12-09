# Two contact orders with equal pump counts leave different terminal phase-reader responses

The terminal reader can retain which noncommuting pump was last even though pump counts agree. First terminal port 0.248639 ± 0.002828, candidate 0.246914, rival 0.230453.

| Train | Readout | Seen | SE | Candidate | Rival | Allowed error |
|---|---|---:|---:|---:|---:|---:|
| xy-read-x | port | 0.248639 | 0.002828 | 0.246914 | 0.230453 | 0.011311 |
| xy-read-x | top | 0.558376 | 0.003279 | 0.554184 | 0.543210 | 0.013115 |
| xy-read-x | both | 0.139243 | 0.002261 | 0.137174 | 0.115226 | 0.009044 |
| xy-read-x | cov | 0.000409 | 0.001405 | 0.000339 | -0.009958 | 0.005620 |
| yx-read-x | port | 0.226998 | 0.002739 | 0.230453 | 0.246914 | 0.010958 |
| yx-read-x | top | 0.539413 | 0.003288 | 0.543210 | 0.554184 | 0.013152 |
| yx-read-x | both | 0.116454 | 0.002094 | 0.115226 | 0.137174 | 0.008377 |
| yx-read-x | cov | -0.005992 | 0.001370 | -0.009958 | 0.000339 | 0.005480 |
| xy-read-y-quarter | port | 0.116752 | 0.002097 | 0.115226 | 0.123457 | 0.008387 |
| xy-read-y-quarter | top | 0.563223 | 0.003276 | 0.567901 | 0.556927 | 0.013102 |
| xy-read-y-quarter | both | 0.057440 | 0.001518 | 0.057613 | 0.068587 | 0.006073 |
| xy-read-y-quarter | cov | -0.008317 | 0.001056 | -0.007824 | -0.000169 | 0.004223 |
| yx-read-y-quarter | port | 0.122534 | 0.002141 | 0.123457 | 0.115226 | 0.008564 |
| yx-read-y-quarter | top | 0.554039 | 0.003281 | 0.556927 | 0.567901 | 0.013125 |
| yx-read-y-quarter | both | 0.068070 | 0.001644 | 0.068587 | 0.057613 | 0.006574 |
| yx-read-y-quarter | cov | 0.000181 | 0.001064 | -0.000169 | -0.007824 | 0.004257 |
| bisector-null | port | 0.195833 | 0.002594 | 0.199478 | 0.199478 | 0.010376 |
| bisector-null | top | 0.540009 | 0.003288 | 0.537901 | 0.537901 | 0.013151 |
| bisector-null | both | 0.103741 | 0.001991 | 0.104609 | 0.104609 | 0.007962 |
| bisector-null | cov | -0.002010 | 0.001295 | -0.002690 | -0.002690 | 0.005180 |
| identical-pumps | port | 0.144770 | 0.002298 | 0.144033 | 0.144033 | 0.009193 |
| identical-pumps | top | 0.501020 | 0.003293 | 0.502058 | 0.502058 | 0.013172 |
| identical-pumps | both | 0.070621 | 0.001672 | 0.069959 | 0.069959 | 0.006687 |
| identical-pumps | cov | -0.001912 | 0.001149 | -0.002354 | -0.002354 | 0.004597 |

The two phase readers use independent trains from the same specified source ensemble. The sector phases, axes, partial-trace model and spatial pointer marks are inputs. This does not establish autonomous clock rates or an absolute elapsed interval.

See scores.json for each missing-return count and joint covariance. Forces deflecting the final reader were calibrated at 32 ADC counts per level; bounded centroid noise at ±3 counts cannot cross the level boundary. All acquisitions are simulations.
