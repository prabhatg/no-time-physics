# Does the simplest matching reproduce the strong interaction?

**Retrospective control.** [Public specification](https://github.com/prabhatg/no-time-physics/commit/f83e067bf5f3ff1fe731538be7b8410bbbe76553) preceded input extraction. Direction of the historical failure was known. The data are summaries, with no new experiment or blinded sample. We test one implication of direct matching separately from the representation test. The latter does not require low-energy couplings.

|Quantity at the Z mass|Central value and quoted uncertainty|Source|
|---|---:|---|
|Inverse electromagnetic coupling E|127.930 ± .008|[PDG Electroweak review, p. 15](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf#page=15), five active quarks|
|Squared weak sine s|.23122 ± .00006|[Same review, Table 10.2](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-standard-model.pdf#page=23), MS-bar row|
|Strong coupling q|.1183 ± .0007|[PDG QCD, Eq. 9.23](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-qcd.pdf#page=41), FLAG 2024 lattice estimate|

Use the PDG 2025 review URLs and frozen [table](inputs.tsv). The weak angle is derived in an SM analysis that itself uses QCD information. The separate lattice estimate is a distinct determination, with no strict independence guarantee. The three inputs summarize many apparatus calibrations. No access to their raw covariance, no new absolute clock and no conversion of counts into metres is implied.

## Falsifiable calculation

Put $A_i=1/\alpha_i$ and $t=\ln(M_U/M_Z)/(2\pi)$. With one light SM Higgs doublet, conventional hypercharge normalization and three families, [match.py](match.py) obtains $b=(41/10,-19/6,-7)$ in the convention $A_i=U+b_i t$. Singlets are inert. Treat all SM fields as active from the Z scale, ignoring finite scheme, top and Higgs matching, intermediate stages and higher loops. This prescription approximates the conversion from five-flavor inputs. Equate all three couplings at one scale with no splittings. Eliminate the two calibrated parameters U and t using
$$
A_1=3(1-s)E/5,\quad A_2=sE,\quad
P=A_2+\frac{b_3-b_2}{b_1-b_2}(A_1-A_2).
$$
The prediction is $U=42.4050$, $\log_{10}(M_U/M_Z)=11.05146$, $P=14.05495$, or **0.0711493** in strong-coupling units. Observed inverse coupling is 8.45309. The required shift $x=1/q-P$ is **−5.60187**. Even varying all inputs within their five-standard-error boxes gives [−5.9200, −5.2690], by monotonicity. The calculation concerns neutral embeddings sharing this light spectrum.

## Error model and evidence

Take a linear Gaussian likelihood for x. Independent quoted errors give $\sigma=0.05199$ from contributions .00088, .01415 and .05002 in quadrature. Arbitrary positive-semidefinite correlations give the interval [.03498,.06506] by the vector triangle inequality. The latter exercise cannot correct systematic bias. With common theoretical width h use $V=\sigma^2+h^2$. Model D has mean zero, model C adds a mean correction of either sign with normalized normal prior SD w, hence predictive variance $V+w^2$ and the same mean. Equal model odds. The log Bayes factor for C over D is
$$
\frac12\ln\frac{V}{V+w^2}+\frac{x^2}2\left(\frac1V-\frac1{V+w^2}\right).
$$
The normalizing term penalizes the additional parameter. Use two-sided size .05 for the direct model and power at absolute true shift 5, counting both tails. The power calculations condition on the given width. The h grid represents alternative assumed error budgets, with no averaging or fit over h.

|h|Absolute z|Two-sided p|Power|log₁₀ C/D at w=5|log₁₀ D/C|log₁₀ C/D at w=2 and 10|
|---:|---:|---:|---:|---:|---:|---:|
|0|107.75|≈10⁻²⁵²³|≈1|2518.80|−2518.80|2517.77, 2518.70|
|.5|11.14|7.7×10⁻²⁹|≈1|25.70|−25.70|24.75, 25.60|
|1|5.59|2.2×10⁻⁸|.999|5.83|−5.83|5.08, 5.73|
|2|2.80|.0051|.705|1.037|−1.037|.700, .930|
|5|1.12|.263|.170|−.014|.014|.005, −.131|

The nominal zero-width tail is solely the output of a stipulated Gaussian summary, far beyond measured tail fidelity. At h=2 the correction gives 10.90 to 1 versus 0.092 to 1 in reverse. That just crosses the registered 10 threshold for w=5 and misses it at both alternative prior widths. At h=5 the two models nearly tie. For 90% power against five units, total error below 1.54249 suffices. The high-leverage improvement would be to predict threshold splittings independently. Improving the lattice error alone cannot resolve a five-unit theory uncertainty. There is no model-independent significance for Spin(10).

The same low-energy assumptions give **likelihood ratio one** for all neutral symmetry realizations. The empty primary theory has no predictive distribution. No odds are assigned to empty classes, to the extra reflection itself or to an emergent interpretation. A Gaussian correction is an error model with one free parameter, without identified heavy fields.

[Full grid](match.log) includes correlation sensitivity. Arb checks the central arithmetic and log ratios to small rounding error. SciPy evaluates tails and power. No uncertainty in the UV model space has been certified.
