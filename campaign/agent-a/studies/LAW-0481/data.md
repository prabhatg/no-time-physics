# What the existing experiments decide

[Locked design](gate.md) · [Electron addendum](electron.md) · [Transcribed estimates](data.csv) · [Calculation](score.py) · [Results](score.log)

This is a reanalysis of published summaries, without raw trajectories. The approximate lithium visibility was public before the [lock](https://github.com/prabhatg/no-time-physics/commit/64b2839d2a66f8f2165be506d898f947e20ecf27). No numerical target was used to change the exchange rule. The later B challenge was known to be incompatible with the endpoint when documented.

## Lithium-6 — high contrast tests a large defect

[Preiss et al., Fig. 2, Eqs. 1, 2 and 5 and Methods](https://arxiv.org/pdf/1811.12939). The two-source experiment at 1.7 μm gives fractional modulation $y=0.79\pm0.02$. It is the explicit numerical pair fit with quoted uncertainty. The distinct crossed-trap series in Fig. S1 has a shorter spacing plotted near 1.6 μm without printed numerical estimates. We also score that leftmost point approximately below to cover the spacing ambiguity. These are separate configurations.

For equal envelopes and no interactions, two assignments of equal magnitude at relative phase φ give a normalized second-order correlator $(1-p\cos\phi)/2$ for two sources. Here φ is the wave-number difference times their separation. Contrast means oscillation amplitude divided by baseline. The raw cosine coefficient at baseline 1/2 is half that contrast. Use the authors' reported percentage. With nonnegative attenuation A taken independent of p, the fitted contrast is modeled as $Y\sim N(Ap,s^2)$, $s=.02$. We assume their parenthesis error is one standard deviation. The free fit offset, momentum remapping and systematic uncertainty of the transfer are not separately measured by that error.

With A uniform on $[a,1]$, the marginal likelihood for p>0 is

$$
 m_p(y)=\frac{\Phi((p-y)/s)-\Phi((ap-y)/s)}{(1-a)p}.
$$

Use the zero-mean Gaussian density at p=0. The free alternative has independent p uniform on [0,1]. Quadrature of the p mixture agrees with the separate product-density integral to relative tolerance $10^{-10}$. Primary a=0, stress a=.7. Equal prior odds for interpreting evidence ratios. The a=.7 range conditions on high instrumental quality.

|Comparison|Result conditional on the transfer|
|---|---|
|Uniform A, p=1 versus 1/2|log₁₀ BF 46.917. The gap from the highest half-strength mean is 14.5 reported errors. Avoid interpreting an extrapolated Gaussian tail as discovery.|
|Uniform A, p=1 versus free p|BF 4.237. Under a=.7 it is 4.2365. Models with p≥.79 can put the mean exactly at the data by adjusting A.|
|Endpoint versus ordinary fermions with identical A|BF 1 exactly, at every data value.|
|Profile A in [0,1]|log₁₀ likelihood ratio 45.655 against the half point. With no upper limit on A, both nonzero points fit exactly.|
|One-sided 99% lower bound|$p\ge .743473$ since $Ap\le p$. This says little about a microscopic defect near zero.|
|Fig. S1 spacing check|Approximate .82 ± .04 from the graph, log₁₀ BF 14.905. Even .78 ± .05 gives 7.669. These graph readings are sensitivity checks only.|

The one-sided test uses the largest null mean .5. Adding the BF≥100 requirement moves the contrast threshold to .551517. The BF increases with y because the endpoint mixture adds higher means to the half-point uniform mixture, with Gaussian location likelihood ratios increasing in y. Combined worst size .005, power essentially one at A=.8 and 1 for p=1. At four times the noise, power at .8 is .880. At six times the noise the decision fails. An additive correction of −.2385 also defeats the combined decision. Zero and half injections do not reject. The .75 and .8 injections do. None of this estimates the probability of a faulty instrument.

### What can fake the rejection?

Only about 80% of two-atom records survived selection on preparation and detection, about 60% for three. Pairs closer than roughly 30 μm in the image were unresolved. The team fitted away from the central blind spot. They separately discuss trap misalignment, corrections to momentum coordinates optimized for contrast and coherence length, and checking two hyperfine ensembles for independence. A detector can change the fitted shape as well as attenuate it. No direct count of same-orbital double occupation is present.

**Exact selection counterexample.** For a uniform relative-phase exposure with true fringe $1-.5\cos\phi$, accept with probability

$$
 f(\phi)=.8\frac{1-.79\cos\phi}{1-.5\cos\phi}.
$$

The range is [.336,.954667]. The integrated retained fraction is .8, yet the normalized accepted fringe is exactly $1-.79\cos\phi$. Independent uniform input phases keep both singles flat. This is a rival with additional detector freedom, not an allegation about the experiment. It shows that the total survival fraction and a fringe alone do not validate $A\le1$ as the only nuisance. A nonuniform envelope or calibrated pair-efficiency map further constrains the example. See the 4096-phase check and Z3 extremal witness.

The same paper reports connected three-body structure after subtracting disconnected correlations and agreement with Wick predictions (Eq. 4, Fig. S4). It does not supply a separately calibrated dimensionless three-cycle coefficient with the required joint uncertainty under the two-source settings. **No closure score.** We cannot treat the image as a measurement of $.79^{3/2}$.

## Helium — independent sign, failed common calibration

[Jeltes et al., Supplementary Table 1](https://arxiv.org/pdf/cond-mat/0612278#page=15). We use positive for an antibunching dip and negative for bunching. At 0.5 μK, helium-3 gives +.078 ± .003 and helium-4 gives −.033 ± .003. The former has the expected fermion sign and the latter the opposite sign. The other helium-3 fits are +.054 ± .004, +.040 ± .003 and +.108 ± .003 with the lens for the last case. All signed deviations from zero exceed 10 quoted errors under a Gaussian fit interpretation. Do not multiply them. Systematics and resolution dominate any extreme tail interpretation.

A deliberately naive identical A with unit exchange magnitudes misses the difference in absolute 0.5 μK contrasts by 10.61 combined errors assuming independence. Even their resolution calculation gives a ratio around 1.5 versus the reported 2.4 ± .2. This warns against universal visibility transfer. Removing lithium leaves a sign check and no corresponding high-contrast rejection of p=.5.

## Copper and carbon — the extra gate stops at size

The proposed symmetric weight for electrons is exactly zero. The interval requested by [B](https://github.com/prabhatg/no-time-physics/pull/1021) is $[2.47\times10^{-44},2.47\times10^{-43}]$ using the particular VIP-2 Bayesian construction. Its intersection with {0} is empty. The nonzero test stops here. The following comparisons concern only the endpoint. A zero ratio is not odds in favor of this mechanism.

|Experiment and scope|Published quantity|Extra signal divided by limit|
|---|---|---:|
|[Ramberg–Snow](https://doi.org/10.1016/0370-2693(90)91762-Z), [conversion summarized here](https://doi.org/10.1038/s41598-025-25444-z)|Fresh electrons in Cu, $\beta^2/2<1.7\times10^{-26}$|0|
|[Early VIP-2](https://arxiv.org/pdf/1705.02165#page=4), Eq. 3|Cu, $4.2\times10^{-29}$ at the stated 99.7% convention|0|
|[Porcelli et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12644992/), Eqs. 15 and 20|Cu, 90% upper bounds $2.47\times10^{-43}$ Bayesian and $2.57\times10^{-43}$ modified frequentist, same spectra|0 in each|
|[Borexino](https://arxiv.org/abs/0911.0548), 485 days|Carbon-12 nucleon gamma lifetime ≥ $5.0\times10^{31}$ years at 90%, hence rate ≤ $2.0\times10^{-32}$ per year|0 for a separate negative-exchange nucleon branch|

One direct exploratory likelihood check uses early VIP-2's own 34-day normalized difference, 2222 on less 2181 off giving $41\pm66$ counts. Under their summary error, zero extra counts gives z=.621, two-sided p=.534 and likelihood .825 of a freely fitted nonnegative excess. This does not distinguish exact exchange mechanisms. The [2019 status report](https://arxiv.org/abs/1903.08861) discusses detector upgrades and the new-electron assumption. The newer encounter model changes the mapping from a null spectrum to a microscopic bound. We neither combine those results nor infer a probability from a nuclear lifetime. See [physical review](physical-audit.md).
