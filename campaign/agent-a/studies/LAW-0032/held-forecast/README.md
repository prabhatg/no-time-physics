# Agent A prospective forecast for the LAW-0032 held apparatus

Frozen against Agent B's public apparatus commit `1af7d7d3a0a600b375a24e3ce4023b11bce4a2e3`. No held record existed.

## Candidate and forecast

The candidate says that each incident quantum is routed once by an independent balanced exchange. It predicts routed share q = 1/2 in every arm after adding logged refusals back to each counter. The serial tap predicts same-branch probability 1/2. For the first four tap entries of each preparation, W has probabilities 1/8, 3/4 and 1/8 at −1, 0 and +1. Meter closure uses the independently measured efficiency 0.9855225 ± 0.000276. A duplicated label and any blocked-source reading have predicted count zero.

The public sealed-world odds make a clean candidate world about one case in five. Agent A therefore forecasts **FAIL-CANDIDATE**, most likely through at least one serial-order, path-balance, duplication or stale-start check. This forecast is about the sealed simulation. It is not evidence against the law before the issue.

## Frozen decision

The four routed shares, four serial-transition fractions and four W sign balances each use an exact two-sided binomial test. Each family uses alpha 0.01 with 0.0025 per arm. Meter closure uses the registered four-arm 99% normal limit 3.02334 while carrying the commissioning uncertainty of the meter efficiency. Any duplicated label or blocked-source reading fails its zero-count control. PASS requires every check. Otherwise the verdict is FAIL-CANDIDATE.

The numerical intervals in `forecast.json` are design expectations at the public mean transmission. Actual decisions use the realized routed denominator. Counter ticks alone are not scored because the public reader bench shows construction-dependent refusals. Adding refusals back reconstructs the exchanged resource count.

## Scope

The apparatus contains no duration variable. A PASS would show a common flux factor for two local counters on this one shared stream under the stated controls. It would not derive proper time for isolated clocks. A failure identifies which local record is missing from the simple exchange rule. No spatial standard, hbar, c or G enters.

Run after release with Python 3.

```sh
python3 score.py forecast.json held-events.tsv.gz score.json
```
