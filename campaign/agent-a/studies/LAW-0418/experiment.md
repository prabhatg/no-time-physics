# A relay experiment with a clock control

![Matched relay paths, three clock groups and predicted split dependence](reset.svg)

**First build a tabletop null experiment with deliberate phase injections.** The useful observable is what changes when the probe is replaced partway through the same interval. A correlation between an arbitrary clock and an arbitrary length record is far easier to fake. All sensitivities below are forecasts. No apparatus was operated.

## What the lab records

1. Launch two distinguishable co-propagating fields from A at the same event. The through mode travels to C without a tap at B. Terminate the short copy at B. Beat it against a fresh B oscillator whose second output propagates to C. At C beat the through mode against the B mode. Store both signed phases. Pair the C beat with the B beat at **emission**, including the calibrated group delay, fiber, transponder and digitizer lags. Match carrier frequencies or reconstruct phase times with a calibrated comb.
2. In ideal matched units let the incoming phase at B be a for each A mode and the fresh phase b. The C beat is (a+l+h)−(b+s+h), with l and s the history-dependent terms on BC and h any shared additive contribution. Subtract a−b recorded at B. The residual l−s is the long path minus the two short paths. Phase differences between A copies or unmatched B outputs survive. Do not split the through field at B to monitor it. That could prepare a fresh probe under the hypothesis being tested.
3. On the same schedule interrogate three independent, co-located Ramsey ensembles of one species using one phase reference. Use [0,T], [0,pT], [pT,T]. Store separate end phases. The long ensemble remains dark at pT. Long minus both short phases cancels the intermediate oscillator phase. Match the pulse sensitivity functions by measuring each with known frequency steps. A gap at pT makes a shared oscillator visible. This is a temporal test on one worldline, independent of converting a flight time into meters.
4. Divide each phase by its calibrated angular frequency. Cross-correlate the two residuals. Start with p=.5 and positive sign fixed. Test .25 and .75 on separate blocks, then rotate the optical axes. Three simultaneous orthogonal optical residuals should sum to three clock residuals after response matching. Their difference should have zero scalar cross. Use the full predicted angular covariance and frequency dependence as overidentifying tests. A missing clock channel leaves only the optical test.

Time and length are operationally distinct here. Simultaneously measure the optical phase delay, two-color slope $\partial\phi/\partial\omega$, pulse envelope and an independent displacement reference. Dispersion, polarization or carrier dependence can signal material response. A universal phase delay proportional to frequency still need not be a moving end mirror. Compare atomic species including a nuclear reference and repeat at different heights with redshift and propagation delays corrected. A change with species sensitivities challenges the universal clock rule.

## Controls before unblinding

* Randomize preparation, bypass, direction, tag, a dummy switch with the same drive, and p in recorded blocks independently of the noise. Use alternative B locations or a surveyed delay network, retaining the same boundaries for both alternatives in each block. For passive folds the rays must stay parallel up to reversal. Measure the actual distribution after vetoes. Reject a design where acceptance depends on the residual.
* Inject additive phase upstream, downstream and on the oscillator separately, including swept delays. Demonstrate cancellation in bypass, then inject a known age-dependent response and recover its sign, amplitude, split asymmetry and cross phase. Use disjoint detector chains, shutters, blocked arms, environmental witnesses, independent clocks for time stamping, exchanged tags and lagged pairs. Randomized switching does not cure interference driven by the switch itself.
* At each frequency an oscillator with phase spectrum S and pairing error δ leaks $4\sin^2(\pi f\delta)S$. Measure response differences including atomic pulse shape, Doppler from B motion, scattered light, thermal changes and common digitizers. Bound residual correlated power using measured transfer functions and upper confidence bounds on injections. A correlation that fits within this budget is inconclusive. Preassign a systematic allowance of 10% of target covariance and report its uncertainty. Freeze cuts on separate data. Use independent accepted records or estimate long-run covariance across blocks.
* The primary forecast tests one positive real covariance at size .05. Require agreement with the held-out controls before physical interpretation. A discovery search over lags, frequencies or many baselines needs a separate trials correction. A failed transfer test invalidates the interpretation even when statistical significance is high.

## Why vary the split?

The [mathematical audit](gap418.md) separates detection of one kernel from testing a class. The running mean gives .96969, .82247, .46355 for quarter, half and three-quarter splits. The first-to-last ratio is about 2.09 even though the two segment lengths are exchanged. The maximum raw signal occurs near .2714. The midpoint instead guarantees at least .585786 times the variance of any monotone age weight. One fixed setting can be arbitrarily weak for a general weight. Uniform random splits guarantee at least **.596** times that variance for the white-innovation, equal-response, full-band problem. An explicit example puts the optimal coefficient below .600. This measures the nonconstant part of the weight. Overall amplitude remains free.

For the running mean, 8, 32 and 128 equally spaced midpoint settings give average .65446, .64599 and .64504 versus .64493 continuously. At p=.5 the range 0≤fT≤.5 catches only 5.31% of the power, .05–2 catches 53.90% and .1–10 catches 82.05%. The theorem alone gives no positive floor in a finite band without regularity assumptions. Switching dead time and trigger jitter enter before applying the bound.

## Ordinary phase readout

[Code and assumptions](pilot.py) · [results](pilot.log) · [independent calculation](phys418.py)

For two records with independent readout variances x,y and additional signal variances s,t and covariance r, use the cross-product mean. For independent Gaussian shots and known zero means, the normal approximation to the required number for size .05 and power .90 is

$$
 K=\left[\frac{z_{.95}\sqrt{xy}+z_{.90}\sqrt{(x+s)(y+t)+r^2}}{r}\right]^2 .
$$

A 200,000-replicate synthetic check at 4,096 shots using seed 418 gives size .05046, power .88947 for the weak-signal target and .88935 for a conventional common nuisance of equal covariance. Its finite-signal variance explains the deviation from .90.

Take 1 km, T=3.33564 μs, 1064 nm and a rectangular .05T launch window (167 ns). Each slice has its own birth. The optical squared weight becomes .63866. Its overlap with the unbroadened clock residual is .58178, reducing intrinsic correlation from .74536 to .59831. Assume four coherent phase samples each with $N=10\,\mathrm W\,T/(h\nu)$ detected photons, or 200 W during each window, ideal independent shot noise x=1/N in the combination. Replicate the entire optical experiment with independent noise. The matter triplet with 10⁵ atoms per ensemble has ideal variance y=3/10⁵ in radians squared at unit contrast. A 429 THz clock with pulses much shorter than a microsecond is an optimistic numerical benchmark.

|Quantity at 1 km|A=1|A=2.3176×10⁻⁷|
|---|---:|---:|
|Optical RMS in radians|2.683×10⁻¹⁰|1.292×10⁻¹³|
|10% bias allowance relative to optical shot variance|1.286×10⁻⁶|2.981×10⁻¹³|
|Two optical copies, ideal live time|181,294 s|1.070×10¹¹ years|
|Optical plus atom, accepted shots|4.67×10²⁰|8.70×10³³|

Independent 90% acceptance in each optical copy stretches the unit case to 223,820 s. Even two matter-only triplets at one second need 6.0×10¹⁸ accepted unit shots. These forecasts exclude unsuppressed technical noise and losses. The temporal and joint measurements are out of reach under these assumptions.

## Exploratory alternative for the distance channel

[Photon-count design](dark.py) · [exact conditional powers](dark.log)

Avoid reconstructing each phase from a bright beam. Compare a through mode with a co-propagating, phase-preserving mode that encounters a routing splitter at B. Terminate an unused port. Equalize intensity and delay with a passive reference and recombine at a dark output at C. This version assumes a splitter resets the register while retaining optical phase. A unitary splitter in standard optics need not erase any memory. Test complete regeneration separately with the heterodyne version. If only absorption plus re-emission resets the register, this dark-port design can fail.

Combine two independent copies' dark fields on a balanced combiner with controlled relative phase. A common signal goes to the plus port, with the minus port as control. Reverse the phase to exchange ports. This requires mutual optical coherence, aligned quadratures and matched propagation. Correlated classical sidebands follow the signal, so phase switching alone cannot validate it.

At p=.5 with .05≤fT≤2 the dimensionless integrated variance is .443272. With **10 W net detected carrier-equivalent power per copy**, each contributes rate $r=P\,\mathrm{Var}(\delta\phi)/(4h\nu)$. Model many weak modes by independent Poisson counts with equal background b per port. Conditional on total n the plus count is binomial with probability .5 under the null and $(b+2r)/(2b+2r)$ under the signal. Reject strictly above the 95th percentile for .5. The table averages the conditional tests over the total Poisson count at the design rate, truncating tails below 2×10⁻¹². Conditional size never exceeds .05. The reported size averages over those same totals. Bunching, drifts, differential backgrounds and unmodeled efficiencies can invalidate this calculation.

|Effective one-way path|Background per port per s|Signal r per s|Size|Power in one live year|
|---|---:|---:|---:|---:|
|1 km|.001|1.55×10⁻⁷|.04959|.05371|
|100 km|.001|1.55×10⁻⁵|.04959|.98670|
|100 km|.010|1.55×10⁻⁵|.04987|.33903|

These are optimistic targets **at the conditional O4a upper endpoint**, with no guarantee nature is near it. At 100 km the band is 150–5996 Hz, phase RMS 1.076×10⁻¹² rad and signal fraction 2.895×10⁻²⁵. A transmitted carrier leak alone must stay below 1.87×10⁻²³ of 10 W to fit .001/s. The half-difference in backgrounds must be below .00155 of that rate for 10% bias. A centered free Gaussian at this length has optimal end radius about .184 m. Folded vacuum paths would add scattering, mirror and history questions. A detector dark-count goal in [GQuEST](https://arxiv.org/abs/2404.07524) does not establish this total noise budget, nor the required low-frequency filtering.

**Decision.** Build and calibrate the small injected null before contemplating a long baseline. Stop scaling if the measured correlated floor, filter loss or ambiguity about reset behavior defeats the target. Even a successful photon-counting test measures only the optical part. No sensitivity in this table distinguishes the [matched fundamental register](model.md).
