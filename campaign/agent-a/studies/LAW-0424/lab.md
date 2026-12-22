# A blinded microwave test for a university lab

**Decision.** Build and measure a switch coupon first. Reject the ideal broadband sign approximation unless independently calibrated. Build the graph only after an independent response and error budget show adequate separation. The numerical study uses measured lines and modeled junctions and switches. There are no assembled-device traces in this package.

## Inventory for one reconfigurable instrument

|Count|Part and role|
|---:|---|
|1|Two-port vector network analyzer (VNA) covering .50–2.50 GHz, phase-stable cables, calibration kit and verification standards. A four-port VNA or multiplexed fixture with calibrated terminations is needed for multiport parts.|
|14|Equal-design 50 Ω line sections per build, all 100 mm or all 200 mm for the examples. Use the [port map](assemble.log). Add a spare through coupon, two reference lines and an open/short or suitable reflect standard for calibration.|
|28|Matched end pads, nominal .458 dB each for the .90 block factor. If different pads are used, measure the composite edge including both pads.|
|2 + 4 + 4|Two three-arm A,B junctions, four four-arm 0±,1± junctions and four two-arm 2±,3± through fixtures. Splitting a four-arm into tees introduces another section, so measure that whole subassembly.|
|1|Enclosed straight/crossed 2-by-2 patch or coaxial transfer switch at the 0 ends of both 20 sections. Add identical reference-plane adapters and characterize each state, including crosstalk.|
|2|Matched switch assemblies on 12+ and 12−. Each needs a through state and a reciprocal polarity-inverting state or two synchronized transfer relays selecting direct and delayed paths. The second unit supplies sham and double controls. Include dummy loads for unused paths.|
|1 set|Shielded enclosure, connector gauges and torque tools, strain relief, temperature sensors, fixed attenuators and 50 Ω loads, quiet switch drivers, isolated control computer, acquisition computer and timestamped read-only run log.|

A practical exploratory state adds a line at the 2+ end with differential delay $1/(2f_c)=333.33$ ps at 1.50 GHz. For propagation speed $2\times10^8$ m/s this is about 66.7 mm, before launch and switch delays. With ideal matching and assumed amplitude .98, multiply the branch by diagonal factors on both sides, $P'=D P D$, $D=\operatorname{diag}(1,.98e^{-i\omega\Delta t})$. Here the multiplication is a congruence with no complex conjugation. The second-port reflection sees the phase twice. Actual relays require their full measured cascade. This is one illustration of the importance of calibration.

|Model for a true extra line|100 mm|200 mm|
|---|---:|---:|
|RMS separation of correctly modeled templates|.05651|.03814|
|Power if wrongly treated as ideal inversion|$7.18\times10^{-13}$|$5.38\times10^{-215}$|
|Power with correct model, independent noise only|>.999999|>.999999|
|Power with +100 ps unmodeled extra delay|.99999999|.99263|
|Power with +200 ps unmodeled extra delay|<.000001|<.000001|

These are [exploratory results](switch.log). Here the extra line is modeled, including attenuation, and the measurements come from the base lines. A constant .98 over the whole band is a hypothetical component. Neither the switch nor a replacement calibration has been measured here.

## Procedure and stop conditions

1. Calibrate to the test planes. Measure both directions, both reflections, terminated isolation and through verification before and after a run. Test small-signal linearity at two source levels. Record power, temperature, IF bandwidth, switch settling, repeat connections and gain drift. The 201-point study grid is 500 to 2500 MHz inclusive by 10 MHz. Measure a denser grid for resonance and delay-alias checks before fixing the analysis grid.
2. Measure the complete oriented edge assemblies and multiport junctions with unused ports terminated. For each switch state include reference-plane shifts, loss and return loss. Verify reciprocity within error, repeat with reversed VNA ports and inspect all singular values. Unmodeled inter-edge coupling, saturation, an unverified state or a failed contraction check stops this analysis. Use a measured multiport return matrix in a separately validated model if crosstalk is significant.
3. Reserve an independent calibration build or a randomized known-wiring calibration series. Bind two candidate templates, waveform order convention and repeat count to a dated commit before the blind series. Assess residuals on both held-out wirings. Estimate the projected covariance from independent reconnects and switch cycles, including drift. To use the paper's numerical claim, bound systematic difference error within .005 complex RMS and random SD within .01 per quadrature, including template uncertainty. These are acceptance targets. A small fit residual on training data is insufficient. Without that evidence report observed results only.
4. Have a custodian choose a hidden wiring and independently randomize the order of the reference and switched sweeps. Block relay sounds, front-panel indicators and metadata leaks. The custodian saves the two choices before acquisition. Record all complex entries in both states, including failed attempts. The analyst receives only ordered, coded sweeps and two fixed templates. Save both possible signed decisions. Release the order key first, select the committed row without recomputing the classifier, then release the wiring key. A single two-sweep call uses the size and power in [the design](statistics.md). It does not validate equipment reliability.
5. Interleave independent passive comparisons, same-state repeats, dummy relays, exchanging + and −, reversing both 12 bonds, and a known extra delay. Inspect calibrated residuals on each complete matrix. If passive data carry wiring information, report that measurement. No claim of exact hidden geometry survives a demonstrated difference. To claim practical indistinguishability, predeclare a tolerance and bound passive differences including uncertainty. For example, under a specified whitened Gaussian passive likelihood, equal-prior error at least .45 requires Mahalanobis distance at most $2\Phi^{-1}(.55)\approx.2513$. Failure to reject equality alone does not suffice.
6. Use an independent series for reliability. As an example take 72 independently reconfigured devices or resets per true class, masked order and fixed sample size. With zero errors per class, Bonferroni one-sided 97.5% limits $1-.025^{1/72}=.04994$ bound both error rates below .05 with at least 95% simultaneous confidence under independent stable draws. Score missing, invalid or unresolved calls as failures for this validation. Correlated repetitions on one unaltered device cannot certify across-build performance.

**Thermal control.** The classical available thermal noise power scale for a matched equilibrium load is $k_BT B$, about $4.0\times10^{-18}$ W at 290 K and 1 kHz effective bandwidth. This is a reference power. Conversion to a normalized complex difference needs incident power, receiver noise figure, IF filtering, averaging and correlation. Compare two temperatures at fixed source and bandwidth, then vary bandwidth and drive. Estimate the projection noise directly. No entropy cost for a unique tick follows from this calibration.

## Portable analysis

[assemble.py](assemble.py) consumes a NumPy archive with arrays freq in GHz (201), J (2,201,30,30) and P (2,2,201,14,2,2). Axes are wiring 0/1 then, for P, reference/switched, frequency, edge and its two output/input wave indices. J uses the endpoints in [edge order](assemble.log), first then second end of each branch, followed by A,B external ports. Set the appropriate node submatrices in those slots. The switching is included in P. Complex amplitudes use a common real 50 Ω reference. The script assumes independent branch blocks. Verify port assignments physically. Run the following in the study directory.

~~~sh
python assemble.py calibration.npz templates.txt
python score.py measurements.txt templates.txt
~~~

[score.py](score.py) takes five whitespace-separated columns, GHz, real and imaginary for trace 0, then real and imaginary for trace 1. Measurements use blinded order. The template file contains two switched-minus-reference vectors, straight then crossed. Output row 0 assumes the first measured sweep is the reference. Row 1 assumes the second. Run both scripts without arguments for deterministic self-tests. No fitting or label selection occurs inside the scoring tool.
