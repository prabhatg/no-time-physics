# What the measurements constrain

[Decision record](gate.md) [committed before these new scores](https://github.com/prabhatg/no-time-physics/commit/76d632bbbe1f995d2e861605d77fc9e175a914ae). Retrospective. Prior Cs results and approximate clock and delay outcomes were known. The .0125 one-sided thresholds were fixed for the Cassini lower endpoint and each longest Cs hold. Both weight treatments must fail to call a hold inconsistent. No pooled significance, no prior odds for emergence, no campaign-wide discovery test. The subsequent moving-path, triangle refinements, retention calculations and alternative couplings are exploratory.

## 1. Measured clock rates

We use the sign convention of [Zheng et al.](https://doi.org/10.1038/s41467-023-40629-8). With clock 1 lower, $d\ln(\nu_1/\nu_2)/dh=-g/c^2$ for upward displacement of clock 2. Higher clocks run faster. Their rounded reference is −10.9 in units of $10^{-19}$ per cm. Their blinded analysis gives −12.4 ± .7 statistical ± 2.5 systematic.

* Fitting a constant to all 14 corrected slopes in Fig. 3 by inverse variance gives −12.362409. The raw standard error .680959 becomes .733911 after multiplying by the square root of reduced chi-square 1.161569. Adding 2.5 in quadrature gives 2.60550. The residual is −.561 standard errors from the prediction and −4.745 from zero. Dropping one run at a time gives −12.661 to −12.082. The fixed-mean Gaussian log likelihood advantage over zero is 11.10, exactly **zero advantage over the ordinary weak-field redshift**. Power against zero at two-sided .0125 is .954 if that total error is fixed and Gaussian. Systematics are a published input.
* The four grouped spacings give a through-origin slope −11.9315, in line with their second result −11.9 ± 2.6. Same atoms. The Fig. 2 nuisance slopes include a raw Zeeman gradient of −9.37 in units of $10^{-18}$ per cm. Treating those corrections as negligible would overwhelm the signal. We used corrected estimates, without refitting their nuisance model.
* [Bothwell et al.](https://arxiv.org/pdf/2109.12238#page=6) report −9.8 ± 2.3 in units of $10^{-20}$ per mm. Our rounded g predicts −10.904, a +.48 standard-error residual. At the Sr optical gap the independent-layer noise estimate is only $2.72\times10^{-22}$/s. The atomic **rest** energy has a different role in a spatial superposition.

## 2. Distance and solar delay

The Fig. 4 table converts clock comparisons to heights using a supplied gradient. For ten pairs on five sites minimize $\sum_{i<j}(h_j-h_i-d_{ij})^2$, fixing $h_1=0$. [Reduction](clocks.py) · [every pair and triangle](clocks.log).

| Height, cm | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Laboratory | 0 | .250 | .500 | .750 | 1.000 |
| Clock projection | 0 | .242 | .614 | .792 | 1.092 |

Every measured pair agrees with the lab spacing to within one marginal standard error. After fitting heights the RMS residual is .0493 cm and the maximum triangle discrepancy is .18 cm. Shared clocks and missing full covariance preclude a ten-independent-pair likelihood. Only four independent ideal differences exist. These data check consistency along one vertical axis. They do not measure photon first passage or generate a length unit.

[Bertotti, Iess and Tortora](https://doi.org/10.1038/nature01997) measured the solar conjunction Doppler effect, summarized as $\gamma-1=(2.1\pm2.3)\times10^{-5}$. In the standard weak-field template f=0 gives a .913 standard-error residual (two-sided Gaussian p=.361). The unrestricted one-sided lower endpoint is .9999694477 for γ. Thus physical $f_{\rm edge}\le .0000305523$ under the common kernel. A clock-only slowing of light with B=1 would give γ=0 and grossly miss this measurement. We use the published fit, without re-estimating ephemerides or plasma corrections. On a supplied 1 m Earth patch the independent-layer mean far-coordinate excess is $4.63\times10^{-18}$ s with single-path RMS $5.00\times10^{-31}$ s. This absolute delay needs a remote calibration. A local clock and local ruler alone measure c.

## 3. Cesium interferometry

Use the [model](model.md) with [fixed constants and templates](inputs.csv), Earth alone $u=gR/c^2=6.94582924\times10^{-10}$ and $\delta=5.391247\times10^{-44}$ s. For Cs, $\theta=1.01404\times10^{-17}$ rad. This predicts $D=1.3247944$/s. Adding the solar monopole at 1 AU gives 20.1513/s. Absolute potential relative to empty infinity is a physical noise assumption here. Ordinary differential gravitational measurements do not require it. The Earth-only choice understates the model loss for additive positive sources in this weak range.

At rounded 3.9 μm spacing the predicted phase frequency magnitude is 12,730.25 Hz against the [Xu et al.](https://arxiv.org/pdf/1907.03054#page=2) 12,700 Hz template. At rounded 1.9 μm the prediction is 6,201.92 Hz against the [Panda et al.](https://arxiv.org/abs/2210.07289) deposit template 6,159.30 Hz. These calibrations are approximate, with no precision claim or frequency adjustment. The amplitude test tolerates arbitrary phase and smaller amplitudes.

| Earliest time | Points | Contrast cap | Fit, equal / weighted | Upper p, equal / weighted | Decision |
|---|---:|---:|---:|---:|---|
| Xu 20.0207 s | 25 | $3.03\times10^{-12}$ | .06757 / .08808 | .002418 / .00000755 | Fails both |
| Panda 70.07072 s | 20 | $4.84\times10^{-41}$ | .02667 / .02285 | .04713 / .10044 | Inconclusive |

**Test.** Fit intercept and two fixed quadratures to each scan after whitening with unit or inverse-variance weights. Let S be the norm projected onto the centered quadratures, R the residual norm and $U=C\sqrt{\sum w_i}$ for a candidate bound C on every point's mean oscillatory part. Removing any such true mean changes each norm by at most U. Under independent Gaussian errors up to a common scale, the pure noise F statistic is therefore at least

$$
F_*=\frac{n-3}{2}\left[\frac{\max(0,S-U)}{R+U}\right]^2 .
$$

Use the upper tail of $F_{2,n-3}$ and invert at .0125. [Decision output](score.log) uses this threshold. [All scans](fringes.log) also include inherited exploratory .025 floors, never used for decisions. The fixed templates come from the same experiments. Unknown correlations, data-dependent calibration, detector effects and uncertainty in point weights can invalidate nominal tails. These are aggregated data, with no launch-by-launch residual audit.

**Size of the conflict.** The Xu lower bounds on the maximum oscillatory signal are .00496894 and .0168020. With unit preparation, passive extra losses, fixed paths, no coherent replenishment, history-independent survival and stipulated rest phase, the weaker bound requires $D\le .2649532$/s. Hence $f_{\rm arm}\ge .800004$ at the Planck step. This conflicts with the Cassini upper endpoint if remote overlap cannot exceed neighbor overlap. Alternatively $\delta\le 1.07826\times10^{-44}$ s at the most permissive solar endpoint on the small-step branch. The weighted analogues are .845937 and $8.30616\times10^{-45}$ s. For one Xu test plus the solar endpoint, the union bound is .025 under their statistical assumptions. No independence or multiplication of p values is needed. Five independent equal mass components suffice at the permissive endpoint for the weaker bound, six at exactly f=0, seven for the weighted bound. This is a sensitivity, without a measured constituent count. The 1.278 s value in the log is the crossing of $e^{-Dt}$ with a comparator $\tfrac12 e^{-1}$, not an experimental timescale inferred from a refit.

**Selection and recoil.** Normalized fringes alone do not bound the probability of an atom surviving a microscopic phase screen. Even the weaker Xu limit would require survival at most $6.10\times10^{-10}$ if a simple filter retains at most the undisturbed coherent weight. An extreme model ejecting every decohered atom yields survival near $5.31\times10^{-41}$ at 70 s. To obtain the roughly 980 detected atoms per shot in the Panda preprint would then require order $4\times10^{18}$ kg Cs launched per shot. The actual lifetime scale is about 14 s. This is a diagnostic of catastrophic loss. General support recoil, cooling or new coherent paths require a detector model. See [matter audit](matter-audit.md) and [metric audit](metric-audit.md).

**Other matter.** [Pedalino et al. 2026](https://doi.org/10.1038/s41586-025-09917-9) reported cluster interference. The high-mass band permits a classical moiré fit. In an ideal full-acceptance transfer the predicted damping exponent at 172 kDa and 160 m/s is about 27,262. The scattering model can itself destroy paraxial propagation. We give no formal score for this instrument. Absolute throughput and grating-power dependence are required. [Calculation](mattercheck.log).

## Reusable data

All five CSV extracts below are original deposited files under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), renamed without content changes. Analyses and figure here are our own. Checksums are the source MD5 values. The two Cs files were reused from LAW-0493.

| Deposit | Source → local | MD5 |
|---|---|---|
| Xin Zheng, Jonathan Dolde, Matthew C. Cambria, Hong Ming Lim and Shimon Kolkowitz, [NatComm_Redshift_ProcessData](https://zenodo.org/records/8184043) | Fig2.csv → [Zheng2.csv](Zheng2.csv) | 8edb5d957e81a07b07e9d350afe43e3a |
| Same | Fig3.csv → [Zheng3.csv](Zheng3.csv) | 257eab6f29cf3480c536cac73ed3998a |
| Same | Fig4.csv → [Zheng4.csv](Zheng4.csv) | 53987b91b94d75d844f865ac0a778e75 |
| Victoria Xu et al., [Data for probing gravity by holding atoms for 20 seconds](https://zenodo.org/records/3451459) | Fig2A_rawData.csv → [Xu2a.csv](Xu2a.csv) | 72a22fa671cce2802546ea22f8d924b5 |
| Cristian D. Panda, Matt Tao, James Egelhoff, Miguel Ceja, Victoria Xu and Holger Müller, [one-minute interference data](https://zenodo.org/records/15227841) | Fig2 - new.csv → [Panda2.csv](Panda2.csv) | ab87a325bc5f79a7318a9aeb4f371af0 |
