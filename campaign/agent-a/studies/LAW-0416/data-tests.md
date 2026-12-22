# The two-row challenge from Agent B

The [first protocol](freeze.md) failed the charged test. The [supplement](row-lock.md) instead calibrates a free gain ratio and compares direct measurements. Data and some preliminary scans were already known. No posterior for the rejected equal paths is transferred.

## A finite test, including large mixing

For one singlet the measured light current V and heavy column w have orthonormal rows together. Let Δᵢ=|wᵢ|² be each row's missing probability. With light mass moment Hₗ=V diag(m²)V†, exact left diagonalization gives 174² YYᵀ=Hₗ+L_phys² ww† in GeV units. For the 12 pair, the two zero elements involving row 3 give
$$
Δ_1 |(H_l)_{23}|^2=Δ_2 |(H_l)_{13}|^2 .
$$
This does not require nearly unitary light mixing. With mₛ/m_b≤q, m_d≤m_s, the light d and s contribution to either element after division by m_b² |Vtb| is bounded by ε=q²√(1−|Vtb|²)/|Vtb| by Cauchy and row normalization. Hence, if the denominator is positive,
$$
Δ_1 \le Δ_2 \left(\frac{|V_{ub}|+ε}{|V_{cb}|-ε}\right)^2.
$$

[PDG 2026 CKM review](https://ccwww.kek.jp/pdg/2026/reviews/rpp2026-rev-ckm-matrix.pdf), Eqs. 12.11, 12.12, 12.15 and §12.4, gives direct |Vcb|=.0407±.0013, |Vub|=.00389±.00016, |Vtb|=1.002±.024 and the second sum .991±.010. These summaries require a left charged current, standard decay extractions and negligible extra production effects in the top measurement. Assume their applicability to the single state and a common current convention. The fixed q=.022 is conservative relative to [table 2 at 1 TeV](https://arxiv.org/pdf/2510.01312#page=14), including the five-error extremes. Treat it as an assumption, not a fifth random measurement. No allowance for a broken texture from running.

Use four one-sided 2.4-error bounds, allowing arbitrary correlations by the union bound. The familywise failure probability is at most .03280 under the Gaussian summaries. Then ε<.000169 and **Δ₁<.000466**. [Z3](rows.py) checks the rounded rational endpoints. For q=.025 and 2.5 errors the cap is .00049961, marginal against .0005. At three errors and q=.025 it is .000623. This is an exploratory confidence-envelope calculation with sensitivity choices, not a pre-registered significance or a joint global fit. It rules out assigning .0005–.0015 to this pair under the primary assumptions. The value Δ₁=0 is **not** required. Nor is the positive measured central deficit itself established as new physics.

## What size does the model actually give?

Use [the 1 TeV central calibration](model.py), separate from the high matching example. The physical heavy scale L is log-uniform over 2–20 TeV. Holding reference Yukawas fixed across this interval isolates the mixing effect. Threshold running is uncomputed. At leading order Δᵢ=|174 xᵢ/L|². Light column losses are |174(V†x)ⱼ/L|². The reconstructed tables include both L endpoints, explicit Y and b, and exact 4 by 4 diagonalizations. The reconstructed Gram matches the ten inputs to the stated tolerance at leading order. No finite-mass retuning.

|Isolated row|Δ₁ at 2 TeV|Δ₂|b column loss|Fitted gain ratio at 1 TeV reference|
|---|---:|---:|---:|---:|
|3|2.29×10⁻¹¹|2.94×10⁻⁹|1.36×10⁻⁶|.20009|
|1|3.92×10⁻¹¹|2.43×10⁻⁹|8.00×10⁻⁷|.35919|
|2|3.12×10⁻¹¹|3.05×10⁻⁹|1.31×10⁻⁶|.16540|

Divide the leading losses by 100 at 20 TeV. [Full results](model.log). The prior covers the leading heavy mass, with fractional shifts under 7×10⁻⁷ at the endpoints. Large mixing in the mass row b is consistent with an extremely small loss in left weak currents.

**Conditional statistics.** Model the PDG first and second deficits as independent Gaussians, (.0016,.009) with errors (.0007,.010). For [PDG 2025](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf) use (.0016,−.001) and (.0007,.012). For standardized observations z and predicted losses v the likelihood ratio to zero is exp(z·v−‖v‖²/2). Integrate over normalized log mass and average the three pairings equally. [Results](rows.log) give BF 1.0000001 in 2026 and 1.0000000 to displayed precision in 2025. The two-dimensional zero-signal p-values .049 and .073 reflect the input summaries. Power at size .05 against any of the 2 TeV shifts rounds to .05. One continuous log-mass direction has rank one but Fisher information only 2.48–3.80×10⁻¹³ at 2 TeV, falling as L⁻⁴. The common ten charged inputs are conditioned on, not scored twice. A joint UV Bayes factor cannot be extracted from overlapping charged data, unknown matching corrections and unspecified priors.

## Additional checks

* **Z coupling.** [PDG 2026 electroweak review](https://ccwww.kek.jp/pdg/2026/reviews/rpp2026-rev-standard-model.pdf) gives Rb=.21629±.00066 with SM reference .21588±.00003. A singlet loss in column j shifts gL by half that loss. Use sin²θ=.231, linearized widths, d and s fractions .22 each. At 2 TeV ΔRb is −3.10 to −5.25 in units 10⁻⁷, giving .62 error residual, LR .9995–.9998 and power .0500001 at size .05. Loops are omitted.
* **Neutral B mesons.** Use [Eqs. 32–33](https://arxiv.org/abs/2103.04798) as a scale check. With z=|Xqb/(Vtq* Vtb)|, the direct fractional correction is bounded in the benchmark by 5z+400z², using 8|Y₀/S₀|≤5 and 4π sin²θ ηZ/(αηtt S₀)≤400 (representative Y₀≈1, S₀≈2.3, α≈1/128, ηZ/ηtt≈1). At 2 TeV it is under 1.68×10⁻⁵. A separate normalization stress reaches 1.58×10⁻⁴. Compare [PDG §12.2.7](https://ccwww.kek.jp/pdg/2026/reviews/rpp2026-rev-ckm-matrix.pdf), .5068±.0019 and 17.765±.006 ps⁻¹ for d,s. Both stress scales are below even relative experimental errors. The normalization estimate omits light eigenvector shifts. No hadronic fit, formal precision exclusion or extra likelihood.
* **Direct searches.** [PDG 2026 review §91](https://ccwww.kek.jp/pdg/2026/reviews/rpp2026-rev-technicolor.pdf) includes an ATLAS 1.08 TeV singlet interpretation and CMS 1.39 and 1.45 TeV examples with specific branching fractions. The frozen range is above these exclusions. No efficiency recast for different decay patterns. The PDG and B comparisons are compatibility checks. No statistical power is assigned to the published exclusion contours.
* **Neutron.** Use [PSI](https://arxiv.org/abs/2001.11966) 0.0±1.1±.2 in 10⁻²⁶ e cm and separate slope distributions from [Liang](https://arxiv.org/abs/2301.04331) and [Blum](https://arxiv.org/abs/2607.10606), −.00148±.00014±.00031 and −.0050±.0004±.0008 e fm. The latter still lacks some lattice systematics. For θ=t, combine independent errors in quadrature and use variance σ²+t²w² with σ=√1.25×10⁻¹³ e fm and w the slope error. [loop.log](loop.log) reports normalized likelihoods, two-sided .05 power and the signed uniform [−1,1] A-column integral separately. At 2–20 TeV free/zero odds are essentially one. At the original high M, pair 12 still ties, but isolated 1 gives .0174 and .00501, isolated 2 gives .0192 and .00553. Unit coefficients in these last two cases give power above .99998. The competing scalar rotation has power above .99999 while the orthogonal finite shifts have power near size. A lone neutron measurement identifies one net signed angle, rank at most one in all operator and portal coefficients. Individual scales and phases cannot be inferred separately. No neutron and row likelihoods are multiplied.

Tests with direct beta, neutron and kaon decays and charm at BESIII or Belle II can challenge the finite identity. LHC searches address actual production. Improved neutron sensitivity tests the large rotated signal. Hg-199, Ra-225 and molecular EDMs would separate hadronic and lepton sources only with additional response calculations. None measures an internal family distance directly.
