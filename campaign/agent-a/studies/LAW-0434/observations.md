# Laboratory design and existing observations

The [opening commit](https://github.com/prabhatg/no-time-physics/commit/5a683e2e0781283c1230f202731807d37dfc1e56) fixes the model checks and speed comparison. All device examples are proposed or simulated. No hardware data were collected.

## Direct falsifier

Drive a pulse through a repeatable conversion loop. Vary **one** label at a time, first an arrival offset, then a transverse beam displacement. Use an independent clock and a calibrated imager. Check the full outgoing state against the native family, including loss and noise, before treating the inferred label as its description. A centroid shift alone cannot establish family closure. Sample four launch settings at −18, −1, 1 and 18 in local discrimination units. Lock the device after one lap. Randomize launch order, record all attempted triggers, separate drift from repeatable offsets, and measure the two outer settings after eight laps. Use a separate photon-number or parity channel as the prepared-system attack.

For the [clipped control](loops.py), one lap returns biases +.5,+.5,−.5,−.5 in that order. Inserting R = 17, D = .5, δ = 1 gives a lower limit of **7.27941** on the difference of the two eight-lap biases. The simulated result is 8. The fixed interval [−2,2] reports only 3.96875 at eight laps and saturates near 4. At 128 laps the expanding interval reports 128. The smooth control gives the same large-range behavior. The offset-only control gives zero spread throughout. [All values and 500 vector checks](loops.log). The two nonlinear maps are tests of the inequality. No exact quantum channel realizing either on a specified family is asserted.

For an exploratory error budget, if six independent bias estimates each have an absolute error at most .02 simultaneously, use the lower confidence endpoint for δ, the upper for D and add .04 to the observed final difference. With the one-lap estimates above the conservative bound becomes $8(.96)-49(.52)^2/17=6.90061$ approximately. An upper endpoint below that rejects the joint assumptions. Calibrate simultaneous coverage independently. For example Gaussian errors with known standard deviation .005 per estimate give a union bound below .00039 on a miss of this six-interval band. Shared offsets, memory, uncertainty of the label norm and launch positions require additional controls. Removing the external clock or spatial reference can destroy identifiability. The control in oscillator phase space tests the mathematics alone.

## An easier loss test and its limitation

Prepare one excitation, swap into a fresh receiver, count all missing excitations. With failure probability q per independent attempt the miss count has binomial likelihood. Under exact conversion and ideal apparatus, any miss rejects with size zero. At q = .001 and 2,995 attempts power is .950038. With known independent baseline failure .01, the alternative gives .01099. The exploratory threshold of at least 44 misses has size .009161 and power only .03630. An unknown baseline can imitate the entire effect. Only the product of conversion and detection efficiencies is identified, giving information rank one for two unknown efficiencies in the interior. [Calculation](transfer.log).

Separately measuring efficiency, noise and successful-state fidelity is indispensable. A [December 2026 optomechanical transduction preprint](https://arxiv.org/abs/2612.12646) reports photon conversion exceeding 10% at one operating condition and discusses added noise at other efficiencies. It offers no demonstration of our exact transfer assumption. [Recent work on correlated noise](https://arxiv.org/abs/2608.06683) also motivates explicit reset and memory checks. A controlled gate or calibrated optical loop is a better first test of the protocol than inferring a spacetime law from current conversion efficiency.

## Conditional external check

Assume in addition that the probes cover gravitational and electromagnetic messengers, each travels losslessly on the same null cone with no differential path effects, and use the leading flat travel-time approximation. The prediction is zero difference in **propagation** time. Gravity and light were not derived from the record model. This is a retrospective check on extra assumptions with familiar data. The [multi-messenger paper, §4.1](https://arxiv.org/pdf/1710.05834) reports a photon lag $y=1.74\pm.05$ s and uses 26 Mpc as a conservative distance. The source is [approximately 40 Mpc away](https://arxiv.org/abs/1710.06407). No raw event likelihood or population fit enters here.

Define $\delta=(v_g-c)/c$ and $\tau=(D/c)\delta/(1+\delta)$. The measured lag equals intrinsic arrival-frame emission offset plus τ plus Gaussian error σ = .05 s. Use a uniform emission prior [a,b]. The predictive likelihood is

$$
p(y|\delta)=\frac{\Phi((y-\tau-a)/\sigma)-\Phi((y-\tau-b)/\sigma)}{b-a}.
$$

The timing interval and size refer to repeated draws from this explicit mixture. With a fixed unknown emission offset the one-datum Fisher matrix is proportional to the outer product of $(1,D/[c(1+\delta)^2])$ with itself, of rank one. There is no prior-free separation of source and propagation. A uniform prior differs from using the extremes as bounds.

|Delay prior in s|D, Mpc|Central 95% null interval in s|Two-sided p|Power at either sign 10⁻¹⁵|Power at either sign 10⁻¹⁴|Exploratory BF for zero against wide speed prior|
|---|---:|---|---:|---:|---:|---:|
|0 to 10|40|.25 to 9.75|.348|.43671|≈1|8.234|
|0 to 10|26|.25 to 9.75|.348|.29261|≈1|5.352|
|−10 to 10|40|−9.50 to 9.50|.826|.23085|≈1|4.117|
|−10 to 10|26|−9.50 to 9.50|.826|.15881|≈1|2.676|

[Code](lag.py) · [Results](lag.log). The first test has nominal size .05, as do the other three. A direct integral checks the predictive CDF calculation. The exploratory speed alternative is uniform on [−10⁻¹⁴,10⁻¹⁴]. Its width matters. For example at 40 Mpc with [0,10] s, a positive 10⁻¹⁵ shift would require a negative source lag and has log likelihood ratio −1134.89 against zero, whereas the negative shift fits almost equally well. The extreme log ratio depends on the hard prior edge and Gaussian tails. The fitted comparison says little about small negative speed differences. The four rows reuse one event, with no independent multiplication. No direct observation of a transfer loop or preference for emergent coordinates follows.
