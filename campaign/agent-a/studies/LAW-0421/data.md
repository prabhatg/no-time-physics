# Published tests and the size of the signal

[Model](matter.md) · [Inputs](inputs421.py) · [Evaluator](fit421.py) · [All outcomes, likelihoods, powers and prior sensitivity](fit421.log) · [Endpoint checks](solver421.log)

## Data and sign convention

Use $\eta_{AB}=2(a_A-a_B)/(a_A+a_B)$ for acceleration toward the attractor, and $\Phi=-GM/R$. A source S induces $\delta\phi=d q_S\Phi/c^2$ where q is now **per unit d**. Consequently $\eta_{AB}=a q_S(q_A-q_B)$ at leading order and $k_X=c^2\partial_\Phi\ln X=a q_S q_X$. The exact point-mass acceleration denominator adds $1+a q_S(q_A+q_B)/2$. Its correction is negligible at the small limits. These are long-range unscreened comparisons. T uses the massless PPN prediction $\gamma-1=-2a/(1+a)$ with dynamical mass calibration. Applying that same formula to nonmetric controls would require a new analysis of photon propagation, ephemerides, bodies and units.

|Measurement used|Published input|Source and qualifications|
|---|---|---|
|Cassini γ−1|$(2.1\pm2.3)10^{-5}$|[Bertotti et al.](https://www.nature.com/articles/nature01997), already used in 0420|
|Earth Ti alloy minus Pt alloy|$(-1.5\pm2.3\pm1.5)10^{-15}$|[MICROSCOPE final](https://arxiv.org/abs/2209.15487), [composition](https://arxiv.org/pdf/1909.10598), 90/6/4 Ti/Al/V and 90/10 Pt/Rh by mass|
|Earth Be−Ti|$(.3\pm1.8)10^{-13}$|[Rotating balance](https://pubmed.ncbi.nlm.nih.gov/18352252/)|
|Earth Be−Al|$(-.7\pm1.3)10^{-13}$|[Summary of terrestrial results](https://arxiv.org/pdf/2101.02096), exploratory calibration|
|Earth Rb-85 minus Rb-87|$(1.6\pm1.8\pm3.4)10^{-12}$|[Asenbaum et al.](https://arxiv.org/pdf/2005.11624), use phase order 85−87. Reverse sign stress in logs.|
|Sun Be−Al|$(.66\pm.61)$ fm/s² divided by .0059 m/s²|[2026 solar torsion study, eqs. 2–3](https://arxiv.org/pdf/2602.02815), auxiliary. Their published 95% bound is $2.1\,10^{-13}$, distinct from our directional recast.|
|α drift and solar slope|$(1.8\pm2.5)10^{-19}$/yr and $(-2.4\pm3.0)10^{-9}$|[Optical ratios](https://arxiv.org/pdf/2301.03433), Yb E3/E2|
|α drift update|$(2.4\pm2.7)10^{-19}$/yr|[2026 ytterbium study](https://arxiv.org/abs/2609.26775), overlapping comparison, separate sensitivity check|
|Proton/electron μ drift and solar slope|$(-8\pm36)10^{-18}$/yr and $(7\pm45)10^{-8}$|[Lange et al.](https://arxiv.org/abs/2010.06620), conditional published extraction using other α and quark inputs|
|Variation of local G|$(-5.0\pm9.6)10^{-15}$/yr|[Lunar laser ranging](https://arxiv.org/abs/2012.12032), exploratory added after the primary analysis|

Use the stated order and signed potential for solar slopes. Reversing the interpretation of a solar slope replaces y by −y in the endpoint formula below. Surveyed acceleration directions, species separation and clock schedules are supplied. Summaries lack raw covariance, run cuts, discarded events and environmental histories. No claim about successful detections per preparation is inferred from them.

## What strength is allowed?

Entries are separate nominal 95% upper endpoints on $a=d^2$ for the three **different** scalar directions. A dash means no leading sensitivity. NA means no matching inference attempted.

|Test|Full trace T|QCD only G|Electromagnetic only E|
|---|---:|---:|---:|
|Cassini|8.416×10⁻⁶|NA|NA|
|MICROSCOPE|—|1.154×10⁻¹²|1.448×10⁻⁹|
|Earth Be−Ti|—|4.941×10⁻¹¹|7.993×10⁻⁸|
|Earth Be−Al|—|2.989×10⁻¹¹|1.302×10⁻⁷|
|Earth Rb isotopes|—|1.113×10⁻⁶|4.031×10⁻⁵|
|Sun Be−Al, Gaussian recast|—|5.696×10⁻¹¹|8.943×10⁻⁸|
|Solar α|—|—|3.972×10⁻⁶|
|Solar μ|—|9.030×10⁻⁷|1.87, outside weak-amplitude comparison|
|α drift, specified roll|—|—|8.759×10⁻¹⁵|
|α drift update, same roll|—|—|1.154×10⁻¹⁴|
|μ drift, specified roll|—|1.334×10⁻¹⁰|2.604×10⁻⁴|
|Lunar G drift, specified roll|2.767×10⁻⁶|NA|NA|

All include zero. For example T at $a=10^{-6}$ passes even with the illustrative roll. Positive amplitudes sufficiently close to zero survive all applicable tests in each column. No finite minimum is predicted. There is no joint 95% assertion from intersecting marginal intervals. The full trace cannot explain a future confirmed material contrast under the present assumptions, regardless of d. Realistic weak-equivalence tests could also contain suppressed self-gravity contributions, composition-dependent screening or apparatus effects outside these calculations.

**An especially clean pair of tests.** For E alone, eliminating the *solar* charge gives $\eta_{\odot,\mathrm{Be-Al}}=(Q_e^{\rm Be}-Q_e^{\rm Al})k_{\alpha,\odot}=-.00101976\, k_{\alpha,\odot}$. No solar abundance model remains. Interpreting the reported solar 95% limit as a magnitude ceiling gives $|k_{\alpha,\odot}|\lesssim2.06\times10^{-10}$, about 15 times smaller than the optical one-sigma uncertainty. This transfer depends on the composition model and common range, and it fails with another independent mass coupling. It compares the same attractor. Solar and terrestrial slopes cannot be exchanged. The published upper limit and our signed Gaussian calculation use different conventions. For scale, the quoted .66±.61 fm/s² corresponds to $(1.12\pm1.03)10^{-13}$ before inversion. If treated as a signed Gaussian, a conservative two-sided absolute ceiling is $3.15\times10^{-13}$ or $3.09\times10^{-10}$ on the slope.

**Drift is conditional.** For $u=\dot\phi/H_0$ take u=.1 and $H_0=70$ km/s/Mpc solely as an example. Drifts are $d\,q_X uH_0$, with $q_G=2$ for local G in T since $G_{\rm lab}=G_*A^2(1+d^2)$. All quoted drift strength limits rescale as $(.1/u)^2$ for nonzero u, and disappear at u=0. The lunar estimate crosses Cassini at $|u|=.0573$. A freely evolving scalar with fixed cosmological boundary conditions needs an equation-of-motion solution before this scenario can be claimed. This illustrative quasi-static drift is separate from the stationary vacuum used in the noise experiment. For G, varying the proton mass fraction from .03 to .07 moves the μ drift endpoint to $1.28$–$1.39$ times $10^{-10}$. The μ estimates inherit the original hyperfine and quark priors. A G-induced variation of $X_q$ is correlated with μ. The published μ summary alone cannot deliver a model-consistent joint exclusion without the underlying ratio likelihood and its nuclear sensitivities. Treat those cells as projected sensitivities.

## Statistics and robustness

For each scalar summary y with Gaussian SD s, add stated statistical and systematic errors in quadrature. Use $\log(L/L_0)=g(y-g/2)/s^2$ for predicted shift g. For $g=C a$, orient toward the sign of C. Invert a size .05 one-sided test to get $(1.644854s+\mathrm{sgn}(C)y)/|C|$. For Cassini use $t=1.644854s-y$ and $a=t/(2-t)$. For $g=C d$ allow both signs and project the central interval to $(|y|+1.959964s)^2/C^2$. The latter is conservative for the magnitude. At shift $v=|g|/s$, power is $\Phi_N(v-z)$ with z the one-sided cutoff. For two-sided tests use z=1.959964 and add $\Phi_N(-v-z)$. All two-sided null p-values exceed .27. There is no discovery search or multiplication of these summaries. See the executable log for each row.

|Case|Power at a=10⁻⁵|a for 90% power|BF zero/free, flat a|BF zero/free, flat absolute d|
|---|---:|---:|---:|---:|
|Cassini T|.219|3.365×10⁻⁵|126.6|12.23|
|Material or dimensionless ratios T|.05|unreachable|1|1|
|MICROSCOPE G|≈1|3.073×10⁻¹²|1.119×10⁹|35,882|
|MICROSCOPE E|≈1|1.933×10⁻⁹|735,088|838.5|
|Rb E|.128|5.724×10⁻⁵|28.3|5.30|
|Lunar T with roll|.997|4.724×10⁻⁶|857|32.9|

Evidence divides the zero likelihood by its prior average over $0\le a\le .001$, using both indicated measures and equal signs for drift. The wide priors heavily penalize detectable alternatives. The large Bayes factors compare a specified broad alternative to a point null. They cannot establish an origin of spacetime. Extrapolated large residuals are stress tests. One scalar amplitude has Fisher rank one wherever its slope is nonzero and zero for a blind comparison. Parameterizing static tests by d loses the derivative at d=0 and leaves its sign unidentified. In drift alone $(d,u)$ has rank one away from the joint origin and zero there. A sensitive static test plus drift gives rank two at nonzero d with nonzero response coefficients. Unknown source products and nuclear sensitivities add degeneracies, detailed in the [inverse study](inverse.md).

Changing from the alloys to pure Ti and Pt moves the G satellite limit to $1.161\times10^{-12}$ and E to $1.405\times10^{-9}$. Replacing the Fe/Si proxy by either pure component moves E across $(1.20,1.61)10^{-9}$. Nuclear surface uncertainty can even reverse the G rubidium response. The Earth and solar mixtures are simplified inputs. Actual composition, radial weighting, binding errors, material certification, external fields and systematics need a dedicated analysis before precision use. The Gaussian endpoints check a specified model of the summaries, with no raw-data refit.
