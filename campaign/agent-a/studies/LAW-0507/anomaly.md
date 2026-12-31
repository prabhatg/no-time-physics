# Anomaly-first test · Could a photon close a decay record before two charges separate?

[Agent B selection](https://github.com/prabhatg/no-time-physics/pull/1078) · [Selection record](anomaly-gate.md) · [Hypothesis before pion scoring](radiative-gate.md) · [Code](decays.py) · [Results](decays.log)

**Reject the universal conversion rule.** It predicts the right direction for the proton-counting neutron lifetime shift. It loses too many observed charged pairs in neutron and pion decays. The disagreement between neutron measurements remains unexplained by this proposal.

## Why this test

B's [#1076](https://github.com/prabhatg/no-time-physics/pull/1076) and subsequent [#1077](https://github.com/prabhatg/no-time-physics/pull/1077) and #1078 arrived after the protection test began. The request recorded there was to start from an anomaly. This second investigation uses no parameter inferred from the vacuum or a lifetime fit. I chose the unused lab discrepancy with separate final-state tags for the same quantum process and a third apparatus. The choice precedes the radiative hypothesis. The target size was known. This is a retrospective test and the controls are conventional physics.

| Screening set checked 31 Dec 2026 | Reported tension or scale | Conventional alternative or limitation |
|---|---|---|
| [Neutron lifetime](https://cerncourier.com/the-beam-bottle-debate-at-psi/) | Proton beam 888.1 ± 2.0 s versus magnetic storage 877.8 ± .3 s | Absolute neutron flux, proton losses and trap calibration. Selected |
| [Cs/Rb transfer](clock.md) | 2.331 ± .434 ppb, ±1.086 ppb with expanded uncertainties | Matter-wave interferometer and wavefront biases |
| [Hubble split](https://arxiv.org/abs/2601.00650) | One compilation finds 72.73 ± .39 versus 69.37 ± .34 km/s/Mpc, 6.5 standard errors before correlation stress | Ladder calibration, shared data and expansion-model assumptions |
| [DESI DR2](https://arxiv.org/abs/2503.14738) | 2.8–4.2 standard errors with supernovae, model dependent | [Updated supernova calibration](https://arxiv.org/abs/2609.10567) reduces some estimates |
| [Primordial lithium](https://arxiv.org/abs/2601.12438) | BBN exceeds stellar values by a factor 3–4. No single Gaussian error used | Stellar depletion, abundance reconstruction, nuclear channels |
| [Boulder Sr](https://arxiv.org/abs/2512.21428) | Shift around $10^{-16}$, new comparisons with fractional errors at most $3.2\times10^{-18}$, earlier data less precise | Clock or shared network change, treated in [0500](../LAW-0500/README.md) and [0501](../LAW-0501/README.md) |

This selection avoids a new adjustable acceleration scale as in [0404](../LAW-0404/README.md), a vacuum likelihood replay as in [0389](../LAW-0389/README.md), and assigning gravitation to an irreversible record as in [0437](../LAW-0437/README.md)–[0442](../LAW-0442/README.md). It follows the stocktake in [#857](https://github.com/prabhatg/no-time-physics/pull/857) in demanding a second numerical consequence. Unlike the threshold study in [0164](../../../../docs/evidence-law-0164.md) and the adjustable copy mass of 0505–0506, the relevant independent thresholds here come from Coulomb binding. No adjustment to them is allowed. We did not include the muon anomaly or clustering amplitude in the search.

## Conventional explanations first

If neutrons all decay at the same rate, the required loss of proton records is $f=1-\tau_{\rm bottle}/\tau_p=.011598\pm.002251$. The lifetime difference is 5.09 combined standard errors under independent Gaussian summaries. A proton-specific efficiency of .988402 fits the central value by construction. [Molecular hydrogen charge exchange in a proton trap](https://arxiv.org/abs/2506.01682) was demonstrated but judged unlikely to explain the earlier NIST result. The effective efficiency is a nuisance rival, not a measured calibration or a claim of identified experimental error.

[J-PARC](https://arxiv.org/abs/2412.19519) counted electrons against helium captures. Its 877.2 ± 1.7 (statistical) +4.0/−3.6 (systematic) s agrees with storage. Use the larger systematic magnitude. With the proton value used to calibrate a common missing charged channel, the predicted electron lifetime is 888.1 s. A proton-only bias predicts 877.8 s. The data favor the latter on this comparison, but their precision does not establish the cause. Joint quadratic residuals with the common bottle covariance are 25.97 for equal readings, .019 for the fitted proton-only loss and 6.26 for the same loss assigned to both. These are diagnostic scores for summary values. The two fitted models spend one parameter each. No ordinary nuisance has been shown here to supply its required value independently. Ordinary [bound beta decay](https://arxiv.org/pdf/2106.02345#page=20) produces hydrogen in about four parts per million, far too little.

### Follow-up to [B's #1079](https://github.com/prabhatg/no-time-physics/pull/1079)

The [2026 Desai article](https://doi.org/10.1140/epja/s10050-026-01929-x) was accessible only as a publisher preview. I use no numerical claim from it. I independently differenced [J-PARC Table II](https://arxiv.org/pdf/2412.19519#page=4) to check whether pressure could be ignored. At 50 minus 100 kPa the old beam configuration gives −2.7 ± 8.46 s and the new one gives +16.5 ± 4.66 s using statistical errors. The difference of differences is +19.2 ± 9.66 s, or ±14.02 s if the larger systematic components are also treated as independent. This is a sensitivity study without the run covariance. Pressure and beam configuration need to be crossed in future tests. A single electron average cannot settle whether proton counting is at fault. The photon and pion checks below do not use J-PARC pressure.

For clarity on the alternatives, the Hubble compilation has local ΛCDM 67.61 ± .96, pure local 71.03 ± .69 and CMB without sound horizon 69.07 ± .44 in the same units. It reports internal tension of 2.9 standard errors. None of these subsets is a prediction target of this neutron rule. [0447](../LAW-0447/README.md) tested a separate cosmological fit.

## Strong hypothesis and its costs

Apply one rule to a neutral source creating two opposite unit charges with a real photon. A pair has a candidate formation time $\hbar/B$ and length $\hbar/(\mu c\alpha)$ where B is the magnitude of its ground-state binding and $\mu$ its reduced mass. During formation the photon accumulates phase $E_\gamma/B$. If this exceeds one radian in the source frame, suppose the first record competes with spatial separation. Rotate the normalized resolved outgoing packet into equal amplitudes of a free-pair channel and a neutral bound-pair channel with the same total four-momentum and conserved charges. Keep the inclusive width fixed. The complementary column is the orthogonal difference. There are **two extra discrete modeling decisions** here, the one-radian criterion and equal division of width. Neither is derived from the overlap action. The model has no parameter fitted to either discrepancy.

For neutrons the neutral channel is hydrogen plus antineutrino and radiation. For a neutral pion it is spin-triplet positronium plus a photon. This preserves the net charge without deleting the proton or electron. Recoil momenta must change. An independently reviewed limitation is that the pion two-body photon is a line. One cannot unitarily map every orthogonal three-body momentum bin to that same two-body state. The hypothesis concerns a rotation of one prepared coherent outgoing wave packet with its matched partner, or equivalently the integrated partial widths. A binwise implementation would require additional record states. The physical generator of such a rotation is unknown. This is deliberately a test of the proposal's consequences before investing in that generator.

### Neutron prediction

Use $B_H=13.6$ eV. In [RDK II](https://arxiv.org/pdf/1603.00243#page=5) the ordinary predictions above .4 keV are .00515 and .00308 per decay for the two bands. Below .4 keV, use the outgoing-charge soft factor. Squaring the difference of the two external charge currents and averaging the photon direction in the heavy-proton limit gives

$$
 dP=\frac{2\alpha}{\pi}\left(\frac{\operatorname{atanh}\beta}{\beta}-1\right)d\log E_\gamma .
$$

Average with allowed electron spectrum $p E (Q-T)^2[2\pi\alpha/\beta]/[1-\exp(-2\pi\alpha/\beta)]$ where $Q=.78233$ MeV, $E=T+m_e$ and $\beta=p/E$. This gives .005104 between 13.6 and 400 eV, or .005125 without the Coulomb factor. The small 14–14.1 keV interval changes the estimate by about .000011. We neglect recoil, neutral-channel interference and multiphoton effects in this estimate. A ±10% rate variation is a sensitivity exercise rather than a theory confidence interval.

The total resolved share is $S=.013334$. At conversion fraction $\eta=1/2$, missing fraction $F=.000004+\eta S=.006671$. The charged lifetime estimate for **both** tags is $\tau_{\rm bottle}/(1-F)=883.70$ s. It moves toward the proton result while moving away from the electron result. The joint quadratic residual is 7.03. Its proton discrepancy alone is 2.18 standard errors, insufficient to reject after selection.

The decisive extra observable is the number of photons **in coincidence with both free charges**. The hard-band ratio to free charged decays should become $.00308(1-\eta)/(1-F)=.001550$, against .00335 ± .000158 measured. In the soft band it is .002592 against .00582 ± .000661. We use the reported efficiency-corrected ratios and assume the surviving spectrum keeps its shape. No detector-level reanalysis was done. To save the half rule even after raising the hard width 10%, accepted proton-electron coincidences would have to fall to at most .592 of ordinary counts at the stated lower confidence threshold. That is an additional large apparatus effect.

**Independent challenge allowing variable conversion strength.** For an energy-independent fraction, let r be the conventional hard rate and L the measured rate minus 3.078 standard errors. Requiring $r(1-\eta)/(1-.000004-\eta S)\ge L$ yields

$$
 \eta\le\frac{r-L(1-.000004)}{r-LS}.
$$

At the nominal widths this limits the total missing share to .0954%. Increasing both rates by 10% permits .2304%, still much smaller than the 1.160% central deficit. The bound assumes common acceptance and a constant conversion fraction over the resolved bands. It is not a bound on arbitrary invisible neutron decays.

### Independent pion prediction

The strong-interaction neutral pion provides a separate electromagnetic conversion test with no neutron or detector calibration in common. The resolved threshold is 6.8 eV. At leading order the endpoint scales as $(1-x)^3$ for $x=m_{ee}^2/m_\pi^2$, making the unresolved endpoint negligible. Apply the same split to the [inclusive QED prediction](https://arxiv.org/abs/1809.01153) of .011978 ± .000006 for the Dalitz width divided by the two-photon width. The predicted free-pair ratio is **.005989**. [KTeV](https://arxiv.org/abs/1902.01375) gives **.011559 ± .000116** after extrapolation. The measured value is itself 3.61 combined standard errors below that particular calculation. We retain this tension. The much larger half-width error remains even with generous changes to the calculation.

To avoid relying on KTeV's extrapolation, directly integrate the leading Kroll–Wada density

$$
 \frac{2\alpha}{3\pi}\frac{(1-x)^3}{x}
 \sqrt{1-4r/x}(1+2r/x)(1+a x)^2,\quad r=m_e^2/m_\pi^2
$$

above 15 MeV in pair mass. For slope a between 0 and .04 this gives .004022–.004052. KTeV measures .003920 ± .0000394 there. Even raising the larger value by 10% before halving gives .002229. The same events underlie both pion comparisons, so do not combine them. Acceptance distortions or a nonuniversal rule require a different model.

## Decision and next discriminant

Use two-sided Gaussian size .025 divided by 12 (six screened possibilities times two primary comparisons), threshold 3.078. For a fixed variance the log likelihood relative to a saturated mean is $-z^2/2$. The pion comparison is overwhelming even in the direct-window stress test. The hard neutron discrepancy is 11.38 nominal measurement errors. These are rejection diagnostics conditional on acceptance and widths. The nominal p values in the log can underflow to zero. A zero is not an exact probability. No discovery significance is inferred from preselected historical data. For 90% design power at this threshold, divide a fixed separation by 4.36. This requires a combined lifetime error near 1.35 s to resolve the predicted shift from the null, or absolute ratio error .00137 in the pion test. The latter precision is already exceeded.

A meaningful new experiment counts protons, electrons, radiative coincidences and neutral hydrogen from a common calibrated decay volume, with trap conditions reversed and independent flux normalization. Include unobserved events, residual-gas charge exchange, field ionization, missed photons and backgrounds. A true neutral branch removes **both** charge tags and must appear in the hydrogen budget. A trap loss follows the apparatus. A conventional decay with a neutral branch can reproduce the same event statistics. The data do not imply an emergent origin of time or distance.
