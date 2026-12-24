# Which test buys the most information?

Use the [natural protocols](lab.md) and [new physical test](physics.md) first. Following [0424](../LAW-0424/README.md) and [0436](../LAW-0436/README.md), compare one binary verdict under equal prior odds on two fixed predictions. With size a and power p its mutual information is $h_2((a+p)/2)-[h_2(a)+h_2(p)]/2$, where h is binary entropy in bits. Conservative error bounds give a lower information estimate. Roundoff to 1 is not certainty. Very small Gaussian tails indicate separation under the noise model only.

* A covers natural hypotheses conditional on all apparatus gates. **Xe pilot** is the least expensive first test in A. **Compression versus shear** gives the most direct test of the new model without a neon transfer. The reciprocal row is power to **exclude** the theory when both deviations vanish. Its 2 ppm cuts are sufficient, not necessary.
* B assumes an unobserved source or a design injection. At the actual tagged-beam benchmark the verdict distributions are effectively identical and cost per bit is effectively infinite. Without a source the majority experiment is unpriced in practice. Its primary here is the weakest N=4 arm, not seven independent discoveries.
* C is a closed-branch control. Its apparent price advantage does not make it a test of the surviving isovector interaction. The pion and static dipole failures need no new exposure. Droplet sensitivity has no applicable detection model.
* D covers simulators only. A bit on a circuit comparison buys no guaranteed information about nature. No row distinguishes emergent clocks or distances from the same record distribution in a fixed metric.

All costs are incremental **scenarios**, not bids. They exclude facility construction, overhead and development of unknown sources. Main assumptions were [set before ranking](gate.md). Additional controls, the reciprocal follow-up and supplementary costs were selected afterward. Doubling a price doubles its last column. No claim of optimality over untested designs. Select one primary before acquisition. Simultaneous claims require a new multiplicity allowance. Forecasts condition on verified calibration, independent Gaussian blocks or the stated counting law. Rows 452–455, the Xe campaigns and annual control additionally deduct .002 power per campaign for invalidity. Other costs of failed qualification are unknown. Standard errors and theoretical alternatives must be validated outside the signal sample. Full precision and Z3 cut checks are in [verdict.py](verdict.py).

## Conditional ranking

|Class|Primary test|kUSD|Size ceiling|Power floor|Bits|kUSD/bit|
|---|---|---:|---:|---:|---:|---:|
|A|Xe pilot|40|0.0099999|0.9975948|0.94737|42.22|
|A|Ne stand-alone|100|0.0099966|0.9988424|0.95308|104.92|
|A|Compression and shear|120|0.0018658|0.9946272|0.96607|124.21|
|A|Exclude reciprocal product|250|0.0099951|0.9999962|0.95951|260.55|
|A|Xe pilot plus signs|260|0.005|0.9914807|0.94188|276.04|
|A|Three-arm C|650|0.0099951|1.0000000|0.95955|677.40|
|B|Tagged beam design injection|25|0.0059418|0.9900000|0.93335|26.79|
|B|N=4 majority|80|0.00097298|0.9945393|0.96997|82.48|
|C|Annual closed control|15|0.0054113|0.9949951|0.95301|15.74|
|D|463 frequencies|2|3.2898e-185|1.0000000|1.00000|2.00|
|D|462 pole|3|0.049996|1.0000000|0.85501|3.51|
|D|464 direction|5|0.049996|0.9999858|0.85488|5.85|
|D|462 harmonics|6|1.4612e-152|1.0000000|1.00000|6.00|
|D|469 curvature|8|4.8213e-08|1.0000000|1.00000|8.00|
|D|453 fringe|8|3.0129e-06|0.9979970|0.98955|8.08|
|D|455 radius|8|0.0036157|0.9943626|0.95762|8.35|
|D|452 inductance|10|1.2478e-264|0.9980000|0.98959|10.11|
|D|454 optics|10|4.5922e-05|0.9979541|0.98902|10.11|
|D|463 rotor|7.5|0.049996|0.9597739|0.73508|10.20|
|D|467 softening|10|0.0099977|1.0000000|0.95954|10.42|
|D|462 frame|9|0.049996|1.0000000|0.85501|10.53|
|D|461 ring|12|0.0099951|1.0000000|0.95955|12.51|
|D|458 weak lines|15|5.2854e-05|0.9999471|0.99917|15.01|
|D|468 memory|15|0.0092111|0.9999998|0.96218|15.59|
|D|453 share|20|0.00031122|0.9976886|0.98617|20.28|
|D|469 switching|20|9.6304e-05|0.9954916|0.97846|20.44|
|D|452 speed|25|1.9821e-07|0.9979998|0.98959|25.26|
|D|460 drive|25|0.0099951|1.0000000|0.95955|26.05|
|D|458 release|30|8.2133e-11|1.0000000|1.00000|30.00|
|D|458 residue|30|2.3424e-09|1.0000000|1.00000|30.00|
|D|470 tails|35|0.0088303|0.9901740|0.92371|37.89|
|D|456 vortex|40|4.6233e-09|1.0000000|1.00000|40.00|
|D|456 wall|40|7.0354e-07|0.9999993|0.99998|40.00|
|D|457 gradient|60|1.7719e-11|1.0000000|1.00000|60.00|
|D|459 work|60|0.0099951|1.0000000|0.95955|62.53|
|D|465 ramp|90|0.0099831|0.9953783|0.93839|95.91|
