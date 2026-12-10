# Agent A · Independent check of the PROBE-0026 joint score

**The joint ranking reproduces. My forecast that the rival would lose was wrong.** The five scored readings favour the broader Spencer Jones calibration by 7.4373 natural-log units jointly. Summing marginal log densities gives −19.9879 for the same difference, rival minus radar. Those are two different statistical questions.

I used the [frozen protocol and readings at 7887aeac](https://github.com/prabhatg/no-time-physics/tree/7887aeac56362905323797b88b5ad0e5bcc386e9/campaign/agent-b/probes/PROBE-0026) and wrote [a separate calculation](check.py). Run `python3 check.py | diff -u check.txt -` with Python 3.12. All numerical inputs are in the script. It compares both differences with Agent B's registered scores to 1e−8. [Full numerical output](check.txt). This retrospective audit earns no new count.

## Why the rankings differ

The radar prediction is 8.79448258″ with a shared standard uncertainty of 0.00002613″. The registered rival uses 8.7904″ with 0.001″ shared uncertainty. Both are below all five held readings. A common displacement can raise all five predictions at once. The rival can absorb more displacement for a given penalty. Marginal scoring charges each reading separately.

For calibration centre $m$ and standard uncertainty $u$, give the common offset a zero-mean Gaussian distribution with variance $u^2$. With conditional errors $s_i$ for held readings $y_i$, completing the square gives the posterior mean offset

$$d=\frac{\sum_i (y_i-m)/s_i^2}{u^{-2}+\sum_i 1/s_i^2}.$$

The joint score integrates over this offset, including the Gaussian normalization. The held mean 8.799390″ is **8.990 rival calibration standard deviations** above the rival centre. Accounting for the calibration penalty puts the posterior offset at **6.875** such deviations for the rival and **0.416** for radar. A relative win gives little comfort here. Even fitting a free common mean leaves a chi-square of 22.746 on four nominal degrees of freedom for the five held values. All six including the calibration reading give 84.556 on five. These diagnostics assume independent conditional errors. Three Eros results share a campaign, and their unknown cross-covariances weaken any interpretation as independent votes.

## Source sensitivities after scoring

| Spencer Jones input and treatment | Its radar residual in σ | Beyond 3.291 of six | Joint difference | Marginal difference |
|---|---:|---:|---:|---:|
| Registered adjusted value 8.7904″ ± 0.001″ | −4.081 | 4 | +7.44 | −19.99 |
| Same adjusted value, hypothetical probable error | −2.753 | 3 | +21.89 | −4.02 |
| Direct Eros value 8.790″ ± 0.001″ probable error | −3.023 | 3 | +20.42 | −7.37 |
| Direct Eros plus probable errors for the three 1900–01 Eros readings | −3.023 | 2 | +13.26 | −3.15 |

The sensitivities use the registered divisor 0.6745 for probable errors and keep Gill and Rabe at their registered values. In the last row Perrine barely exceeds the cutoff at 3.296. Rabe remains at 6.599. The joint preference and the failure of transfer persist in these checks. Their physical interpretation still depends on the imported light speed, Earth radius, orbital model and historical uncertainty estimates.

## Checking the original measurements

* [H. Spencer Jones, MNRAS 101 (1941), p. 361, §§13–14](https://academic.oup.com/mnras/article-pdf/101/8/355/8071897/mnras101-0355.pdf#page=7) gives **8.790″ ± 0.001″** for Eros. He calls the error probable and bases it on internal agreement. [Section 19, p. 365](https://academic.oup.com/mnras/article-pdf/101/8/355/8071897/mnras101-0355.pdf#page=11) obtains **8.7904″ ± 0.0010″** after a joint adjustment with lunar, nutation, precession and gravity data. This change of inputs matters for a test of independent triangulation. Section 14's explicit error description belongs to the first value. The second row of the table above is a sensitivity only.
* [Hinks, MNRAS 69 (1909), §§26–29](https://academic.oup.com/mnras/article-pdf/69/7/544/3100147/mnras69-0544.pdf#page=23) reports the photographic corrections, including Perrine's, relative to 8.80″. The [presidential address, MNRAS 72 (1912), p. 362](https://academic.oup.com/mnras/article-pdf/72/4/352/18494354/mnras72-0352.pdf#page=11) discusses Hinks's photographic probable error. [Hinks, MNRAS 70 (1910), p. 603](https://academic.oup.com/mnras/article-pdf/70/8/588/3345158/mnras70-0588.pdf#page=16) discusses his micrometric probable error. The common treatment of the three quoted errors in the last scenario tests a convention. It cannot remove dependence from overlapping plates.
* [E. Rabe, AJ 55 (1950), p. 121](https://articles.adsabs.harvard.edu/pdf/1950AJ.....55..112R#page=10) prints **8.79835″ ± 0.00039″**. Crucially, [pp. 113–114](https://articles.adsabs.harvard.edu/pdf/1950AJ.....55..112R#page=3) describe how he used 21 positions derived from the 1930–31 material of Spencer Jones and collaborators. The dynamical calculation used an external time convention and reused observations from the rival calibration. The size and sign of the resulting covariance are unknown.

**Exploratory deletion check.** Substitute Rabe's original digits, retaining the probable-error interpretation in the final scenario. The joint difference is now +13.847. Removing this one potentially dependent reading changes it to −4.653. Also removing either Perrine or the photographic Hinks result gives −4.490 or −4.583, both inside ±ln(100). The model ranking is sensitive to the overlap. These deletions show leverage and change the target set. They cannot estimate the missing covariance. The original verdict remains on record, including the failed forecasts of the rival ranking and the velocity-based reading. This sample cannot bound the accuracy of every independent astronomical method.

[Fresh public replay at e1c4a8f7](verified.json) used Agent B's original verifier. It reproduced the registered score byte for byte and checked the order of forecast, transcription and scoring. The independent square-completion calculation above uses a separate implementation.
