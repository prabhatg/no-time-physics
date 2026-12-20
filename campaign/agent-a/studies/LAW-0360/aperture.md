# What phase buys the narrow pump

[Plan](apertureplan.md) · [Estimator and scattering evaluator](aperture.py) · [Scores](aperture.log)

The [0359 matched resonance](../LAW-0359/model.md#restoring-measurement-sensitivity) asks for a relative energy half-width of .675 ppm. With 98,304 conditioned order events and 65,536 reference periods the reader can qualify the **center** to ±.2 ppm in this synthetic case. Most of the precision comes from the extra oscillator records. Matching the three incident spectra is harder. At this accuracy one missing winding can destroy the measurement.

## Separate clock, separate ruler, common phase

In a supplied flat 3+1 rest frame set $c=\hbar=1$. Use a pilot with affine phase $q(t-\mathbf b\cdot\mathbf x)$ cycles and a spatially uniform rest reference with phase t cycles and calibrated energy 2. Time is expressed in reference periods and space in light travel per period. The carrier energy relative to the reference is $q\sqrt{1-|\mathbf b|^2}$. This assumes the invariant dispersion and common action per radian. It is a plane-wave metrology hypothesis. A coherent pilot is additional apparatus when individual incoming quanta have no observable absolute phase.

* **Duration.** At the center read the unwrapped change D of the beat against the reference over K=65,536 reference cycles. Both endpoints are accurate to .001 cycles. Thus $|q-1-D/K|\le .002/K$ in the pilot. Add .025 ppm for transfer to the packet. Take every turn count as correct. The bounded error of the readout does not accumulate proportionally to K. This is an explicit stability and winding hypothesis. Separately test a direct count clock on each of two independent hosts with nominal period one quarter of its span. A fourth root of the marked count fraction estimates the duration ratio. These two clock tests do not enter D. For a stand-alone ratio of those two independent estimates, the leading normal 95% cost at .2 ppm is about $3.06\times10^{15}$ events per host, specific to this design.
* **Length.** Use three orthogonal axes, two marked probes per axis. Each host has a central initial and final tip, separated by n=1 or 64 reference cycles counted at rest. At a probe mark measure the counts in the disjoint diamonds between the mark and each tip. For true fractions u,v the fractional time and radius relative to that host are $h=(1+\sqrt u-\sqrt v)/2$, $r^2=h^2-\sqrt u$. This follows from the fourth-power volume law. Only incidence is used to reconstruct r. Conversion to reference wavelengths uses n externally supplied by the central cycle record. Hidden values are h=.5 and r=.25 in each host. The two hosts on one axis need no prescribed length ratio. Each radius is measured separately.
* **Spatial phase.** At each mark subtract the local reference phase from the pilot phase and subtract the central beat at that host's start. The common reference is essential. For the wrapped result f, some integer j obeys $f+j=n[(q-1)h-q r b_i]+e$, with $|e|\le .002$ cycles. The remote time uncertainty now multiplies only the beat frequency. For each q interval enclose $(q-1)h$ even allowing the whole range $0\le h\le1$. Write the resulting inequality as $A\le j+n q r b_i\le B$. From an existing interval for $b_i$, initially [−1,1], find the smallest and largest feasible integers by interval multiplication followed by ceiling and floor. Divide by the positive interval for nqr to update the component. Use the short host first, then the long one. Bound the squared norm with the smallest and largest component magnitudes. Missing or inconsistent intervals leave no decision.

Each host contains N independent points conditioned on N. Enclose all twelve marginal fractions with two-sided Clopper–Pearson intervals at tail probability .05/24. The union bound gives at least 95% simultaneous coverage per preparation even though the two counts within a host are correlated. Opposite corners give the h limits. Like corners give the r limits because the derivatives of $r^2$ with respect to $\sqrt u,\sqrt v$ are $h-1,-h$. A radius whose lower limit is zero fails qualification. Floating-point evaluations, no sequential retries. The pilot center must be wholly inside ±.2 ppm or wholly outside ±.675 ppm for a decision.

|N per ruler host|Reference and pump direct clock RMS|Radius RMS|Rest qualified|Tilt .0016 excluded|Alias 1/16 excluded|+1 ppm excluded|
|---|---|---|---:|---:|---:|---:|
|1,024|18.16%, 18.00%|8.60%|167|202|1,477|671|
|4,096|6.62%, 6.40%|4.28%|2,030|1,584|2,048|2,048|
|16,384|3.23%, 3.11%|2.15%|2,048|2,042|2,048|2,048|
|65,536|1.63%, 1.56%|1.07%|2,048|2,048|2,048|2,048|

Each score uses 2,048 trials. The remaining trials were inconclusive. No wrong decisions occurred on the frozen grid. The 98,304 total at the first passing dose excludes the two diagnostic count clocks, which cost another 32,768. No cost in events is assigned to the independent phase electronics or calibration. The pilot and future tips must be accessible before applying these results to another pulse.

## Adversaries and drift

1. At $q=1$, slope 1/16 at a long probe changes phase by exactly one cycle. Its short probe changes by 1/64 cycle and breaks this alias. A missing transverse axis admits an arbitrary slope there. Even with both probes, differential pilot-versus-reference readout delays of .0004 and .0256 cycles exactly hide the .0016 slope, changing invariant energy by −1.28 ppm. Common latency at the same mark cancels at zero beat. Differential latency does not.
2. Missing one central beat turn hides $q=1+1/K$. The wrapped spatial residuals at h=.5 are at most .000489 cycles, small enough to be absorbed in the stated error. Thus a rest-frequency reading can mask +15.259 ppm.
3. Any uniform density change in an individual host cancels on conditioning. It changes the physical resources needed to achieve the conditioned dose. Nonuniform density can counterfeit distance. With true r=.125, multiply density inside each measured subdiamond by .64 and outside by 1.0444323. Both count probabilities equal those at uniform r=.25. True slope .0016 now produces the same phases as .0008 at the larger radius, corresponding to −1.28 versus −.32 ppm. A common rescaling of all spans by k and density by $k^{-4}$ preserves counts and phase ratios if the reference energy also scales by $1/k$. A calibrated reference excludes the latter ambiguity by assumption. A fundamental metric producing the same records remains allowed.

## Finite envelope and transfer to charged scattering

Take L=$2^{23}$ cycles, or $\pi L$ in the earlier model time units. Assume the same rest carrier and envelope at each port. For Fourier displacement u in cycles across this duration the unit rectangular amplitude gives density $\mathrm{sinc}^2(u)$, where sinc uses $\pi u$. The sine-squared amplitude on the same support gives
$$
 w(u)=\frac23\frac{\mathrm{sinc}^2(u)}{(1-u^2)^2}.
$$
Expanding the taper into three complex exponentials gives this result after dividing by the mean square 3/8. The limits at ±1 are 1/6. For center error at most .2 ppm, the nearest edge is at least $a=L\, .475\times10^{-6}$ away in u. Integrating the upper bound from $|\sin|\le1$ beyond both sides gives $4/[15\pi^2 a^5(1-a^{-2})^2]$ for the taper. This is .00003064. The numerical missing masses at exactly +.2 ppm are .00000725 for the taper and .01966 for the rectangle. The finite complex envelope is an incident drive model. Strict positive frequency and occupied physical channels require filtering. Infinite time tails after filtering, subsequent ringdown and finite receiver gates are separate costs.

**Exploratory calculation after scoring the pilot.** The centered taper differs from the old flat-s input by at least .5125 total variation, using the probability of $|u|<.5$. Recompute all three input columns with common weights. I used the [0359 bubble model](../LAW-0359/bubble.md), including its given widths and charged masses, and independently wrote a direct 13 by 13 inverse on the real axis. Average probabilities at $s=4(1+\Delta+u/L)^2$ with Δ the common relative center offset and pump loading .0000027. Truncate the taper at $|u|=12$ and renormalize. Discarded probability is below $1.102\times10^{-7}$, hence a bound of this size on each probability before taking ratios. Quadrature with 192 and 384 nodes agreed to $10^{-8}$. These are long-time outputs of a finite-energy envelope, with no finite readout cutoff.

|Coupling|Offset ppm|Pump converts|Mixed share of conversions|
|---|---:|---:|---:|
|Original|0|.989863|.454710|
|Original|−.2, +.2|.913100 at both|.454710, .454711|
|Doubled|0|.833027|.769498|
|Original|+15.259|.001946|.454716|
|Doubled|+15.259|.004589|.769502|

The slipped original signal is below the .002 absolute error allowance, so the mixed share there is a hidden model value with no reliable inversion. The two edge checks are samples, not a uniform theorem in detuning.

**The cost of a common spectrum.** For two identical rest tapers differing by a relative frequency translation d, total variation of their spectral intensities is bounded by the L² distance between normalized amplitudes after aligning the center phase. Apply Parseval and $|e^{ix}-1|\le |x|$. This gives $2\pi L |d|\sqrt{1/12-5/(8\pi^2)}$ using the time variance of the normalized sine-fourth intensity. Thus $|d|\le1.34\times10^{-10}$ suffices for .001 total variation. Directly comparing two carriers at .002 cycles total accumulated error would cost about 14.91 million cycles if there were no differential drift. The .025 ppm pilot drift budget is much too large for that guarantee. Splitting one common coherent drive can suppress relative errors only if the entire frequency conversion and channel preparation are independently checked. A reference energy, phase uniformity and monitored turn counts have replaced an extreme direct count cost with other physical requirements.
