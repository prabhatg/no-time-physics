# Measurements and decisions

[Protocol before scoring](https://github.com/prabhatg/no-time-physics/commit/ab561651b106427e455874f5f2d19b98d297f880) · [Inputs](inputs.csv) · [Computations](score.py) · [Results](score.log). This is a retrospective comparison with published observations. No inferred rates are raw counts of microscopic events. The later [Agent B supplement](boundary.md) has its own [decision record](supplement-gate.md). There is no combined discovery significance.

## 1. Single electron · a direct cost of turning

At small $bT$ the proposed power on a circular trajectory is $mc^2p^2 b^2T$ where $p=\gamma\beta$ and b is the proper angular rate. The relativistic Larmor result is the same expression with $T_{\rm em}=(2\alpha/3)\hbar/(mc^2)$. Thus at one radian of rest phase the ratio is $3/(2\alpha)=205.554$. This prediction uses the usual charge coupling, motion-to-frequency calibration, a specified total emitted power and no added conventional radiation.

[Asner et al., Fig. 2 and p. 4](https://arxiv.org/pdf/1408.5362#page=4) quote **1.61 ± .04 fW** inferred from the slope of the longest track segment of a roughly 30 keV trapped conversion electron. The initial segment alone has no separately quoted slope. Their perpendicular vacuum comparator is 1.74 fW. They received .66 ± .16 fW in the apparatus. Only the first number estimates total loss.

* The strong rule predicts **357.664 fW**, 222 times the observed estimate. It fails the protocol's factor-ten scale check with the free-space mapping. To save it by modifying the environment requires a factor .00450. Taking the reference and measurement error literally gives a nominal scale error .000112, excluding uncertainties in that transfer.
* Using an illustrative mean field of .9421 T and 30 keV gives 349.95 fW. The measured power corresponds to about 463 MHz/s there. The model predicts about 100,569 MHz/s. The [electron audit](electron-audit.md) solves the magnetic evolution, examines track selection and checks the later [Phase II Fig. 26a](https://arxiv.org/pdf/2303.12055#page=27). The illustrative field was calibrated on a different line. We do not treat it as a precise setting for this event.
* Eligibility is a detected trapped track. An unknown waveguide transfer, unobserved initial electrons, chirp selection and unresolved losses preclude a population claim. No specified probability law for the apparatus responding to a new outlet exists, so we withhold a formal likelihood and detection power here. A standard electromagnetic model with boundary effects is a viable rival.

## 2. LEP · an energy supply test

The [LEP beam calibration report](https://arxiv.org/pdf/hep-ex/0410026#page=70) gives six tune comparisons. [Transcription](lep.csv) uses Table 20, including its rounded component errors and reported totals. We retain those totals. The 91 GeV entry is **beam** energy. The effective radius is 3,026 m from Eq. 3. For $\beta$ near one, a full set of bends requires approximately $2\pi\hbar c\gamma^4/\rho$ at the proposed Compton time. We keep the finite-speed factors in code.

| Beam energy | Fills | Conventional loss, GeV per turn | Required at one radian | Most generous RF supply |
|---|---:|---:|---:|---:|
| 91 GeV | 1 | 2.005 | 412.08 | 3.666 |
| 80 GeV | 5 | 1.197 | 246.14 | 3.666 |

The orbit calculation asks what a drive would have to supply to **keep** a particle circulating at this energy. Without that work the trajectory cannot persist. [LEP's RF team](https://proceedings.jacow.org/p01/PAPERS/MPPH123.PDF#page=3) gives a record of 3,666 MV, used as a deliberately favorable maximum for all fills. One elementary charge gains at most 3.666 GeV from that voltage, even granting perfect phase. The 1998 run predates this 2000 record.

The [independent ring derivation](ring-audit.md) weakens the orbit assumptions. For any periodic closed path of length 26,659 m with instantaneous $\gamma mc^2$ in 80–100 GeV, the normalized exponential history costs **at least 173.375 GeV per turn**. Even 40–120 GeV gives 8.229 GeV. This uses a Fourier inequality, not a circular path through the straight sections. The bound requires the stated orbit, a settled history and a drive without an uncounted work source. It is a deterministic incompatibility within those assumptions. No tail probability is assigned to a missing energy supply. The field and energy-calibration bridge is explicit in the audit. This is the strongest exclusion.

**Conditional precision check.** The reported tune minus magnetic-model energy is +3 ± 21 MeV for fill 5128. All six standardized discrepancies are below 1.4 in magnitude. [Altschul](https://arxiv.org/pdf/0905.4346#page=6) suggests a relative sensitivity of .0006 to extra loss. If applied directly it limits an additional one-radian dissipative fraction to $2.92\times10^{-6}$. If this outlet replaces standard radiation, the corresponding time ratio in units of the Compton time would be .0048620–.0048678 on the short exponential branch. **These are sensitivities.** The actual tune fit assumed conventional loss and recalibrated voltage. The relation between fractional energy and fractional loss is not a model-free equality. The RF budget above is independent of this interpretation.

## 3. Moving weak clocks · sensitivity differs by many orders

Use the [CERN ring lifetimes](https://doi.org/10.1038/268301a0) divided by the independent boost, as tabulated by [Noordmans et al.](https://arxiv.org/pdf/1412.3257), and [MuLan](https://arxiv.org/abs/1010.0991) for both rest lifetimes assuming CPT. Values are carried from LAW-0490. The boost 29.327 ± .004 has already entered the reduced values. The 7 m radius is a rounded design scale. Varying it from 6 to 8 m gives $R-1$ of $7.15$ to $4.02$ times $10^{-26}$ at $T_C$.

For constant R and given a prepared surviving muon, survival at geometric interval s has probability $\exp(-Rs/\tau_0)$ under the stipulated exponential clock. A finite accepted decay window, detector and injections can distort this. This is a reduced-lifetime test with published errors. At 7 m the prediction is $\tau_0/R$ with $R-1=5.25\times10^{-26}$, a shift of $-1.15\times10^{-31}$ s. The model loses about 57 eV over one mean lab lifetime versus a beam energy of about 3.1 GeV. Stationary motion is adequate at current lifetime precision. An uncontrolled change in acceptance can swamp the proposed signal.

| Charge | Reduced lifetime, μs | Standard errors from 2.1969803 ± .0000022 μs | Two-sided p |
|---|---:|---:|---:|
| Positive | 2.1966 ± .0020 | −.190 | .849 |
| Negative | 2.1948 ± .0010 | −2.180 | .0292 |

Neither fails at the stated .0125 threshold. Fixed-Gaussian log likelihood changes relative to ideal dilation are below $10^{-20}$ in magnitude. Detection power for the microscopic shift equals size to shown precision. If only the rate is changed, holding the boost and support trajectory fixed, inverting the intervals gives T ceilings 1.35 and 1.26 ps. Those large times would themselves require a different energy and orbit reconstruction. No physical exclusion at that precision is claimed.

## 4. Stored energy and coasting inertia

[Rainville et al.](https://doi.org/10.1038/4381096a) compare precision atomic mass differences with gamma-ray energies in silicon and sulfur. For $1-\Delta m c^2/E=(-1.4\pm4.4)\times10^{-7}$ the universal coasting response gives z=−.318, p=.750. With the stated two-sided .0125 Gaussian decision the coefficient range is [.999999041, 1.000001239]. A model in which excitation energy never counts toward inertia is decisively inconsistent under that calibration. For a residual shift j in quoted errors the log likelihood change is $jz-j^2/2$ and power is $\Phi(-z_* - j)+\Phi(j-z_*)$, $z_*=2.497705$. The zero-response rival has effectively unit rejection power. Ordinary relativistic binding predicts the same coefficient as the carried law, so they tie. Nuclear binding, spectroscopy, charge calibration and photon momentum conservation are external inputs. The mass result does not determine T.

## 5. An independent spatial check

[ICARUS, pp. 14–18](https://arxiv.org/pdf/1208.2629#page=15) report a geodetic baseline of 731,221.95 ± .09 m, the Earth rotation correction +2.2 ns and 25 beam-associated events. The calculated near-light transit is 2,439,096.081 ns. The measured reference-minus-flight time is .10 ± .67 statistical ± 2.39 systematic ns. After the same rotation correction the flight estimate differs from geodesy by **−.030 ± .744 m**, or about .04 standard errors. The baseline uncertainty enters the reported error budget and is counted once.

This tests propagation and synchronization at the roughly one-part-per-million level on a known route. It uses an ultrarelativistic neutrino, calibrated photon speed, surveyed fiducials, GPS-based time transfer, reconstructed events and supplied rotation. It is a one-way comparison. The central radar experiment in the [model](model.md) is still missing. Coasting memory leaves this calibration unchanged. It therefore cannot determine whether the geometry was generated.

## Scope

Binary exclusions from the protocol are scale, physical feasibility or conditional Gaussian comparisons, as marked. The three scalar .0125 tests (two lifetimes and mass) have union bound .0375. The one-way residual is descriptive. No pooling across the old campaign or the review-triggered supplement. The numbers and constants are rounded in [inputs.csv](inputs.csv), with [CODATA 2022](https://physics.nist.gov/cuu/Constants/) as the microscopic reference. Independent reviewers use slightly different rounding. No new raw apparatus data were collected.
