# Tests with no event timestamps in the response

The [protocol](gate.md) was [frozen before scoring](https://github.com/prabhatg/no-time-physics/commit/c6085f9ea29924166abe1d8e207229b447bcf3ad). All are retrospective comparisons with published summaries. The response can be integrated over time even though the apparatus and some calibration data use ordinary clocks. These datasets are **not** three direct observations of an internal counter.

## Two primary families

**Odd neutral meson pairs.** [Independent audit](meson-audit.md) · [program with inputs](mesoncheck.py) · [results](mesoncheck.log). The time-integrated mixed fraction in the symmetric-width idealization is $\chi=(1-|C|^2)/2$. Four direct Υ(4S) entries retained by PDG 2024 are used separately. This uses neither the LAW-0491 time bins nor a derived world average. All lie within the phase-independent bound $\chi\le4/9$.

At the external timed calibration $x=.761035$, the [CLEO 2000 measurement](https://arxiv.org/pdf/hep-ex/0005013#page=9) gives .198 ± .013 ± .014 versus fair .17611 and ordinary .18338. Conditional likelihood ratio .699 for fair versus ordinary, fair residual 1.14 standard deviations. All four fair residuals are smaller than the .025/4 two-sided threshold of 2.734. Power at the ordinary prediction is only .010 for this comparison. Fast strange-meson mixing should give a much stronger test, but the tabulated fraction found by the reviewer uses timed oscillation inputs. It would be circular to score it. A genuine integrated odd-pair measurement needs parity control, tag and efficiency corrections and a width-difference model.

**Biexciton photon pairs.** [Independent audit](dot-audit.md) · [program with pixel readings](dotcheck.py) · [results](dotcheck.log). The [Huber et al.](https://arxiv.org/pdf/1801.06655#page=5) scan reports a fixed Bell projection. The necessary directly comparable modulus series was unavailable. Do not spend the second .025 as if the projection were the modulus. On five digitized settings the low and high projections are about .960 and .635. With a fixed calibrated entrance and phase convention the fair prediction at the upper endpoint is about .700. Allowing an initial phase of .325 times the increment to match the endpoint gives .946, .867 and .753 at the three interior settings versus .942, .862 and .762. This is an exploratory nuisance fit. Independent phase observations are needed. Neither the fair law nor a universal loss of coherence is established.

## Exploratory third experiment · Directional X-ray scattering

[Togawa et al., PRL 133, 163202 (2024)](https://doi.org/10.1103/PhysRevLett.133.163202). Use [preprint page 4, Fig. 3 and Table I](https://arxiv.org/pdf/2408.12227#page=4). The black markers are the ratios of yields parallel and perpendicular to the incident polarization for resonant scattering by helium-like nitrogen. I digitized all six from a 1224 × 1584 rendering, using the enlarged insets for n=2,3. The original experiment neither proposed nor tested this event rule. No fitted red points entered our data. [Input pixels and calculation](hanle.py) · [output](hanle.log).

At low intensity the two circular intermediate channels have Zeeman energies ±b, where $b=g\mu_B B$, and natural full width Γ. With broad incident radiation and energy-independent collection across each narrow doublet, take amplitude denominators $f_\pm(E)=1/(E\mp b+i\Gamma/2)$. Ratios of integrated squared sums and differences give

$$
u=\frac{\int2\Re(f_+^*f_-)\,dE}{\int(|f_+|^2+|f_-|^2)\,dE}
=\frac1{1+x^2},\qquad x=\frac{2b}{\Gamma},\qquad R=\frac{1-a u}{1+a u}.
$$

The integral follows by closing the contour on one pole, or by [direct quadrature](hanle.py). This is the **ordinary stationary scattering prediction**. The paper's monochromatic Eq. 8 at exact line center is not the broad-beam ratio. Direct midpoint integration with a Gaussian incident standard deviation of 50 meV, illustrative for an approximately .1 eV beam, changes u by under .0004. Doubling from 32,768 intervals changes the result by less than $10^{-8}$. For the event hypothesis replace u by $\Re C_s$ or by $\Re[e^{i\lambda\theta} C_s]$ to stress the phase assigned to the first exit.

Use B=.85 T and g=1 for the singlet P state. Use the authors' **theoretical AMBiT lifetimes** to set $\Gamma=\hbar/\tau$ rather than their lifetimes inferred from these same ratios. The dimensionless x values therefore test a conventional atomic input combined with the proposed response. In a symmetric collection approximation the single common contrast a accounts for finite angular acceptance and polarization. Determine a separately for each candidate using only n=2. Treat detector gain ratio as one in the primary recast. This is a simplified analyzer, not a replication of the authors' angular integration.

| n | Theory τ, ps | x | Observed ratio ± plotted bar | Fair direct | Ordinary | Fair half step |
|---:|---:|---:|---:|---:|---:|---:|
|2|.5539|.083|.0392 ± .0069|anchor|anchor|anchor|
|3|1.844|.276|.0755 ± .0024|.0628|.0723|.0730|
|4|4.346|.650|.2611 ± .0286|.1557|.2087|.2130|
|5|8.445|1.263|.516 ± .183|.317|.472|.486|
|6|14.51|2.169|.786 ± .146|.450|.719|.749|
|7|22.79|3.407|.892 ± .136|.514|.862|.914|

For a descriptive residual comparison take the plotted half bars as independent standard errors. Propagate the common first-point uncertainty as a rank-one covariance term on the five remaining rows. The quadratic residual sums are **27.27** for fair direct, **3.48** for ordinary, **2.79** for a half-step initial phase and **134.15** for no phase. A model with completely lost interference gives unity and already misses the small n=2 ratio. The half-step variant was investigated after seeing the discrepancy. Fitting the initial fraction on a .005 grid gives .545 with score 2.43. Increasing s from .5 to .95 lowers the direct score to 4.56. With independent ±10% stress on x and detector gain the ordinary scores span 1.16–13.97 and fair direct 15.83–41.46. These are sensitivity calculations, not measured nuisance ranges.

There is also a **phase-calibration-free test**. In the direct start convention $u\ge1/3$ for every fair step angle. The first reading implies $a\ge(1-R_2)/(1+R_2)$ since $u\le1$. Therefore $R_n\le(1+2R_2)/(2+R_2)=.5288$. The mean for the exploratory high group n=5–7 is .7314 ± .0902 including the anchor. The nominal difference of 2.25 standard errors falls to about 1.60 at pairwise correlation .5 of the three upper rows. Moving the markers two pixels against the effect gives 2.16 at independence. Allowing n-dependent collection would require effective contrast ≤.171 at the last central value versus ≥.925 at the first for the direct model. Covariances, backgrounds, widths, polarization and detector response as functions of energy are not fully known. A shifted entrance removes the premise of the ceiling.

The data give a reason to drop the universal **direct** fair rule as a preferred explanation. They cannot establish a half-step law. The clean follow-up is the [two-gap test](harmonics.md), which uses both quadratures, conditions on a measured first modulus and needs no time tags for the exit.
