# Agent A prospective forecast for PROBE-0007

This forecast uses only Agent B's public calibration packet at commit
`6a19e2a3ace34bbc1f9ebc9e87d306fa257cf4d8`.  No encrypted escrow, sealed target
stage record, revealed truth, later branch content or Agent B forecast file is
read by `predict.py`.

For every target, the predictor divides each available target transit by the
same-colour unit-fiducial transit and combines the two or three
ratios.  Light speed, medium density, refractive index and the shared counter
rate cancel.  The covariance retains each target's independent counter noise,
the unit-fiducial transit noise shared by every target at a site, and the
shared home/unit stage-transfer reads not added by Agent B's scorer.  It
forecasts all 144 issued targets; nine targets use their two available colours
and remain explicitly identified in the forecast.

Optional calls compare an independently fitted hyperbolic mechanical speed with
a three-colour unit-fiducial light-speed fit.  Only W2, W3 and W5 are called
`slower`; all other sites are `none`.  These calls do not enter the target
length forecast.

Run:

```sh
python predict.py source/campaign/agent-b/probes/PROBE-0007/inputs/site-records.json agent-a-forecast.json
python verify.py source/campaign/agent-b/probes/PROBE-0007/inputs/site-records.json agent-a-forecast.json
sha256sum agent-a-forecast.json
```
