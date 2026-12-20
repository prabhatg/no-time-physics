# Decision on the 52.9204 μm legacy force

[Review protocol](force-plan.md) · [Recalculation](force.py) · [Output](force.log)

**Retire this amplitude and range from the active predictions of the order model.** Preserve the independent [LAW-0266 scalar benchmark](../LAW-0266/cold/README.md) for a future test. I found no experimental exclusion of that central point. Its retirement follows from the missing derivation of a common scalar pole, material coupling and relic abundance. The present source and aperture calculation supplies none of those three.

## What fixes the strength and sign?

For a canonical scalar coupled to bodies of masses $m_i$ by $g_i=\beta_i m_i/M$, exchange gives $-g_1g_2 e^{-d/\lambda}/(4\pi d)$ in natural units. Taking $M^{-2}=8\pi G$ gives the potential in the convention of [Lee et al., page 1](https://arxiv.org/pdf/2002.11761#page=1),

$$
V(d)=-\frac{Gm_1m_2}{d}(1+\alpha e^{-d/\lambda}),\qquad \alpha=2\beta_1\beta_2 .
$$

The legacy model **assumes** a universal unscreened trace charge $\beta_i=1/\sqrt6$. It predicts attractive $\alpha=+1/3$. The force excess for point masses is $\alpha(1+d/\lambda)e^{-d/\lambda}$, about .2474 at a 52 μm gap. The potential excess there is .1248. Neither value is a measured fractional torque. The torsion apparatus integrates over extended patterned bodies and fits several harmonics. Separation d and the mediator range λ play distinct roles.

The remaining scale comes from the [old two-field action](../LAW-0266/cold/cold.py). It sets $f^2=M m_p$, uses a QCD susceptibility with fourth root 75.5 MeV and chooses a radial mass and vacuum matching. For radial and angular diagonal masses $m_s,m_0$ and mixed mass squared c, the light eigenvalue is $(m_s^2m_0^2-c^2)/m_{heavy}^2$. The [nominal recalculation](force.log) with the small matching terms set to zero confirms a negative eigenvalue for the heavy threshold assignment 45/300/45 TeV. For the alternative 100/100/30 TeV assignment it gives $1.39036\times10^{-23}$ GeV², mass 3.72875 meV and range 52.92042 μm. Local stability under that prescription leaves global stability, the vacuum subtraction, any screening, nuclear binding and the relic history open. The old range 52.211–53.645 μm and illustrative strength .33025–.33642 are sensitivity cases.

## Comparison with torsion measurements

[Lee et al., Physical Review Letters 124, 101101](https://doi.org/10.1103/PhysRevLett.124.101101) found no significant Yukawa preference. Their [38.6 μm result](https://arxiv.org/pdf/2002.11761#page=5) applies at gravitational strength. The paper treats the absolute and signed contours separately. I verified the two bracketing rows of the [inherited data](../LAW-0262/force/knots.py) against the [available text of J. G. Lee's dissertation, §11.4, Table 11.4](https://www.scribd.com/document/990433504/Lee-Washington-0250E-21241). The [institutional copy](https://hdl.handle.net/1773/45542) and [APS supplement](https://journals.aps.org/prl/supplemental/10.1103/PhysRevLett.124.101101) were inaccessible in this check. This is a contour audit without an independent fit to raw torques.

|λ in μm|Attractive upper contour|Absolute upper contour|Fitted strength ± printed error|
|---:|---:|---:|---:|
|50|.494|.419|.179 ± .142|
|52.9204, log-log interpolation|.41568|.35444|.14893 ± .12149|
|52.9204, linear interpolation|.42391|.36108|.15223 ± .12350|
|56|.350|.300|.124 ± .104|

The attractive contour uses the two-parameter Δχ²=6.17 convention reported in the thesis. Assuming only monotonicity between the two knots, the smaller positive endpoint .350 already exceeds .33642, even allowing .005 downward rounding. Log-log interpolation puts the positive crossing for 1/3 at 56.976 μm and the absolute crossing at 54.034 μm. It reproduces the absolute unit-strength crossing at 38.63 μm. The positive limit at the central range would need to fall about 19.8% to reach the target. These curves summarize the same data and cannot be combined as independent observations.

**Confidence check that failed.** Substituting the printed fit and error into a normal integral over the symmetric absolute interval gives about .9546, missing the audit tolerance .95 ± .002. This is close to the Gaussian two-sigma convention. The text describes the integral as .95. I cannot establish the exact convention from rounded numbers. Reconstructing an exact .9500 interval gives .34879 at the central range and .33504 at 53.645 μm. The latter is below the illustrative upper strength .33642. Consequently a blanket claim that the entire stress box clears a fixed .9500 absolute limit would be unsafe. This diagnostic changes neither the central decision nor the monotonic attractive-contour comparison. At the central range a quadratic interpolation-based fixed-range profile gives a 1.52 standard-error displacement from the fitted strength and log likelihood relative to zero of −.40. No independent confidence or evidence claim follows from that approximation.

[HUST's 2020 result](https://pubmed.ncbi.nlm.nih.gov/32083933/) quotes a unit-strength crossing at 48 μm. The [2026 comparison by Murata, Fujiie and Suzuki, Fig. 3](https://arxiv.org/pdf/2605.18212#page=9) places the Washington and HUST limits in context. [Washington's April 2026 report, §5.2](https://www.npl.washington.edu/sites/default/files/annual-reports/CENPA_Annual_Report_2025.pdf#page=142) describes development toward a 20 μm separation. The [2026 miniature torsion study](https://www.nature.com/articles/s41467-026-78187-4) reports weaker limits than the group's earlier larger masses. I found no newer direct signed constraint establishing exclusion at the legacy point. Prospective sensitivity cannot serve as a measured limit.

## Reopening rule

An independent laboratory result can test this specific unscreened interaction. To restore it as a prediction of the unified candidate, derive the scalar residue, pole and body charges in the same action as the order response, then use its calibrated cosmological history to test the relic assignment. For a direct exclusion use a signed likelihood or published contour at that strength and range with the stated material assumptions. A torsion null alone would not exclude arbitrary screened or multi-pole models. This audit uses an external mechanical length calibration and rotation and exposure clocks. A fundamental metric producing the same records remains possible.

Run `python -B force.py >force.log` using the Python standard library.
