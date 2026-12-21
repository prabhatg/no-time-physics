# The whole past as a clock and a ruler

**Scope correction.** The pulse uses the host redshift in its normalization. The [record-only comparison](challenges.md) removes it. The clock and ruler estimates below already infer the exponent from pairs.

**Decision.** The high-dose matter mean passes the frozen criterion, .99920 with all 32 readings present. Individual reliability and near-disjoint distance remain weak. The change uses a homogeneous power-law prior in place of the fixed profile smoother. The expansion exponent is inferred, not delivered to the reader. No extension to general expansion histories has been demonstrated.

## Full-predecessor distribution

In a spatially flat 3+1 conformal cone ending at 1, let the scale factor be $a(t)=C t^p$, proper recording density constant, $D=4+4p>3$, $B=\mathrm{Beta}(D-3,4)$. Tests prepare $C=3^p$, p=1 or 2 with no initial cutoff. The conformal time of a random record has density $t^{D-4}(1-t)^3/B$. Its entire strict past has fraction $t^D$ of the observer cone's expected count, by scaling. Conditional on a total n and that record's time, its strict predecessor count is binomial with n−1 trials and probability $t^D$. The distribution is a beta mixture. Transitivity ensures that its whole past is available. For a distinct inserted probe at age T use n trials. Under Poisson sampling its total count is Poisson with mean $N_b T^D$.

Use random disjoint pairs of ordinary records in calibration color A. The chance of precedence in one specified direction equals
$$ p_D=\mathbb E t^D=\frac{\mathrm{Beta}(2D-3,4)}{\mathrm{Beta}(D-3,4)}
=\prod_{j=0}^3\frac{D-j}{2D-j}.$$
Each factor with $j>0$ is strictly increasing, with derivative $j/(2D-j)^2$. [Lean](Work.lean) checks the finite inequality. In radiation and matter this gives 1/26 and 15/322 respectively. Each disjoint pair is comparable with probability $2p_D$. Invert the measured comparable fraction divided by two. Boundary or inadmissible estimates are missing. This uses the first moment of the full predecessor distribution to calibrate D, rather than assigning exact times to every event.

For independent probe color B read $T=(M/n)^{1/\hat D}$ with M the **entire** strict-past count. If proper units are needed, estimate $C=[n/(K r_B\,\mathrm{Beta}(\hat D-3,4))]^{1/4}$, $K=4\pi/3$, with supplied number density $r_B$. Relative ages and the focusing observable do not require C. The ordered epoch probes, early and late cuts, time-gap ratio and source-to-receiver aperture follow [0385](../LAW-0385/clocks.md).

## Independent spatial test

For two probes known to be coeval, pool the two past counts to estimate T. With common count S, divide S by the pooled count. For dimensionless distance $x=d/T$ invert
$$ L_D(x)=(1-x/2)^{D-1}\big(1+(D-2)x/4\big),\quad0\le x\le2.$$
Indeed writing $h=(T-d/2)_+$, the instantaneous lens volume divided by K is $(h-t)^3+3d(h-t)^2/4$ on $t<h$. Integrating against $t^{D-4}$ gives a common fraction $h^{D-1}(h+Dd/4)$. The derivative of $L_D$ is $-D(1-x/2)^{D-2}(1+(D-2)x/2)/4$. Thus inversion is unique before tangency. Set d equal to x times the measured T and compare the ratio of two inferred spans. This tests spatial information additional to clock gaps.

The exact empty-overlap probability remains $\exp[-N_b h^{D-1}(h+Dd/4)]$. No statistic of the common past can produce a record in an empty intersection. Zero and full saturation count as failed readings. At T=.5, d=.80 and $N_b=2^{23}$ the chance of an empty overlap is about .24025 in radiation and .999790 in matter. The observed failures are 13/32 and 32/32. A larger calibration set cannot solve this geometry problem. A second, later pair of probes would change the observation.

## Sampling and rates

[Code](reconstruct.py) · [All preparations](trials.tsv) · [Distributions](stats.tsv) · [Pulse and exact binomial intervals](reconstruct.log). N is total expected exposure, split equally between A and B. This allocation is a design choice. The previous study used N plus up to 32,768 profile records. The current equal split makes that comparison conservative in total events but changes how the events are used. Seeds [386,p,log₂ N,trial], independent final coordinate 1 for transmission. A uses an exact binomial draw conditional on Poisson total and disjoint pairs. The simulator uses true D only for generating those labels. B is a single coherent order per trial, sampled in the union of the .72 cone and the two outermost spatial cones by Poisson splitting. Outside counts are sampled from the complement volume. The two side cones overlap each other only inside the center cone, so the volume is central plus the two spherical excesses. For each simulated event reduce coordinates to strict precedence of the designated probes. No simulation time or spatial coordinate reaches the reader.

The empirical comparison probability has conditional variance $p_D(1-2p_D)/(2m)$ for m disjoint pairs. Divide by $(p_D')^2$ for the first-order variance of the inferred D. For the second color, conditional on n, two empirical fractions have covariance $(p_{ij}-p_i p_j)/n$ with $p_{ij}$ their intersection probability. The independent binomial and bounded-vector central limit theorems and the delta method give $O_p(N^{-1/2})$ at fixed interior points, including D, clock gaps, coeval length and H. This rate is nonuniform. For example, at the first matter epoch and highest dose the expected count is only $2^{23}/3^{12}=15.78$. At fixed 8192 transmission shots the pulse noise persists. The proof does not claim a root-N rate for the corrected single-shot transmission at fixed aperture.

Evaluate $\hat H=(t_0t_3)^{\hat p}/[6\int_0^1u(1-u)(t_0+u(t_3-t_0))^{4\hat p}du]^{1/2}$ with inferred endpoints. Divide the independent raw pulse by this. At the true scale-doubling radiation or scale-quadrupling matter leg the raw limiting ratios are .83458 and .60633. The finite aperture introduces a small known difference. The observable is the direct-link transfer of [0385](../LAW-0385/clocks.md), not the curved inverse of the new spectral completion.

|Host|log₂ N|Usable /32|Corrected mean and approximate 95% interval|Within .03 /32|Median gap error|Median span-ratio error|
|---|---:|---:|---|---:|---:|---:|
|Radiation|12|14|.9377 [.9182,.9572]|3|∞|32.49%|
||16|32|1.0109 [.9974,1.0245]|24|7.02%|5.96%|
||20|32|1.0047 [.9977,1.0116]|27|1.51%|1.44%|
||24|32|.9995 [.9911,1.0079]|24|.50%|.29%|
|Matter|12|0|unavailable|0|∞|∞|
||16|1|.7743, no interval|0|∞|∞|
||20|18|.9736 [.9429,1.0043]|7|25.24%|8.12%|
||24|32|.9992 [.9808,1.0176]|11|3.47%|1.54%|

Means and Student intervals are conditional on usability. Missing values count against the pass fraction and have infinite error for the median. The upper dose matter individual pass rate has exact 95% interval [.186,.532]. Across increasing matter doses, standard deviations of D are 5.380, .829, .202 and .0559. At the largest dose we get $\hat D=11.9901$ [11.9699,12.0102], redshift 3.9951 [3.9152,4.0750], proper duration .77719 [.77418,.78021] against .77778, and physical length .71954 [.71190,.72718] against .72. Reconstructing a known family removes the .04 smoothing bias of 0385. A profile outside this family can still bias all these answers.

## What could replace the physical clock?

A fixed proper transition gives later-to-earlier tick ratios 7/5 in radiation and 37/19 in matter on equal conformal windows [2,3],[3,4] in common scale units. A flat recording-density mimic gives 1. If the transition's proper frequency drifts, its effective factor is the ratio of its two window averages weighted by the local proper duration. A flat rival can reproduce the expansion if it permits a 40% or 94.74% rise, respectively. A bound on the absolute log ratio below $\log(7/5)$ or $\log(37/19)$ excludes that flat rival for the corresponding exact target. If both hypotheses can drift symmetrically, a sufficient separation is $2(\epsilon_{\rm drift}+\epsilon_{\rm readout})<\log R$ in log-ratio units. The resulting combined budgets are .1682 and .3332. A physical laboratory comparison would require a calibration of stability over the two windows and independent control of the exposure transfer. A second transition can bound differential drift given its sensitivity. Universal drift of every standard together remains unbounded by these records. No empirical early-universe frequency bound is assumed.
