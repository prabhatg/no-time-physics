# LAW-0500 · Photonic triangle audit

[Gate](gate.md) · [Digitization and calculation](triadcheck.py) · [Replay](triadcheck.log)

**Finding.** At approximately fixed pair scores the measured three-photon rate changes appreciably. This challenges the broad proposal that pair scores alone determine every independent carrier's loop response. The photon preparation is outside the proposed single-return-amplitude family. The experiment cannot exclude that restricted clock or certify a shared clock without synchronization.

## Bridge from the rule to the detector

[Menssen et al., PRL 118, 153603 (2017)](https://doi.org/10.1103/PhysRevLett.118.153603), [paper and appendix](https://arxiv.org/pdf/1609.09804), Eqs. 4, 5 and 9–14, Fig. 4. Three separate heralded photons enter a three-port interferometer. An ideal balanced Fourier tritter and independent pure inputs give

$$
P_{111}=(2-a-b-c+4\Re T)/9,\qquad P_{ij\to kl}=(2-a_{ij})/9
$$

for one in each port or a specified distinct pair of output ports respectively. Here $a,b,c$ are the three squared overlaps and $T=G_{12}G_{23}G_{31}$. The [script](triadcheck.py) verifies the first formula by summing all 36 ordered pairs of output permutations for the equal-modulus scan at 102 phases, agreement better than $10^{-12}$.

The design overlaps are $|G_{ij}|=1/2$, hence $a=b=c=1/4$. This is a preparation target using wave plates and a temporal width calibrated from pair dips. It is **not** an independently measured overlap of exactly 1/2 at every setting. The single-pole prediction fixes $\Re T=11/128$ and $P_{111}=17/96$ throughout. It permits either sign of a principal angle of .81276 rad. The design is feasible for this family, for example three equally spaced complex marks on a circle of squared radius $(3-\sqrt5)/2$ satisfy $|G|^2=(1-r^2)^2/(1+r^2+r^4)=1/4$, where r denotes the radius.

Ordinary pure states at those same pair scores allow $T=e^{i\phi}/8$ and $P_{111}=(1.25+.5\cos\phi)/9$. For example, choose $G_{12}=G_{23}=1/2$, $G_{31}=e^{i\phi}/2$. All pair minors are positive and the determinant is $(1+\cos\phi)/4\ge0$, so a Gram realization exists even at the two extrema. The experiment realizes the phase control with polarization and delays. The horizontal coordinate below is the commanded setting. The measured response is a **heralded count rate**, not a measurement of $\phi$ by itself.

## Numerical extraction

I read all seven data markers from [Fig. 4b, page 5](https://arxiv.org/pdf/1609.09804#page=5), without sampling the theory line. At 1224 × 1584 page pixels the horizontal positions are about 252, 284, 330, 407, 485, 531 and 563, with 252 and 563 marking 0 and $2\pi$. The .005 and .025 Hz ticks are at rows 659.2 and 490.0. Use these labeled ticks because the bottom frame is below the lowest tick. The [script](triadcheck.py) lists all marker centers and approximate bar extents.

| Setting / π | Sixfold mHz | Bar half-height mHz | Relative efficiency proxy | Rescaled mHz |
|---:|---:|---:|---:|---:|
|0|27.40|1.26|1.005|27.26|
|.2|25.11|1.24|1.009|24.88|
|.5|20.64|1.13|.986|20.94|
|1|17.52|1.03|1.001|17.50|
|1.5|22.80|1.16|1.009|22.59|
|1.8|26.05|1.25|1.003|25.97|
|2|24.74|1.23|.987|25.07|

The gated endpoint test averages both periodic endpoints and compares against π. The rates are 26.070 versus 17.518 mHz, ratio 1.488 and modulation $(H-L)/(H+L)=.196$. Ideal single-pole gives 1 for the ratio and 0 for the modulation. The ideal undiluted ordinary model gives 2.333 and .400. Both ideal detector descriptions miss the measured amplitude.

**Efficiency sensitivity.** I read all 63 center values from [Appendix Fig. 17, page 19](https://arxiv.org/pdf/1609.09804#page=19). At each phase form $Q=(\prod_{ij,kl} R_{ij\to kl})^{1/6}$ over the nine distinct-pair panels. Suppose a pair rate factors into a common repetition rate, one factor per active input including its herald, one per output, and a pair probability. Each channel occurs six times. Thus dividing the three-photon rate by Q cancels the multiplicative gains when the same gains describe the two measurements. It leaves an overall constant assuming stable repetition rate, and a denominator proportional to $\sqrt{P_{12}P_{23}P_{31}}$. Rescale by mean Q for display. This is a sensitivity analysis. A changing transfer matrix, multiphoton contamination or genuine variation of pair probabilities can spoil the efficiency interpretation.

The resulting endpoint ratio is 1.495. Moving every selected three-photon and pair center by up to four pixels in the most adverse direction for that ratio leaves at least 1.414 with fixed axes. These are deterministic stress ranges. No confidence level attaches to them.

As a separate stress, suppose every ideal pair probability were within ±6% of target. This allows every squared overlap in [.145,.355]. The single-pole tritter probability is multi-affine in a,b,c, so scanning the eight vertices bounds it between .17404 and .18723, a ratio of at most 1.076. Even allowing the three pair probabilities in the Q denominator to change independently gives an upper ratio 1.289. The paper describes approximately 6% fluctuations on average. It does not certify a hard 6% envelope. Six unconstrained multiplicative gains each allowed ±3% in a raw three-photon rate could already raise the 1.076 ratio allowance to 1.542.

**A timed rival.** Fit a common nonnegative scale and constant nonnegative offset on the ordinary ideal response using only 0, $2\pi$ and π. The rescaled data give .07796 Hz per unit probability and .01101 Hz offset, phenomenological nuisance parameters. On the other four settings the rms error is .705 mHz versus 1.988 mHz for a constant trained by least squares on the same three endpoints. The raw errors are .868 and 2.146 mHz. This uses two parameters instead of one. A phase-independent background cannot turn a constant into this fringe. The fit does not recover the underlying detector background uniquely.

## What remains untested

The original paper reports 330–515 events per Fig. 4b point and models source impurity, higher emission orders, fluorescence and losses. See Appendix Eq. 44 and pp. 21–22. Purity and channel anisotropy matter. Independent mixed inputs involve traces of density-operator products, and the single-pole determinant relation need not apply. I had no raw event table, per-point integrated exposure, joint error model or measured complex transfer matrix at each setting. The two nominally equivalent endpoints differ. I therefore give no likelihood, significance or power for this retrospective challenge under the gate.

A controlled test would certify each pure state by measuring geometric record weights **and** adjacent phase increments, test that the same basis reaches the analyzer, measure both loop quadratures and apply independent origin shifts. A common photon phase cancels. Delay shifts of a broadband pulse generally alter the physical state. The tritter required calibrated temporal overlap and a common mode comparison. It measures no spacetime length and establishes no causal order among the sources.
