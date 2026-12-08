# Can an irregular event network predict a passive clock’s reunion reading?

**Yes, to finite precision when the events used as a reference sample spacetime uniformly.** A predictor read only causal dependencies and event counts along the recorded traveler and home paths. On twelve 0.8c out-and-back trips, its first prediction for each trip agreed with both the passive matter clock and the digital light clock within 1%. With sixteen independent observations of each flight, 191 of 192 predictions met that threshold at the primary density. The largest miss was 1.022%.

Making extra events only along the traveler’s corridor gave a different outcome. The predicted ratio rose by about 31% while the actual clocks and their trip were identical. An exact construction below explains why tracking clock rates from dependencies requires information about what the counted events represent.

## Blind prediction and independent readings

The old active support and drag bath are absent. A material mirror receives local packet kicks, neighbors store elastic energy, and local contact converts vibration energy into internal heat. The traveler coasts near +0.8c, reverses, and coasts near −0.8c. Home has an identical heated clock. The raw matter registers count same-direction meetings of the two layer centers. The transverse light registers count completed two-leg returns. Both run to a genuine reunion of the material markers.

First we ran the packet-driven apparatus with the crossing register disabled and without evaluating the flight light returns. The observer received the identities of the two paths and the anonymous causal relations linking witness events to their path markers. The ratio calculation used no speeds, numerical coordinates, elapsed intervals, readout phases, or sampling-rate input. We sealed 1,720 predictions covering the primary observations, alternative routes, carrier resolutions and controls. We then enabled both instruments and replayed the flights. Separate stationary calibration was allowed for predicting absolute cycle counts. This predicts the readings conditional on the two observed paths; forecasting the route itself from the initial beam is a separate question.

In one longitudinal dimension, the spacetime area between causally related markers is proportional to the square of their straight-path proper length. We split each path into 48 pieces, counted the witnesses between the ends of each piece, and added the square roots of those counts. Dividing the traveler’s sum by the home sum removes a common sampling rate. A single interval from launch to reunion would always give one because both clocks share those endpoints. The intermediate dependencies carry the information about which way the traveler went. For the connection between causal order, counting and geometry see [Sumati Surya, *The causal set approach to quantum gravity*](https://arxiv.org/abs/1903.11544).

| Primary 0.8c runs | Gentler reversal | Tighter reversal |
|---|---:|---:|
| Physical flights | 6 | 6 |
| Independent witness draws per flight | 16 | 16 |
| Mean network prediction | 0.70596 | 0.69841 |
| Mean traveler/home ratio, matter | 0.70475 | 0.69714 |
| Mean traveler/home ratio, digital light | 0.70462 | 0.69702 |
| Predictions within 1% of both | 96/96 | 95/96 |
| Worst discrepancy against either clock | 0.886% | 1.022% |

All 96 paired observations correctly ranked the gentler trip above the tighter one. In the first gentler example the predicted ratio was 0.705448, with measured ratios of 0.704669 for matter and 0.704522 for light. A separate rest calibration predicted 802.78 material cycles at reunion and the material phase reached 800.84, or 800 completed ticks. Across all 192 primary observations, the mean absolute error was 1.96 cycles and the largest was 5.88. Only 28 predictions gave the exact completed integer tick count. The experiment resolves relative rates much more reliably than the last individual tick.

## Sampling, curvature of the path, and actual route changes

The following levels are nominal populations for a reference diamond whose rest-frame diagonal is 1,800 model units. Shorter or longer flight diamonds have proportionally different areas. The calibration for absolute readings uses a separate 256-unit diamond.

| Uniform witness sampling | Within 1% of both clocks | 95th percentile of error | Worst error |
|---|---:|---:|---:|
| 1 million | 164/192 | 1.421% | 1.971% |
| 4 million | 191/192 | 0.704% | 1.022% |
| 16 million | 192/192 | 0.501% | 0.686% |

An independent route check held the coast speed at 0.8c and changed the coast lengths for the specified envelopes. On the shorter-coast test the mean prediction was 0.73564 against 0.73342 for matter and 0.73348 for light. On the longer-coast test it was 0.67591 against 0.67475 and 0.67456. The original predictor passed all sixteen observations of a 0.60c flight and ten of sixteen on an added 0.88c flight. Straight chords cut across a rapidly bending path. Excessively fine segmentation, on the other hand, creates small or empty counting regions.

We tested that explanation on **six further blind flights**, two each at 0.80c, 0.88c and 0.90c. On the same dependency records we compared the original estimator with a second one fixed in advance for these new flights. The second combines the 24- and 48-piece length sums to remove the leading chord error and applies the leading square-root Poisson correction. The thresholds and material registers stayed the same.

| Fresh higher-speed series | Original, 48 pieces | Corrected estimate |
|---|---:|---:|
| Middle density, predictions within 1% of both clocks | 78/96 | 94/96 |
| High density, predictions within 1% of both clocks | 81/96 | 96/96 |
| Worst error at high density | 1.372% | 0.832% |

## Where the inference fails

We doubled the number of sampled witnesses in a band away from the home path. Every physical trajectory and every clock reading stayed fixed. All 192 uncorrected predictions failed, and the mean relative error against the material clock was +31.05%. If the added witnesses were distinguishable, counting the original population recovered exactly the original predictions. That requires an identifiable reference population.

There is also an exact ambiguity without any simulation noise. Choose null coordinates between (0,0) and (1,1), keep home on the diagonal, and let the traveler reverse at (9/10,1/10). In the first flat metric the geometric reunion ratio is 3/5. In a second interpretation map each null label s to 4s below 1/2 and to s+3/2 above it, and take the ordinary flat metric in the new labels. Every causal dependency is identical, home is still straight, and the traveler’s path length becomes 41/30 against 5/2 for home. Its ratio is **41/75**. Uniformly sampled events in the second metric can be reproduced by position-dependent sampling in the first. An observer given only that order and an unknown sampling law cannot choose between the two. This is an exact kinematic example. A measured coast velocity or independent material length standard would add information.

## How much of the clock ran on the graph?

Packet attachments, integration-front boundaries and digital echo registrations were tied to the two randomly spaced carrier chains. The elastic material still evolves between graph fronts using a continuum finite-element law in a flat chart reconstructed from the two null ranks. A known baseline calibrates the carrier. The unstructured witnesses are independent observers of the material path. Developing the charged bonds directly on an arbitrary untyped event graph remains open.

On the primary trips the digital light and matter reunion ratios differed by at most 0.0237%. Their worst rate discrepancy during the turn was 0.736% in a 32-echo window. The matter ratio on the carrier differed from its ordinary continuum replay by at most 0.062%. The largest sampled energy/momentum residual relative to initial energy was 1.54 × 10⁻⁷. The integrated coarse/fine carrier variants and the digital and interpolated light comparators are individually recorded. The graph predictor and clock simulator do not share an interval estimator.

## Reproduce or inspect

The archive includes the two sets of frozen predictions and checksums, flight readings, an anonymous order-only observation, complete score tables, a figure, and the source, derivation and protocols. Use Linux, Python 3, NumPy, Matplotlib and a C++17 compiler. From the extracted experiment directory, the first command below needs only NumPy and prints the network prediction with no clock simulator. The second validates the commitments, reconstructs the first prediction from anonymous edges, and repeats its physical clock flight.

```sh
python read_order.py
OPENBLAS_NUM_THREADS=1 python verify.py
```

To regenerate all results from seeds in a separate extracted copy, run the following commands. Floating-point artifacts and compressed file checksums can depend on the environment. Keep the original commitment for comparison. The optical interpolation wrapper merges numerically coincident samples from packet bursts on the same front; the largest checked duplicate increments on the first path were below 7 × 10⁻¹³. The raw material and digital light rules and all frozen predictions kept their original definitions.

```sh
export OPENBLAS_NUM_THREADS=1
python paths.py
python calibrate.py
python blind.py
python score_flights.py
python analyze.py
python audit.py
python ambiguity.py
python follow_paths.py
python follow_predict.py
python follow_score.py
python follow_analysis.py
python figure.py
python verify.py
```

The full model assumptions and sampling algorithm are in `method.md`. All percentages above are relative to the relevant clock ratio. A pass requires agreement with both clocks within the stated tolerance.
