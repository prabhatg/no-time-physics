# Can the electron counter distinguish missing beta decays from a changed gate?

[Protocol](e-gate.md) · [Analysis](electron.py) · [Output](electron.log) · [Earlier comparison](../LAW-0507/anomaly.md)

The lead asked for an independent physical audit of J-PARC's gas detector. I used the published cell readings already available to the campaign. The new test predicts 50 kPa readings separately for each spin flip chopper configuration, using the measured pressure dependence of the detector background. The familiar difference of differences was known before the protocol. This is a retrospective transfer test. An additional gate-width calculation gives an experimentally distinct rival with the same lifetime at one neutron velocity.

## Which time can this apparatus read?

[Fuwa et al., Eq. (1) and Tables I–III](https://arxiv.org/pdf/2412.19519#page=2) use a 40 cm neutron bunch in a 1 m time projection chamber, with helium and carbon dioxide in an 85 to 15 mixture. Decay electrons and helium-3 neutron captures are counted during a common fiducial passage. Write $C=\rho\sigma_0 v_0$ for helium capture per unit exposure. The [inverse velocity approximation](https://www.icepp.s.u-tokyo.ac.jp/download/doctor/phD2018_nagakura.pdf#page=26) gives this constant because $\sigma(v)v=\sigma_0v_0$. The reference cross section is 5333 ± 7 barn at 2200 m/s. Let $S_i$ denote signal counts and $\epsilon_i$ their detection efficiencies. The apparent electron lifetime is

$$
 \widehat T = \frac{1}{C}\frac{S_{\rm He}/\epsilon_{\rm He}}{S_\beta/\epsilon_\beta}.
$$

This compares **two neutron-consuming processes**. A common redefinition of time cancels. To see the more general statement, let a neutron follow any path z, let $g_z(s)$ be a shared gate and $A_z(s)$ the probability of reaching that part of the path without loss. Suppose both hazards have the same local multiplier $h_z(s)$ per trajectory parameter s. Let the accepted beta partial width before efficiency be $u/\tau$, where $\tau$ is the total lifetime and u the fraction producing a free electron. For incident path measure dF, the corrected expected counts are

$$
 \left(\frac{u}{\tau},C\right)\int dF(z)\int ds\,A_z(s)g_z(s)h_z(s).
$$

The same integral includes competing losses, changing exposure, bunch timing and arbitrary common rate changes. At fixed C the count ratio therefore measures $u/\tau$ in the population limit. For independent Poisson incident neutrons, conditioning on the total detected tags gives a binomial split with beta probability $(u\epsilon_\beta/\tau)/(u\epsilon_\beta/\tau+C\epsilon_{\rm He})$. The conditional likelihood has no information about the common integral. Independent absolute flux and survival data can retain such information. For more general input streams the expected ratio argument holds for the ratio of means, without asserting the binomial likelihood.

A detector with post-trigger selection b and trigger A observes the beta product $u A b$. For $u=877.8/888.1$, $A=.9995$ and $b=.95$ this is .938513, identical to full visibility and $b'=ub=.938982$. These choices exhibit a degeneracy, not measured efficiencies. A measured trigger above 99.9% cannot by itself account for a 1.16% deficit. A calibrated post-trigger response and normalization are separately required. The two count models have unit likelihood ratio if only the product is available. At size .0125 a test of a fixed 1.160 percentage point loss requires combined standard error below .307 percentage points for 90% Gaussian power. Changing only the run spacing cannot break the exact product degeneracy.

## Pressure test with a physically specified background

[Fuwa et al., pp. 3–4](https://arxiv.org/pdf/2412.19519#page=3) report gamma backgrounds associated with gas scattering of 4.9–5.4% of beta signal at 100 kPa and 3.1–3.3% at 50 kPa. Their modeled background is subtracted. These percentages are **not errors to add again**. With chopper setting c, let $a_c$ denote a possible residual error in the background transfer as a fraction of that nominal background. Assume it is the same at both pressures, a premise that can fail if gas gain, spectra or shielding change. Then the inverse lifetime r in a cell has expectation $(1+a_c f_P)/T$ with background fraction $f_P$. We approximate the quoted fractions as relative to the true corrected beta rate. The normalization error in this approximation is second order in the residual when transferring between pressures. Infer a separate $a_c$ from each 100 kPa cell, then predict

$$
 r_{50,c}^{\rm pred} = g\,r_{100,c}+(1-g)/T,\qquad g=.032/.0515 .
$$

No low-pressure lifetime is used for calibration. The external T alternatives are [877.8 ± .3 s for magnetic storage and 888.1 ± 2.0 s for the proton beam average](https://cerncourier.com/the-beam-bottle-debate-at-psi/). Neglect the few parts per million of ordinary bound decay in this diagnostic. The second case represents the hypothesis that both beta tags lose the same fraction. It does not assume the proton measurement is correctly calibrated.

| Pressure and chopper | Measured lifetime in s | Statistical error | Cut error used | Other error used |
|---|---:|---:|---:|---:|
| 100 old | 870.9 | 3.5 | 2.8 | 5.5 |
| 100 new | 868.3 | 4.0 | 2.9 | 3.8 |
| 50 old | 868.2 | 7.7 | 2.7 | 4.8 |
| 50 new | 884.8 | 2.4 | 1.3 | 3.2 |

These are the published Table II values, taking the larger magnitude on each asymmetric error. The four cells span 49 fills across 2014–2023, with both chopper and calibration changes. The newer chopper increases beam intensity by a factor 2.8. The individual cells are not randomized simultaneous pressure swaps. [Desai (2026)](https://doi.org/10.1140/epja/s10050-026-01929-x) discusses pressure-dependent response and background. Only the publisher's preview was accessible, so neither a fitted coefficient nor a numerical conclusion from that article enters this test.

| External T | Required residual fraction of high-pressure background, old / new | Predicted low-pressure lifetime, old / new in s | Joint $\chi^2$ for two predictions | p |
|---|---|---|---:|---:|
| 877.8 | +.154 / +.212 | 873.50 / 871.87 | 5.34 | .0694 |
| 888.1 | +.383 / +.443 | 877.33 / 875.69 | 3.23 | .199 |

Inverting cell lifetimes to rates, propagate their errors with derivative $-1/t_i^2$. With rows ordered as in the table and $M=(-gI,I)$, the held-out covariance is $K=M C_r M^T+(1-g)^2s_T^2{\bf1}{\bf1}^T/T^4$. The primary cell covariance before inversion is diagonal, adding the three error columns in quadrature. For residual x, the score columns in [electron.log](electron.log) give $q=x^TK^{-1}x$, chi-square tail area, $-q/2$ versus a saturated mean at the same covariance, and the normalized Gaussian log density in inverse seconds. The transfer tests have two held-out cells. These likelihoods are conditional on the training choices and on a first-order summary error model. The reported combined J-PARC chi-square of 15.8 for three degrees of freedom uses a different combination. Do not multiply it into this result.

**Calibration cost matters.** Without any residual the primary four-cell p values are .135 at 877.8 s and .00280 at 888.1 s. The latter benchmark only survives the transfer test after spending two large background offsets. The necessary high-pressure corrections of 17.2 and 19.8 s are large relative to the quoted other systematic errors of 5.5 and 3.8 s. The combined gas-induced background uncertainty is +1.1/−2.0 s in Table III. An unconstrained residual can absorb discrepancies but there is no evidence for errors of the size required at 888.1. A background-only transfer around 877.8 predicts a positive residual at 50 kPa with the new chopper, where the observed central value corresponds to a negative one.

**Sensitivity.** Using only statistical errors gives p=.000794 and .0193 respectively. Taking the other systematic term to be perfectly correlated across all cells, with cut and statistical errors independent, gives .00693 and .0556. At the two external benchmarks the primary decision level is .0125 each. The decision for the ordinary benchmark depends on covariance. Independent variation of g over the four old/new endpoint combinations gives primary p ranges .068–.072 and .152–.256. Proportionality to gas pressure alone gives .0666 and .246. Inverting the transfer with T free gives 864 ± 27 and 913 ± 16 s for the two choppers using linearized error in the inverted readings. Their rate separation is only 1.51 standard errors. No single pressure correction has been identified by these four readings. Transferring calibration needs raw cut-sideband counts, gas fills, waveform efficiencies, live-time and gate logs, beam spectra and common calibration covariance.

## An independent gate test

The common gate premise can be tested by changing neutron speed. In a design with a rectangular 40 cm bunch moving in a 1 m chamber, the full-containment plateau has duration $W/v$ with $W=.60$ m. Suppose a beta-specific electronics or cut edge shortens this window by a fixed d, with helium exposure unchanged. Its normalized accepted rate factor is $1-dv/W$. A matched window has no such effect. A fixed displacement of the accepted spatial boundary would instead give a constant fractional loss. The [historical J-PARC study](https://www.icepp.s.u-tokyo.ac.jp/yamashita/archives/ieki/ieki_dthesis.pdf) motivates the illustrative 500–1200 m/s range. We do not assume the current apparatus uses these precise gates.

Fit the positive control d at 800 m/s **only** to make a true lifetime 877.8 s appear to be 888.1 s, which gives $d=8.698$ microseconds. A beta-specific time loss of this sign could mimic a common neutral decay fraction. To make a genuinely long electron lifetime appear shorter would require excess beta records, longer relative exposure or losses on the helium side.

| Speed in m/s | Fixed missing fraction in s | Fixed beta time loss in s |
|---:|---:|---:|
| 500 | 888.1 | 884.21 |
| 800 | 888.1 | 888.10 |
| 1200 | 888.1 | 893.34 |

This is a design forecast with one calibration, not a claim about the published J-PARC average. The predicted difference of normalized rate factors at 500 and 1200 m/s is .010148. For independent equal errors per arm a two-sided .0125 test has about 90% power at .00190 standard error per arm or better, treating the calibration as fixed. Include its uncertainty and all covariances in an actual design. Reverse the gate asymmetry in offline waveform analysis and use independent pulser timing plus measured bunch profiles. Calibrate velocity both by time of flight and by wavelength, using an independent spatial standard. Monitor departures from the inverse-velocity capture law. A fixed fractional efficiency or fixed spatial edge can still imitate a constant missing fraction. Cross-tagged electron and proton events, neutral-atom searches and absolute efficiency calibrations are needed. This test uses a supplied length and a measured timing reference. It does not distinguish emergent from conventional time.
