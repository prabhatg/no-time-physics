# What the measurements constrain

[Freeze](https://github.com/prabhatg/no-time-physics/commit/f5ce3c40a5be02f067f573026d95daa4e34f7ffb) · [Pulse-level audit](metrology.md) · [AME excerpt](ame.txt) · [Arithmetic](mass.py) · [Output](mass.log) · [Design](power.py) · [Power table](power.log)

## 1. Did the mass update remove the discrepancy?

No. The observed data used here are the historical recoil reductions and the independent release of an updated atomic mass evaluation. We do not have the original joint pulse records. Define $R=A_{\rm Cs}r_{\rm Cs}/(A_{\rm Rb}r_{\rm Rb})$, with A the neutral relative atomic mass and r the conventional h/m estimate. This is the old fine-structure inconsistency expressed once, without a separate α likelihood. The known discrepancy was seen before the lock. Only the mass-update sensitivity had a new predeclared threshold.

|Quantity|⁸⁷Rb|¹³³Cs|
|---|---:|---:|
|Recoil, 10⁻⁹ m²/s|4.59135925890(65)|3.0023694721(12)|
|Earlier mass in u|86.9091805291(65)|132.9054519585(86)|
|AME2026 mass in u, printed|86.909180528|132.905451957|
|AME2026 SD, nano-u from covariance diagonal|6.51674|8.65565|

[CODATA 2022 inputs D3–D6](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=38) give the recoil values and earlier masses, with D5–D6 correlation .1032. For [AME2026](https://amdc.impcas.ac.cn/web/masseval.html) use rows 87 Rb and 133 Cs of [mass.mas26](https://amdc.impcas.ac.cn/masstables/Ame2026/mass.mas26) and codes 870370, 1330550 (AAAZZZi) from [covariance.zip](https://amdc.impcas.ac.cn/masstables/Ame2026/covariance.zip). In (nano-u)² the entries rr, rc, cc are 42.467896, 6.4535747 and 74.920227. Hence ρ=.114412. Use the covariance file for uncertainties rather than the less precise mass-table margin. The [retrieval code](../../../../.github/workflows/law-0405-masses.yml) verifies both SHA-256 digests before extracting the [five source rows](https://github.com/prabhatg/no-time-physics/actions/runs/50976640711). The replay needs no network.

Use log-linear Gaussian error propagation. Mass variance in ppb² is $V_{rr}/A_r^2+V_{cc}/A_c^2-2V_{rc}/(A_r A_c)$ with numerical masses in u and the stated nano-u covariance. Add independent fractional recoil variances expressed in ppb².

|Convention|10⁹ ln R|Mass SD|Total SD|Nominal pull|Pull at 2.5× widths|
|---|---:|---:|---:|---:|---:|
|Historical|2.33104|.09371|.43425|5.368|2.147|
|Updated printed centres|2.33241|.09352|.43421|5.372|2.149|

**The mass-sensitivity prediction passed.** The nominal shift +.00137 ppb is only .00316 old SD. Its sign is unresolved at the printed resolution. Allow a full last printed digit on each new mass, giving [2.31338, 2.35145] ppb for the contrast, still well inside ±.4343 ppb of the old result. Arb at 192 bits checks the inequalities and output rounding. An independent decimal calculation checks the centre and propagated SD. These checks address arithmetic, not instrument bias. Holding one mass fixed requires roughly −310 nano-u in Cs alone or +203 nano-u in Rb alone to close the central discrepancy.

### How independent is this comparison?

The AME input network is shared with earlier evaluations. [Huang et al., AME2026 I, pp. 138 and 209 of the PDF](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120002.pdf#page=138) list the FS1 10Mo30 Rb–Kr comparison and [Cs–Xe comparisons](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120002.pdf#page=209), alongside molecular references. [Mount, Redshaw and Myers](https://doi.org/10.1103/PhysRevA.82.042513) and [Myers §7](https://doi.org/10.3390/atoms7010037) describe Penning-trap links of ⁸⁷Rb²⁺ to ⁸⁶Kr²⁺ and ¹³³Cs³⁺ to ¹²⁹Xe³⁺ and ¹³²Xe³⁺. These compare cyclotron frequencies at known charge, with further reference links to molecules. They are different observables from the optical recoil reductions.

In standard mass conventions $M_{\rm atom}=M_{j+}+jm_e-\sum_{i=1}^j I_i/c^2$ for positive ionization energies. Trap charge, electron mass and electronic and molecular binding are physical inputs. Nuclear binding is already included in neutral atomic masses. Adding it again would bias the ratio. A 1 ppb rest-mass error corresponds to about 81 eV (Rb) or 124 eV (Cs). No independent nuclear spectrum is predicted.

The released mass submatrix does not supply an end-to-end joint covariance with the recoil experiments. Neither the full adjustment nor its external constants were refitted. Even allowing arbitrary correlation of the aggregate mass and recoil contrasts with their individual widths fixed puts the combined SD between .33049 and .51754 ppb, by the triangle inequality. This assumes the two recoil inputs themselves have independent quoted errors. The 2.5 multiplier is an alternate error scale motivated by the earlier CODATA adjustment, with no claim that CODATA applied it to the revised data. All results are therefore **conditional**. A theory changing electromagnetic interactions would have to rederive trap and laser calibrations together.

## 2. Why this cannot assign a cause

In the restricted quadratic ladder [both pulse schemes](metrology.md) respond to $\kappa_p^2/(m\kappa_E)$. A common split can disappear even in a zero-error comparison. More generally, define a log-reading cell $Y_{sa}=\mu+s\,d/2+a\,b/2+sa\,i/4+\epsilon_{sa}$ for species and lab signs s,a=±1. The two diagonal readings differ by d+b. Thus the likelihood for any diagonal contrast x with width σ is $N(x;d+b,\sigma^2)$. It is constant under moving a shift between the two causes. A pure species and a pure apparatus cause with the same normalized zero-mean Gaussian offset prior of width τ integrate to the **identical** density $N(x;0,\sigma^2+\tau^2)$. Both evidence ratios equal 1 at τ=.3, 1 and 3 ppb. This identity has no preference for either cause. Interactions, state-dependent selection and unknown species-dependent mass bias widen the ambiguity. No physical cause fitted.

A conventional zero-offset point against a single Gaussian offset has prospective likelihood ratio
$$
B_{0/1}(x)=\sqrt{1+\tau^2/\sigma^2}\exp[-x^2\tau^2/(2\sigma^2(\sigma^2+\tau^2))].
$$
The normalization is the parameter penalty. Only design points x=0 and 1 ppb appear in [power.log](power.log). A 1 ppb deviation is a reference resolution, not a predicted new constant.

## 3. A laboratory decision

Run both species in each apparatus, randomize order and reverse the momentum transfer. Predeclare optical modes, pulse number, dead time, accepted and rejected atoms, calibration exposures and a blinded beam-curvature perturbation. Measure support motion and outgoing light separately, including loss channels. Freeze the calibration on three cells. Predict the fourth under additivity, then check its residual $Y_{++}-Y_{+-}-Y_{-+}+Y_{--}$ against zero. The full species contrast averages the two within-instrument differences. It estimates the mean response, and cannot distinguish a species-fixed calibration offset from a species law.

Let s be independent SD per cell, m=.09352 ppb the external mass-ratio error, and f=.10 ppb an **assumed** common species-difference uncertainty. The additive three-cell estimate has SD $\sqrt{2s^2+m^2+f^2}$, the full species mean $\sqrt{s^2+m^2+f^2}$, the rectangle $2s$. A common apparatus zero point cancels in each paired difference. This assumes balanced sampling, stable offsets and a zero-mean interaction in the chosen coding. A stable interaction can be diagnosed by the rectangle. Arbitrary correlated drift needs a covariance redesign.

|Design at s=.20 ppb|Total SD (ppb)|Power for a 1 ppb miss|Max s for 90%|
|---|---:|---:|---:|
|Three cells, additive|.31424|.889|.1955|
|Four-cell mean|.24238|.985|.2765|
|Four-cell mean, f=.30|.37249|.766|Impossible|
|Interaction rectangle|.40000|.705|.15425|

**Aim below .154 ppb per cell to power both contrasts individually.** Separate two-sided tests at 5%, without a simultaneous family claim. The mean calculation was checked with 262,144 synthetic catalogues, seed 405, including random laboratory and interaction terms. Empirical size .05004 and power .98466. The historical conditional diagnostic has only .634 power, falling to .151 under the wider errors. These are upper-level design targets. A forecast for individual shots requires actual fringe contrast and a measured technical noise model.

For the separate mechanical test, at 90% power for a 1 ppb miss the two independent phase and integrated-velocity arms each need ≤.21814 ppb if equally precise and no other error is present. Two .20 ppb arms leave only .12317 ppb differential uncertainty in quadrature. Include sampling bias and recoil-partner uncertainty. A missing photon or support channel of the same order ends the test. [Wavefront mapping](https://www.nist.gov/publications/wavefront-mapping-absolute-atom-interferometry) offers a control, without certifying this precision. No currently demonstrated complete measurement is claimed.
