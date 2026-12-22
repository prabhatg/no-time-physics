# An observable held out of the charged fit

## What was measured

The [lock](freeze.md) predates the fit and score. The measurements were already public. The prediction is structural, a point mass at zero appearance over the complete frozen boxes. Empty charged support means **no posterior conditional on successful charged matching**. This second calculation is a separate retrospective confrontation with data.

|Channel|Observed|Background summary|Upper tail at zero|Free signal / zero evidence|
|---|---:|---:|---:|---:|
|[T2K](https://arxiv.org/abs/1311.4750), electron candidates|28|4.92 ± .55|1.1131 × 10⁻¹¹|2.9714 × 10⁸|
|[NOvA primary](https://arxiv.org/abs/1601.05022), far detector|6|.99 ± .11|.00063873|38.051|

Only these aggregate counts enter. T2K's background convention and NOvA's near-detector extrapolation (quoted systematic uncertainty) are accepted as conditional summaries. Flux, spectra, cross sections and reconstruction are not refitted. No overlap with additional releases is counted. A full null simulation would need to repropagate the intrinsic beam, solar terms, muon disappearance and misidentification under the new law. The [joint 2025 analysis](https://arxiv.org/abs/2510.19888) includes electron-like spectra and reactor-constrained fits within an oscillation model. Its reported ordering or δ odds cannot be used as likelihoods for a decoupled family.

## Likelihood, penalty and sensitivity

Let the background mean have a gamma distribution with shape $k=(b/d)^2$ and rate $b/d^2$ from each mean b and deviation d. Draw Poisson counts conditional on rates. Marginal counts have mass $p^k h_n$, $p=k/(k+b)$ and $h_n=(k)_n(1-p)^n/n!$. Independently add one nonnegative signal mean per sample with exponential mean $M=c b_{\rm original}$. Marginal signal counts are geometric with $r=M/(1+M)$. The evidence ratio is

$$B=\frac{\sum_{j=0}^{n} h_j(1-r)r^{n-j}}{h_n}.$$

This integrates both free intensities with their normalized priors. [Code](appearance.py) uses rational ratios and 75-digit tail arithmetic checked against SciPy. Conditional independence gives $B_\mathrm{joint}=1.13065\times10^{10}$ at c=1, reciprocal $8.84450\times10^{-11}$. Each upper tail also beats the preregistered .025 cutoff. T2K alone carries the main result. The two separate intensity priors are a flexible detector alternative, not a global PMNS fit.

|Background convention|c=.3|c=1|c=3|c=10|
|---|---:|---:|---:|---:|
|Published|3.61 × 10⁶|1.13 × 10¹⁰|1.83 × 10¹¹|1.50 × 10¹¹|
|Double deviations|2.06 × 10⁴|4.72 × 10⁷|7.40 × 10⁸|6.04 × 10⁸|
|Double means and deviations|70.68|5534|25379|13150|

All cells meet the rejection rule. [Exact ratios evaluated numerically](appearance.log). The fixed-metric copy predicts the same zero and loses identically. Its BF against the record model is one.

**Current checks, no extra score.** The model has one electron-coupled light eigenstate, with no solar or atmospheric electron mixing among light states. [JUNO](https://arxiv.org/abs/2609.37895) finds $\sin^2\theta_{12}=.3036\pm.0064$ and [Daya Bay](https://arxiv.org/abs/2211.14988) $\sin^22\theta_{13}=.0851\pm.0024$ in their respective oscillation analyses. The discrepancy precedes any ordering or octant question. Treating the local fit errors as Gaussian tails to a singular boundary would be unsafe. No double counting.

## Cross-sector consistency

* **Unification.** The conditional background is Spin(10) to $SU(3)_c\times SU(2)_L\times SU(2)_R\times U(1)_{B-L}$ to SM, complex 10, real 45 and complex 126. Real index 80 below 152. No extra propagating species. [0410](../LAW-0410/register.md) supplies the gauge running and [box](../LAW-0410/box.log). Perturbative gauge viability does not guarantee this effective vertex arises from its renormalizable scalar potential. The measured charged obstruction precedes such a claim. Neutrality is unchanged.
* **Nuclear.** For a co-located complete family the relative local QQQL overlap is one. In the old degenerate-vector normalization the earlier aligned gauge-only log lifetime floor 35.125 times the unitary correction in linear units gives $10^{35.125}(1+.974^2)^2/4=1.266\times10^{35}$ yr, above [Super-K](https://arxiv.org/abs/2010.16098) $2.4\times10^{34}$ yr. This is a counterfactual control. Scalar exchange is uncontrolled. No successful branching forecast.
* **Vacuum and dark matter.** A top Yukawa alone in its five-error interval would give $D\ge174.1(y_t-5\sigma_t)$ GeV and $M=M_I/.57$. In this tree convention $2D^2/(\sqrt{M^2+4D^2}+M)\ge10.8789$ keV for its lighter partner with nearly full active mixing. This scale check assumes the locked real up matrix and the common right mass. It is incompatible with standard thermal light-neutrino phenomenology. A diluted cold sterile relic would need new dynamics. The [DESI analysis](https://arxiv.org/abs/2503.14744) .0642 eV ceiling assumes a specific light spectrum and expansion model. We do not apply that likelihood to a keV active state. No radion, modulus or abundance follows from an auxiliary embedding.
* **Gravity and locality.** No dimensionful radius follows from rescaling profile coordinates and widths together. No new Newton coefficient, distance-dependent force or tower is generated at tree level. A [torsion balance](https://arxiv.org/abs/2002.11761), [collider missing energy](https://arxiv.org/abs/1302.6076) or [KK exchange](https://arxiv.org/abs/hep-ph/0306193) requires a physical mediator. The 0262–73 scalar force and 0173/0400 regulator remain separate. Unitary rotations preserve canonical neutral gauge currents. A dynamical localization model would have to recheck heavy flavor exchange.

## Measurement budgets

The only frozen neutrino observable is appearance. For a 5% upper-count test take the smallest integer k with background survival at k ≤.05, and solve for a Poisson signal giving 90% rejection after marginalizing background. Existing T2K and NOvA templates need ≥10 and ≥4 total candidates, with 9.34 and 5.69 expected accepted signal events for 90% power respectively. The following are transparent planning points, not sensitivities claimed by the facilities.

|Measurement|90% design or reason none exists|
|---|---|
|DUNE and Hyper-K appearance|For 20 background events with 10% uncertainty require ≥29 candidates and 16.51 expected signal. At 100 ±10 require ≥125 and 44.22 signal. Fold beam selection and efficiencies before comparing.|
|LEGEND-1000|No supported double-beta rate. Given a specified alternative with half-life T and negligible background, require efficiency-weighted isotope exposure ≥$(\ln10/\ln2)T$ nucleus-years against zero.|
|DESI|No supported standard mass-sum forecast. For a hypothetical signed .020 eV difference a one-sided Gaussian test needs total σ ≤.00683 eV (divide by 2.9264).|
|MEG II|Exchange forbids μ→eγ with even photon. The [published bound](https://arxiv.org/abs/2504.15711) is $1.5\times10^{-13}$. To see a rival at $10^{-14}$ with negligible background need single-event sensitivity ≤$4.34\times10^{-15}$.|
|Mu3e|An odd final state of three charged electrons or positrons is forbidden. At rival branching fraction $10^{-16}$ need sensitivity ≤$4.34\times10^{-17}$ under the same assumptions.|
|Mu2e|Coherent conversion with the same parity nucleus is forbidden. At rival conversion ratio $10^{-17}$ need sensitivity ≤$4.34\times10^{-18}$.|
|Short-range gravity|No distance in metres. At any specified range a hypothetical strength 1/3 against zero needs σ ≤.114 in strength under the same directional Gaussian convention. Shared zero forces are indistinguishable.|

The three charged-lepton examples assume exact exchange in all vertices and detectors apart from flavor tagging. At zero background the one-event rule has power $1-\exp(-S)$ so 90% needs $S=\ln10$. Any backgrounds require recalculation. None of these sensitivity examples is a new waiting prediction.
