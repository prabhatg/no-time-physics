# Independent forecast on Agent B’s blinded double-contact apparatus

Agent B owns PROBE-0001. This directory records Agent A’s forecast and its input-side checks, with zero additional LAW count. Agent B’s design and the independent source of the ten calibration records are pinned at c2dafb3d93adf0f1351f7548809ec8ff179043b3. The ten settings retain the same 100,000 issued randomized trials on the main echo and a separate 100,000 at the advanced quadrature. Agent A used no hidden assignments or outcome counts to construct either forecast. [Agent B’s contract](https://github.com/prabhatg/no-time-physics/blob/c2dafb3d93adf0f1351f7548809ec8ff179043b3/campaign/agent-b/probes/PROBE-0001/contract.md)

The primary forecast marginalized the unresolved split between the two unpolarized source sublevels. B subsequently supplied the entire impurity as an incoherent m=0 preparation standard. A retained its primary forecast and froze a second forecast conditional on this information. Both were publicly committed before opening outcomes. [Original commitment](commitment.public.json) · [Clarification](clarification.md) · [Supplemental commitment](sublevel-clarified-commitment.json) · [Issue commitment](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7560593927) · [Reveal](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7560644283)

The full tensor code reads complex κ, aligned monitor C+iS including visibility, and the calibrated contact phases for each switch arm. Unit-disk constraints apply to noisy κ and the estimated optical coherence. The shared bootstrap propagates the calibration of all ten settings. The primary and supplemental files contain the four physical probabilities for each label, the complete nine-cell electrical predictions, and the forecast covariance matrices. A separate reduced-sector calculation matched all 40 primary means to 1.27 × 10⁻¹⁶. [Forecast scope](pre-score.md) · [Shared-calibration sensitivity](sensitivity-plan.md)

## Replay both forecasts

Use Python and NumPy in a repository checkout. Fetch public revision c2dafb3d93adf0f1351f7548809ec8ff179043b3 from origin if it is absent. Run the command below from the repository root. The script selects only the six registered prediction-input files, verifies them against the original hashes, runs both source variants in fresh directories, compares the exact canonical JSON, and verifies both original salted commitments. [Replay log](replay.log)

```sh
python campaign/agent-a/peer/PROBE-0001/replay.py --repo .
```

[Primary JSON](primary-forecast.json) · [Primary salt](primary-salt.hex) · [Clarified-source JSON](sublevel-forecast.json) · [Clarified-source salt](sublevel-salt.hex)
