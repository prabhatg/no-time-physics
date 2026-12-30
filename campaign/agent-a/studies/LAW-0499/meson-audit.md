# LAW-0499 · Integrated neutral-meson audit

The best integrated comparison has only about 1% power to distinguish fair exits from exponential decay at the allocated threshold. The much faster strange meson offers a stronger prospective test. Its tabulated mixing fraction is derived from oscillation measurements.

## Observable and assumptions

For [direct Υ(4S) decay](https://arxiv.org/pdf/hep-ph/9906347#page=3) the spinless neutral mesons form a P wave with an antisymmetric flavor state. In the CP-symmetric limit this is the difference of heavy–light and light–heavy alternatives. Let k,j be independent exit counts with probabilities (1−s)sᵏ, starting at zero. For a given pair the opposite-minus-same expectation is cos[(k−j)θ]. Summing gives

    V = |C|²,    C = (1−s)/(1−s exp(iθ)),    χ = (1−V)/2.

A common start phase cancels. Pair correlations, unequal phase origins, tag-dependent counts or path leakage change this result. An efficiency w(k,j) replaces the average by E[w cos((k−j)θ)]/E[w]. The tests assume corrected efficiencies and no residual count preference. A C-even pair with the same phase convention gives Re(C²) instead. A classical mixture of opposite initial flavors with subsequent local oscillations gives (Re C)². Neither is represented by two independent Bernoulli draws with probability χ for the C-odd sample.

For s = 1/2, χ ≤ 4/9 for any angle. All four central values are well below the ceiling. With θ = x ln 2 the prediction becomes χ = [1−1/(5−4 cos θ)]/2. The continuum uses 1+x² in that denominator, from the characteristic function of two independent exponential decays. More generally writing L = −ln s gives V⁻¹ = 1 + sin²(Lx/2)/sinh²(L/2) ≤ 1+x². Thus even varying s cannot exceed the continuum χ at fixed calibration and perfect contrast. The double sum in the script checks the fair expression at two truncations to better than 10⁻⁸.

## Inputs selected without combining experiments

Use the four retained direct Υ(4S) entries above the exclusion divider in [PDG 2024, B⁰ listing, p. 190, notes 1–4](https://pdg.ge.infn.it/2024/listings/rpp2024-list-B-zero.pdf#page=190). This retrospective inclusion rule avoids superseded rows and duplicate tag methods. Use the native mixed/unmixed ratio r = χ/(1−χ) for ARGUS. No Belle unfolded bins, lifetime-derived mixing fractions or averages enter the response.

| Measurement | Reported statistic | Fair z | Continuum z | Fair two-sided p | Fair/continuum likelihood ratio |
|---|---|---:|---:|---:|---:|
| [CLEO 2000](https://arxiv.org/pdf/hep-ex/0005013#page=9) | χ = .198 ± .013 ± .014 | +1.138 | +.760 | .255 | .699 |
| [ARGUS 1994](https://www-library.desy.de/preparch/desy/postpr/1993/desy93-149.pdf#page=6) | r = .194 ± .062 ± .054 | −.240 | −.371 | .810 | 1.041 |
| CLEO 1993 | χ = .149 ± .023 ± .022 | −.850 | −1.077 | .395 | 1.245 |
| ARGUS 1992 | r = .206 ± .070 | −.111 | −.265 | .912 | 1.029 |

[LHCb](https://arxiv.org/pdf/1604.03475) measured Δm = .5050 ± .0021 ± .0010 ps⁻¹ with semileptonic tags. This is angular frequency, with no additional 2π. [CDF](https://arxiv.org/abs/1012.3138) measured τ = 1.507 ± .010 ± .008 ps in J/ψ K* and J/ψ K_S modes. Taking ΔΓ = 0, multiply to obtain x = .761035 ± .007356. These timed calibrations are external to the integrated events. They assume conventional propagation and cannot establish an emergent clock. LHCb fixes widths to world values (PDF p. 8), so strictly independent calibration errors are uncertain. Full positive correlation raises the first-order x error to .009972 and moves the CLEO 2000 fair z to 1.132. As a sensitivity check [Belle II](https://arxiv.org/pdf/2302.12791#page=6) independently fits 1.499 ± .013 ± .008 ps and .516 ± .008 ± .005 ps⁻¹ with statistical correlation −.29. This gives x = .773484 with error at most .016651 for arbitrary systematic correlation, fair χ = .179744 and continuum χ = .187163.

Primary calibrated predictions are χ = .176112 ± .002154 and .183379 ± .002245 respectively, or r = .213758 and .224558. The gate treats calibration as additional. The ceiling is the phase-free check. For the fixed-angle check use two-sided .025/4 per comparison, |z| > 2.73437. No rejection. Errors in each row enter in quadrature with the first-order propagated prediction error. Likelihood ratios compare the two normalized Gaussian densities of the reported statistic under that approximation. The ratios share calibration inputs and possibly event samples and are never multiplied. Corrected yields would not support a raw binomial likelihood.

## Detector and model controls

* [CLEO Tables I–III](https://arxiv.org/pdf/hep-ex/0005013#page=8) show partial D*π or D*ρ tags opposite energetic leptons. Raw 458/1524 mixed/unmixed counts become corrected yields 321/1294 after continuum, both tag corrections and charged-background subtraction. Use the printed .198, allowing for yield rounding. Dominant reported χ systematics are .009 for hadronic mistags and .007 for charged background. Simulation checks differential efficiency and mistag differences (.004 and .003 contributions). Tag mistags are treated independently. A count-resolved acceptance matrix is unavailable. The older samples use lepton and soft pion or multiple lepton tags. PDG note 4 records charged/neutral production and lifetime assumptions for ARGUS 1992.
* For fair exits, matching CLEO's central value alone could take a residual visibility factor .9324, mixed/unmixed efficiency ratio 1.155, C-even fraction .206 at zero start phase, or θ = .5807 instead of .5275. These are separate sensitivity inversions. The P wave excludes a large C-even fraction for direct production. Perfect no-phase anticorrelation and completely incoherent heavy–light alternatives give χ = 0 and .5. Their discrepancies with CLEO are large assuming trusted tags. The oscillating classical flavor mixture gives .2293, only about 1.6 quoted errors from CLEO. Integrated agreement alone does not identify pair entanglement or the origin of time.
* [ATLAS](https://arxiv.org/abs/1605.07485) finds ΔΓ/Γ = (−.1 ± 1.1 ± .9)%. For y = ΔΓ/(2Γ), the continuum V acquires factor 1−y². One explicit normalized geometric extension takes s_H,L = exp[−L(1∓y)]. The squared overlap acquires (1−s_H)(1−s_L)/(1−s)² by summing products of square-root exit weights. At |y| = .02 both χ shifts are below .00013 at fixed x. This stress omits effective-lifetime changes in the CDF channel mixture. CLEO's own extracted width limit reuses χ and is excluded.
* CLEO reports a charge asymmetry .017 ± .070 ± .014. With charge-symmetric detection, a pure mixing asymmetry a between conjugate same-sign rates rescales r by (|q/p|²+|p/q|²)/2 = 1/√(1−a²). A .10 stress shifts χ by .00073. Tag interference and detector asymmetries require separate control. This is a scale check, without identifying CLEO's normalized asymmetry exactly with a.

## Power and the strange meson

For a Gaussian fair-null test use mean shift (continuum−fair)/σ_fair and unit residual variance for planning. CLEO 2000 power is .0102. At the same cutoff, 80% power requires total χ uncertainty ≈ .002032, already smaller than the fair calibration component .002154. With exact x and ideal tags the continuum variance gives a scale of 36,300 independent pairs. Both calibration and tag systematics must improve.

[PDG 2024, B_s listing, p. 71](https://pdg.lbl.gov/2024/listings/rpp2024-list-Bs-zero.pdf#page=71) explicitly derives χ_s = .499318 ± .000005 from x_s = 26.99 ± .09 and width information. [Belle Eq. 5 and following text](https://arxiv.org/pdf/1212.6400#page=8) use .500 ± .001 as input to same-sign D_s–lepton yields. Neither supplies a second independent mixing score. At x_s = 26.99 and y = 0, the fair calibration aliases near three cycles, giving .01922 versus .49931 in the continuum. This illustrative alias depends strongly on calibration.

A future odd-pair sample could instead test the phase-free ceiling. At the same conservative cutoff an error near .0153 would separate .49931 from 4/9 with about 80% power, roughly 1,062 ideal pairs before losses. At Υ(5S), separate production channels by photon multiplicity or kinematics, measure parity admixtures, estimate mistags and background independently, and publish both signs and efficiency versus decay separation. The contrast floor requires independent exits and calibrated residual coherence. With residual factor η the ceiling increases to (1−η/9)/2. Without a positive lower bound on η the proposed phase-free test loses its discriminatory power.
