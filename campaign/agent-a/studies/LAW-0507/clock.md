# Can a neutral clock transfer its phase scale to a mechanical ruler?

[Decision record](clock-gate.md) · [Calculation](clock.py) · [Results](clock.log)

I received the requirement to seek an independent atomic clock and distance test, conditional on a light charged Dirac excitation and a photon. I chose the triplet positronium transition used for a different purpose in [0506](../LAW-0506/ps.md). Here its partner is the spatial response to momentum transfer. Recoil discrepancies were known before evaluation. I did not use a computed overlap coupling or propagator in this check.

## A ratio with no common unit of time or length

Suppose the low-energy rule admits ordinary bound-state QED, a universal phase per action and relativistic conversion between energy and inertia. For each specimen X form a recoil reading $b_X$ with units of area per time. For atoms, momentum conservation for a photon of wave number $2\pi/\lambda$ gives $b_X=\lambda\,\Delta v=h/m_X$ per transferred photon after correcting for the actual multiphoton geometry. The frequency-domain equivalent is $b_X=2\nu_{\rm rec}\lambda^2$. For a slow neutron use Bragg wavelength times speed. With measured relative masses $A_X$ and $A_e$, define the inferred electron Compton length and dimensionless clock reading

$$
L_X=\frac{b_X A_X}{c A_e},\qquad
X_X=\frac{\nu_{\rm Ps}L_X}{c}.
$$

The symbol $X_X$ denotes a reading indexed by the specimen. Its leading prediction is $3\alpha^2/16$, since positronium has reduced mass $m_e/2$ and the energy spacing is $3m_ec^2\alpha^2/16$. The frequency is in cycles per second and the length uses h, not reduced Planck units. This tests transport of the **same** phase scale. Recoil data alone cannot identify h independently of masses and geometry. The short-distance kernel must first produce a deconfined electron, ordinary binding and the universal low-energy coupling. Rb, Cs and neutron dynamics are additional assumptions outside a one-species theory.

## Data and correlations

| Input | Value used | Source |
|---|---:|---|
| Triplet interval, MHz | 1,233,607,216.4 ± 3.2 | [Fee et al.](https://doi.org/10.1103/PhysRevLett.70.1397) |
| Independent triplet interval, MHz | 1,233,607,224.1 ± 6.0 | [de Sousa Borges et al. 2026](https://doi.org/10.1103/gq2l-9rh8), [preprint](https://arxiv.org/abs/2512.16018) |
| Corrected QED interval, MHz | 1,233,607,222.12 ± .58 | Quoted by de Sousa Borges et al. |
| Rb-87 and Cs-133 recoil in $10^{-9}$ m²/s | 4.59135925890(65), 3.0023694721(12) | [Morel et al.](https://doi.org/10.1038/s41586-020-2964-7), [Parker et al.](https://arxiv.org/abs/1812.04130), [CODATA 2022, input table XXV D3–D4](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf#page=37) |
| Relative atomic masses | 86.9091805291(65), 132.9054519585(86) | Same table D5–D6, correlation .1032 from the correlation table |
| Neutron recoil and relative mass | $3.956033285(287)\times10^{-7}$ m²/s, 1.00866491606(40) | [1999 re-evaluation](https://doi.org/10.1088/0026-1394/36/2/9), [CODATA](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) |
| Relative electron mass | .000548579909067(14)(9)(2) | [Carbon ion trap result](https://cern-courier.web.cern.ch/a/new-precision-reached-on-electron-mass/), errors combined in quadrature |
| Inverse alpha | 137.035999163(15) | [Aliberti et al. 2025, Eq. 7.10](https://cds-lb.cern.ch/record/2933322/files/document.pdf#page=134), electron anomaly with Standard Model corrections |

To isolate the approximate fractional binding correction divide the quoted QED interval by $3c R_\infty/8$, using $R_\infty=10973731.568157(12)$ per metre from the 2022 CODATA report and exact $c=299792458$ m/s. Multiply $3\alpha^2/16$ by this ratio .999932306395. This conventional normalization imports a spectroscopic scale and the published higher-order calculation. The carbon-ion and anomaly calibrations themselves assume QED. Corrections at a different alpha and possible calibration covariance limit the absolute interpretation. Neither recoil-derived alpha nor an adjusted h/m is used. The primary contrast below eliminates all these common calibrations exactly.

| Specimen | $L_X$ in pm | Relative error in ppb | Fee minus corrected result, in standard errors | 2026 minus corrected result, in standard errors |
|---|---:|---:|---:|---:|
| Rb | 2.42631023428 | .163 | −2.00 | +.19 |
| Cs | 2.42631023993 | .406 | −1.11 | +.67 |
| Neutron | 2.42630979301 | 72.55 | −2.58 | −2.49 |

Each row uses linear error propagation with independent input errors for the individual comparison. The rows share calibration and spectroscopy and cannot be combined as independent confirmations. The leading formula misses both atomic comparisons by about 67.7 ppm. The corrected calculation accounts for most of that error. The exploratory neutron check uses the historical silicon calibration, which entered this measurement through the [crystal spacing](https://srd.nist.gov/jpcrdreprint/1.2844785.pdf#page=51). Treat the discrepancy as a prompt to redo the metrology. It cannot identify a neutron-specific force.

## A stricter prediction and a discriminating experiment

The most precise contrast is $D=\log(X_{\rm Cs}/X_{\rm Rb})=\log(b_{\rm Cs}A_{\rm Cs}/b_{\rm Rb}A_{\rm Rb})$. Universality predicts zero, regardless of the common electron binding correction. Any modification affecting only the shared photon or electron calibration cancels. The optical clock also cancels. This is a test of relative mechanical conversion only.

The four relative input variances add, minus twice the D5–D6 relative covariance. At reported errors **D = 2.33104 ± .43425 ppb**. The formal Gaussian z is 5.368, two-sided p about $7.96\times10^{-8}$ and log likelihood of zero relative to a freely fitted offset is −14.41. Even maximal signed correlation at fixed individual errors gives at most .681 ppb standard error. Unknown systematics can change both the central values and the errors. The [CODATA 2022 report](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) expands uncertainties on D1–D6 by 2.5 to account for tensions. With that convention z is 2.147 and p is .0318. At the specified .025 size this changes the decision. This is the known recoil inconsistency expressed without a Rydberg or anomaly calibration. It gives no preference to emergent time. A one-parameter species offset and a one-parameter platform bias have identical likelihoods on these two data.

**Crossover.** Repeat each species on both platforms A and B, with independent optics and recorded wavefront, beam reversal, pulse spacing, photon number and density scans. A and B denote the Rb and Cs protocols originally used. Use log readings in ppb relative to the original Rb value. The two fitted rivals predict the following central values.

| Setting | Species offset | Platform bias |
|---|---:|---:|
| Rb on A | 0 | 0 |
| Rb on B | 0 | 2.331 |
| Cs on A | 2.331 | 0 |
| Cs on B | 2.331 | 2.331 |

Subtract the mean Rb reading from the mean Cs reading. This removes an additive platform offset. Reverse the roles to measure platform bias and use the difference of differences to check interactions. For independent equal errors s per cell, the species contrast has standard error s. Two-sided size .025 and 90 percent power for the historical separation require $s\le .662$ ppb from dividing by 3.523, before allowance for correlations. Include repeated mass calibration in the covariance. This is a conditional design forecast for a fixed offset. A species-dependent optical bias could still imitate the species law. Different isotopes and a third technique are needed to challenge it.

## Phase, energy and event records

For an exploratory phase test use the neutral shared excitation of [0506](../LAW-0506/ps.md), with alternatives $|g,e\rangle$ and $|e,g\rangle$. A relative translation of the two alternatives with conjugate momentum difference $\Delta p$ contributes phase $\Delta p\,d/\hbar$ for a controlled displacement d. This follows from translation of a momentum component. A reference arm or conditional displacement is necessary. Translating the entire closed system has no such observable effect. Include the momentum exchange and phase of the support. Unreturned recoil can mark a path and erase coherence. The two alternatives must be recombined in the same motional state with equal final energy.

For relative phase $\phi=\pm\pi/2$ the same in-phase populations give $P(+)=1/2$ conditional on survival. Analyze instead in the shifted basis with phase $\chi=\pi/2$. For coherent branches $P(+)= [1+\cos(\phi-\chi)]/2$ becomes 1 or 0. The projectors commute with the total internal Hamiltonian in this degenerate subspace. Arbitrary basis control requires a physical phase reference. Vary d, reverse momentum and run a dummy operation on the supports. Per initial attempt with usable fraction f and contrast V, the two counts have probabilities $f[1\pm V\cos(\phi-\chi)]/2$ with missing probability $1-f$. Log preparation failure, annihilation, unread events and false counts separately. Control f for each sign and readout. No data here realize that protocol.

The proposed phase scan checks a difference of histories inaccessible to a single population measurement. It inherits a momentum standard, calibrated displacement and a preparation and reunion sequence. Ordinary timed QED with the same apparatus makes the same prediction, hence unit likelihood ratio for emergence and power equal to size. The measured clocks and rulers can test transfer between materials. They do not generate a direction of time, a causal ordering, a spatial pitch or a fundamental value of h.
