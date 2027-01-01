# Gate 3 · A future same-host comparison

[Protocol](gate.md) · [Power and calibration](siren.py) · [Numerical results](siren.log)

No new matched event was used. The gate remains prospective. The primary optical test already stopped this explanation.

## Separate amplitude from arrival time

Let $D=(1+z)^2 D_A$ for the background geometry. GW amplitude gives $d_{\rm GW}=D$ in the candidate, with normal generation, detector calibration and propagation. A transparent interpretation of a candle of known intrinsic luminosity instead gives $d_w=D/\sqrt{G_w}$. At redshifts in the two selected bins,

$$ R_B=\frac{d_{\rm GW}}{d_B}=\sqrt{1+z},\qquad R_H=\frac{d_{\rm GW}}{d_H}=1 .$$

These are flux distances. A finite calibration redshift contributes a divisor $\sqrt{G_{\rm cal}}$ to the first ratio. Changing units cancels. A coincident gamma-ray transient identifies a host and tests travel delays. It does not by itself provide a calibrated luminosity. The model places both fronts on the same null cone by assumption. It supplies no source delay, gravitational dispersion or derivation of c.

At .060, .350 the B factors are **1.02956 and 1.16190**. H stays at unity. Compare the *change* of log ratio, .120918 in B and zero in H. Intrinsic GW damping alone would move both. The B minus H statistic cancels GW distance exactly and becomes a color measurement. Keep an independently calibrated H distance to check for GW damping. With both bands and the same waveform, propagate their common errors instead of treating two ratios as independent.

[Standard siren duality](https://arxiv.org/abs/2007.14335), [modified propagation](https://arxiv.org/abs/1805.08731) and [screening](https://arxiv.org/abs/1906.12333) are precedents. In the usual metric comparison $\Xi(z)=\Xi_0+(1-\Xi_0)(1+z)^{-n}$, the true gravity answer is $\Xi_0=1$, n irrelevant. If mistakenly interpreted as gravity, the optical curve is strictly convex in log(1+z) before the red edge. Every rising member with positive n is concave there. At two successive equal log steps the optical increment grows while the other decreases. See the [Lean mismatch theorem](Work.lean). A formal negative n=−.5 with zero intercept parameter works only before saturation. Matching the intermediate B plateau and initial slope gives $\Xi_0=\sqrt{820.8/440}=1.36582$, $n=.5/(\Xi_0-1)=1.36681$. That approximation gives 1.12309 at .35. The plateau begins at z=.86545 and is not the infinite-redshift limit with the epoch switch. No frequency-independent pair fits B and H.

## Existing checks and limits

[GWTC-4.0](https://arxiv.org/abs/2509.04348) analyzes 142 of 218 candidates and reports, for the fiducial population model and galaxy catalog with GW170817 included, $H_0=75.4^{+12.8}_{-9.1}$ km/s/Mpc and $\Xi_0=1.4^{+1.0}_{-.4}$ (68.3% credible intervals). These posteriors involve source masses, host probabilities and waveform modeling. They are not matched optical flux measurements. For gravity-only observables with selection held fixed the candidate and transparent model coincide. Log likelihood ratio zero, power equal to size. A galaxy catalog selected by brightness would need its own completeness model.

The initial [GW170817 distance](https://arxiv.org/abs/1710.05832) was $40^{+8}_{-14}$ Mpc. [NGC 4993 surface brightness fluctuations](https://arxiv.org/abs/1801.06080) gave $40.7\pm1.4\pm1.9$ Mpc using near-IR data. The ratio of central values is .983. The infrared prediction is unity for both models. At z≈.01 even the candidate B effect would be .50%, well inside waveform and inclination uncertainties. This system is outside the frozen redshift bins. No event likelihood is reconstructed.

## Power and remaining conditions for unblinding

Use the same host or an independently calibrated candle along a matched line of sight. Require redshift, calibrated detector response, selection including nondetections, peculiar velocity, magnification and orientation accounting. Exclude an inclination prior built from the tested flux, and a host-luminosity prior for the GW distance. Use the low [.023,.10] and high [.25,.45] intervals and rest B,H. In an actual catalog use the expectation of log(1+z) under each event's redshift likelihood. Require full selection functions, spectral transformations, data release, missing-data handling and covariance specification before any future unblinding.

For design only, take independent Gaussian log-ratio error .14 per event. For an observed contrast x with variance V and prediction δ against zero, log likelihood ratio is $(2x\delta-\delta^2)/(2V)$ and its mean under the candidate is $\delta^2/(2V)$. Set $V=k(.14)^2/N+s^2$ for k=1 or 2 bins and residual systematic s. A common additive calibration cancels for k=2. A differential floor remains. Use two-sided .025/64 and 90% power.

|Contrast|Required N per bin|With .01 floor|
|---|---:|---:|
|Absolute B at .060|539|Unreachable|
|Absolute B at .350|21|23|
|Constant 4% benchmark with known calibration|297|Unreachable|
|B between bins at representative redshifts|63|75|
|Between bins at optical template upper endpoint|1,383|Unreachable|

The uncorrected three-standard-error estimate of 115 events for 4% lacks the specified size and power. The 63 per bin design has expected log ratio 11.75. A drift in candle calibration proportional to log(1+z) duplicates the signal and makes the test powerless without independent constraints. These numbers estimate statistical sensitivity, not whether enough such hosts will exist.
