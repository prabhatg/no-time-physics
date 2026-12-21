# Can a clock built from intervals see gravitational redshift?

[Forecast saved before simulation](redplan.md) · [Reader and generator](red.py) · [Scores](red.log) · [Previous order reader](../LAW-0373/geometry.md)

**The reader detects a finite pulse stretch in two curved backgrounds under homogeneous proper sampling. A freely varying recording rate can erase both effects while leaving three other checks apparently successful.** This tests what can be read after a world and a protocol have been chosen. It leaves the choice of world, the equation sourcing the curvature and the stability of physical oscillators open.

## Which durations?

Use $c=1$ and the 3+1 chart $ds^2=Ω^2(-dt^2+d\mathbf x^2)$. Compare flat space, $Ω=1+0.008x+0.002x^2$ on a local static patch, and $Ω=(1-Ht)^{-1}$ with $H=0.2$. The weak example deliberately changes the conformal scale only. It lacks the independent cone response of the [0367 exterior](../LAW-0367/gravcheck.md). It does not model Earth.

The central reference C is at $x=0$ over $[-T/2,T/2]$, $T=1/40$. For a straight tagged track with coordinate velocity v and center $(t_c,x_c)$ the duration target is the integral of $Ω\sqrt{1-v^2}$ over the chart span T. The generator and scorer use these coordinates. The reader receives twelve integers in protocol order.

* Emit two pulses at the endpoints of C. At $x=1$ the reception interval P centers on $t=1$ since null rays are unchanged. Its duration divided by C is the pulse stretch. The frequency transfer over the pair is its reciprocal. In de Sitter the exact stretch is $\log[(1-H+HT/2)/(1-H-HT/2)]/\log[(1+HT/2)/(1-HT/2)]$.
* Over the central chart interval use a second supported clock F at $x=1$ in flat and weak static space. For de Sitter fix areal radius $Ω x=1$ instead. This gives $v=-H$ and an exact elapsed ratio $\sqrt{1-H^2}$. Both static observers span equal increments in static time since it equals $-\log(1-Ht)/H$ plus a function of fixed radius. This comparison differs from the expanding comoving pulse experiment.
* M follows $x=.6t$ over the central span. It gives the familiar .8 factor with a tiny static correction. It tests one prepared velocity and includes acceleration wherever required to maintain the track.

## Separate length target

Two incomparable tags at $x=±.3T$, $t=0$ define an induced slice length $\int Ω(0,x)dx$. The four anchors at the same two x values and times $±T$ each define an upright interval U to the same-side tag and a slanted interval D to the opposite one. For counts N put $S=\sqrt N$. Read each time ratio as $(N_i/N_C)^{1/4}$ and the spatial ratio as

$$
\widehat L=\sqrt{\frac{\sum_{a=1}^{4}(S_{U_a}-S_{D_a})}{4S_C}}.
$$

The subtraction cancels the common squared time span in the flat noiseless limit. No pulse or moving-clock count enters it. All four comparisons share C as the unit. The preparation supplies aligned anchors, equal spans and the slice. An arbitrary antichain carries no such guarantee. The spatial scale only probes a short central segment, with no sensitivity here to percent-level length changes far from the origin.

## Exact mean counts and finite draws

The twelve intervals get distinct random color channels of a common Poisson process. Each untagged point draws one of twelve colors uniformly. Counting its assigned color in each designated interval gives independent Poisson totals even when intervals overlap. A later observer can collect the records. The simulation samples these sufficient counts directly. The retained budget B is the mean for one flat upright interval per color. In a homogeneous experiment the mean in interval i is $B V_i/(πT^4/24)$.

For the static example average the degree-eight polynomial $Ω(x_c+X)^4$ over a boosted flat diamond and multiply by $(1-v^2)^2$ to get the normalized volume. If u is the absolute rest time divided by the rest half-span, its density is $4(1-u)^3$. A coordinate z of a uniform unit three-ball has density $3(1-z^2)/4$. Then $X=(T/2)[(1-u)z±vu]$ with independent fair sign. Polynomial moments in the code are beta integrals.

For de Sitter let $u=H^2T^2(1-v^2)/[4(1-Ht_c)^2-H^2T^2]$. This is $\sinh^2(H\tau_{geo}/2)$ for geodesic tip separation. The [de Sitter diamond volume](https://arxiv.org/abs/0706.0603) divided by the same reference is

$$
\frac{32}{(HT)^4}\left[\log(1+u)-\frac{u}{1+u}\right].
$$

A diamond depends on its tips. The elapsed time down an accelerated track can differ. Arb at 180 bits checks geometric inputs, noiseless biases and leading cost estimates with radii below $10^{-28}\max(1,|x|)$ before decimal rounding. Random draws, comparisons and binomial quantiles use ordinary numerical libraries. The worst homogeneous limiting relative error here is $1.013×10^{-5}$ rounded up, on the de Sitter length. More events at fixed T cannot eliminate that bias.

## Results

4096 trials per cell. A pass requires relative error at most .001. Columns after L give joint successes at the specified B.

|History|P/C|F/C|M/C|L/C|100|10⁶|10⁹|
|---|---:|---:|---:|---:|---:|---:|---:|
|Flat|1|1|.8|.6|0|3717|4096|
|Weak static|1.01|1.01|.80000003|.6000000225|0|3667|4096|
|de Sitter|1.250001465|.979795897|.8|.59999875|0|3677|4096|
|Weak static, inverse density|same|same|same|same|0|0|0|
|de Sitter, inverse density|same as de Sitter|same|same|same|0|0|0|

Here “same” refers to the corresponding homogeneous geometric target. The [log](red.log) gives each marginal and joint Clopper–Pearson interval with Bonferroni adjustment over 75 rates. At the top budget the familywise 95% lower bound is .998047 for each perfect cell, the upper bound .001953 for each zero. The homogeneous high-budget mean retained count ranges from 9.048 to 10.412 billion per trial. Marking all underlying records would require at least twelve times the largest individual interval mean over the union, with additional cost for deployment and readout.

Set the local proper recording density proportional to $Ω^{-4}$. The whole untagged process then has flat chart intensity and exactly the same order distribution as flat space with the same tagged trajectories. Both curved P tests give zero successes at the high budget. The weak static F also fails. The de Sitter F passes all 4096 because the flat trajectory has speed .2. Both M and L pass all 4096 in both rivals. The ruler and moving clock therefore cannot certify the redshift interpretation. In general the process reads $h=ρ^{1/2}g$ up to normalization. A fundamental metric with matching statistics remains possible.

## Experimental scale

For independent, nearly equal Poisson means n the fourth-root ratio has leading standard deviation $1/\sqrt{8n}$. The final column estimates n **per interval** for that statistical noise alone to reach the indicated fractional frequency scale. It illustrates costs for single synthetic pairs. It does not reanalyze the experiments or assign them a common confidence convention.

|Experiment|Reported comparison|Illustrative frequency scale|n|
|---|---|---:|---:|
|[Pound and Rebka](https://doi.org/10.1103/PhysRevLett.4.337), [numerical summary](https://einstein-new.stanford.edu/RESOURCES/KACST_docs/KACSTlectures/KACST-IntroPhysicsInSpace..pdf#page=17)|Reversed height difference $(5.13±.51)×10^{-15}$, about 10% uncertainty|$.51×10^{-15}/2$|$1.92×10^{30}$|
|[Gravity Probe A](https://doi.org/10.1103/PhysRevLett.45.2081)|Original agreement at 70 parts per million. Delva et al. use a later $1.4×10^{-4}$ bound.|$4×10^{-10}×70×10^{-6}$|$1.59×10^{26}$|
|[Galileo, Delva et al.](https://arxiv.org/abs/1812.03711)|Redshift anomaly $(+.19±2.48)×10^{-5}$ at one sigma|$2.5×10^{-11}×2.48×10^{-5}$|$3.25×10^{29}$|
|[Galileo, Herrmann et al.](https://arxiv.org/pdf/1812.09161)|Converted gravitational parameter $(4.5±3.1)×10^{-5}$|$2.5×10^{-11}×3.1×10^{-5}$|$2.08×10^{29}$|

The rocket and satellite multipliers $4×10^{-10}$ and $2.5×10^{-11}$ are illustrative assumed potential signals. The Galileo analyses overlap and are not combined. Converting a reversed contrast into a one-way scale assumes symmetry. Real clocks, Doppler removal, trajectories, noise correlations and systematics require a separate model. Even the small synthetic curvature biases here can exceed the target frequency scales by many orders. Agreement to .001 in a duration ratio is far from the quoted precision in a redshift anomaly.
