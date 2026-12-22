# Can free fall predict a clock response without choosing a direction?

[Independent attack](attack.md) · [Exploratory calculation](closure.py) · [Results](closure.log)

The reviewer supplied a rival that changes the fine-structure response at fixed pure-material calibration. We then tried to remove that freedom with real material contrasts. All numerical cross-predictions below use published summaries retrospectively. The direction-specific limits in [data](data.md) were fixed separately. None of these combinations has been validated as a metrology standard.

## The useful cancellation and its failure

At fixed Earth source and in the perturbative long-range limit, stack four measurements in this order.

1. Ti alloy minus Pt alloy from MICROSCOPE.
2. Be minus Ti from the rotating balance.
3. Rb-85 minus Rb-87 from atom interferometry.
4. Be minus Al from the terrestrial balance.

Let D have the material differences of the four DD charges as rows. Write $y=Dp+\epsilon$, where $p=q_{\oplus}(d_{\hat m}-d_g,d_{\delta m}-d_g,d_{m_e}-d_g,d_e)^T$ uses the **actual** source charge. Its last component is precisely the Earth-sourced α response per unit $\Phi/c^2$. Thus one can eliminate all source modeling in this linear problem. The terms are products. Recovering them does not separately identify the source or the five slopes. Four products have rank at most four and the quadratic map from five slopes has zero derivative at the origin. Even multiple unscreened long-range mediators can give the same sum of products toward one source.

At $F=1$, $Q_{\delta m}/.0017+2Q_{m_e}/.00055=1$. D has rank three. With rows 1,2,4 alone the exact model gives

$$
k_{\alpha,\oplus}= -939.44\,y_1+1930.83\,y_2-2137.87\,y_4,
\quad
\widehat y_3=-.125790\,y_1+.528753\,y_2-.657773\,y_4 .
$$

The first estimate is $(2.09\pm4.45)\times10^{-10}$ and the second $(.621\pm1.279)\times10^{-13}$ for independent Gaussian errors. Against the separate Rb measurement the residual is .400 SD, two-sided p=.689. The Rb test has 90% power at a two-sided .05 threshold only for an additional discrepancy of about $1.25\times10^{-11}$. Unknown correlations matter. The maximum possible SD of a linear combination w is $\sum_i |w_i|s_i$, giving $6.28\times10^{-10}$ on the first estimate. Bonferroni simultaneous marginal intervals give a conservative 95% absolute bound of $1.71\times10^{-9}$ on the α response **in this approximation**. A shared bias is outside these calculations.

Small corrections change the claim qualitatively. Perturb seven effective mass factors independently by ±.001. **120 of 128 corners have rank four.** This is an enumeration, not a posterior. An exact scale-independent closure from three comparisons is lost. For a physical check use NIST isotope masses and atom fractions for [Be](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Be), [Ti](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Ti), [Pt](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Pt), [Al](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Al), [V](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=V), [Rh](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Rh) and [Rb](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Rb). With abundance f and atomic mass m in u, each elemental row is $\sum_i f_i A_i Q_i(F=1)/\sum_i f_i m_i$. Use separate enriched Rb rows. These are natural-abundance estimates for the other elements, without a batch assay. The DD expansion itself neglects terms potentially relevant at this precision.

Restoring masses gives rank four with condition number $1.18\times10^6$ in the displayed dimensionless basis. The last unit right-null vector of rows 1,2,4 has α component −.0002873 and response −1.12×10⁻⁸ in row 3, so even perfect knowledge of those three leaves a direction invisible. All four rows yield weights $(2436,-12260,25598,15502)$ and $k_{\alpha,\oplus}=(3.95\pm9.85)10^{-8}$, with illustrative independent errors. The uncertainty increases **221 times**. The smallest singular value and its inverse cannot be trusted at this precision. Varying the .036 surface coefficient by ±30% gives SDs $7.94\times10^{-8}$ and $2.00\times10^{-7}$. The same correction is much less damaging to the single-parameter satellite recast, giving $1.18\times10^{-12}$ for G and $1.45\times10^{-9}$ for E at nominal surface coefficient. The three-row estimate should not be used as a precision limit.

![Measured inputs and prospective isotope comparison](isotopes.svg)

## Experimental choice

Keep rows 1,2,4 and replace the Rb row by one enriched neutral pair chosen from 15 isotopes with reference abundance ≥5% in the table including separately addressable Rb. For each of 105 unordered pairs solve $D^Tw=e_4$. Minimize the largest possible propagated SD over arbitrary measurement correlations and surface coefficient multipliers .7, 1, 1.3. Reject singular systems. These are three specific models. We recompute w inside each model. This does **not** bound systematic error from using an incorrect model.

|Assumed SD on new row|Lowest maximum SD|Pair|Maximum SD for Rb-85/87|
|---|---:|---|---:|
|3.85×10⁻¹²|4.04×10⁻⁸|Pt-198 / Rh-103|2.09×10⁻⁷|
|10⁻¹⁵|3.44×10⁻¹⁰|Rb-85 / Ti-49|8.92×10⁻⁹|

The rankings are close to runners-up and these are ideal **material choices**, without a common trap or a demonstrated noise budget. Rb/Ti needs separate species preparation, gravity-gradient rejection, differential photon-recoil calibration, magnetic shielding, electrostatic controls, independently surveyed trajectories and a verified common attractor. A differential balance with enriched samples is a separate implementation. Use source and position reversals and equal-composition reference masses. Retain every failed launch, environmental veto and loss in a preparation ledger. Compare the predicted slope with clocks moved through the **Earth's** potential, measured independently of the satellite. The weak clock projection and nuclear conditioning argue for a small feasibility study only.

**Prospective fifth-row check.** For Ti-46 minus Ti-50 toward Earth the nominal four-row model predicts $4.54\times10^{-12}$ with SD $1.08\times10^{-11}$ by the same elimination. A fifth measurement at SD $10^{-15}$ would need a discrepancy of $3.49\times10^{-11}$ for 90% power at two-sided size .05 under independence. Calibration noise still dominates. The two surface stress cases give means of $4.22$ and $6.20$ times $10^{-12}$. A fifth row can falsify the four-product fit only after controlling material uncertainty. It cannot distinguish an emergent scalar from a fundamental counterpart.
