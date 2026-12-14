# One moving field, two private clock records

**CONDITIONAL joint prediction.** Calibrate once with the drift Y of Yb⁺ E3/E2. In [model B](transfer.md), the slope of the difference of the locally corrected E3 and Cs records, divided by the baseline mean, is $C=117643Y/93130$ at commissioning. The same Y fixes differential free fall and the scalar kinetic fraction. Raw walks retain a relative variance floor of 4/3. Corrected records have projection variance $(5q_3+8q_C)/L^2$ with unlimited fuel at quadrature. The signed prediction uses ensemble means per preparation, avoiding ratios of random signed readings.

**VERIFIED scope.** Extension of [B232](../../../../docs/theory-B232-T620.md), [T618](../../../../docs/theory-B232-T618.md), [T619](../LAW-0056/precision.md) and [T620](../../../../experiments/T620/result.md). The Ramsey overlay, cap, erasures and temperature are new theoretical choices. No new experimental IDs. [Protocol](event-freeze.md) · [Follow-up after scoring the motor](efficiency.md) · [Arithmetic](event.py) · [Log](event.log) · [Lean](Event.lean)

## 7a · Is V an action?

**REFUTED in general.** For the [minisuperspace Hamilton–Jacobi function](dynamics.md),
$$
D_\tau S_0=B^{-1}(-p_x^2+G^{AB}p_Ap_B)=-2BU.
$$
It is constant along a moving free null solution with nonzero evolution vector. A test atom can keep ticking there. Even at fixed moduli, a cyclic local state can return after one positive turn, impossible for an exact increment of a single-valued function of that state. T618 gives an order obstruction. Exchanging a shift and a mark changes B by 1/3 turn while the mechanism returns. Only 31/116 held pairs matched and even optimized pairing was bounded by 48/120 on the full table.

**CONDITIONAL restricted identification.** On one WKB history, take the two adiabatic test-level actions $S_n=-\int E_n\,d\tau$ after removing drive and geometric phases. In cycles,
$$
V_i=-\frac{S_e-S_g}{h_{\rm Planck}}
=\int \nu_{i0}\exp\left\{\int_{q_0}^{q}
[d\ln(R_\infty c)+K_i d\ln\alpha+M_i d\ln\mu+Q_i d\ln X_q]\right\}d\tau .
$$
Use constant sensitivities locally. The Rydberg term cancels in ratios and cannot be recovered from them. Substitute the [three covectors](transfer.md) for any flat motion. In model B, at fixed electron mass in fixed units, $d\ln(R_\infty c)=2d\ln\alpha$ to leading order. Thus $\partial_\chi\ln\nu_i=(2+K_i+9M_i/13400)\partial_\chi\ln\alpha$. On a specified monotone trajectory the outer measure is $d\chi/\dot\chi$ or $d\ln a/H$. Distinct momenta at the same χ and turning points defeat a universal V(χ).

**VERIFIED distinction.** The internal action difference solves $D_\tau V_i=\nu_i$ on that path. A local device must retain winding and phase, or an estimator plus reference history. An unbiased event estimate then has zero conditional residual relative to this increment. Unrecorded paths, phase slips, phase-dependent loss or outcome-based stopping can defeat the condition. Even perfect local phase accumulation does not guarantee the same terminal phase across distinct journeys.

**VERIFIED second meaning of V.** On the fair walks a multiplier of constant conditional mean g independent of the move gives potential $g x^2$ or $4g x^2$ by the B232 expectation equation. This potential need not be an action. When g changes, $\Delta(gV)=g_k\Delta V+V_{k+1}\Delta g$. Keep the second term when inferring the accumulated gain-weighted increment from endpoints. Position endpoints alone no longer predict it.

## 7b · Frequency inputs and observer

| VERIFIED response relative to Rydberg | K for α | M for μ = proton/electron | Q for Xq | Source |
|---|---:|---:|---:|---|
| Yb⁺ E3/E2 | −6.95 | 0 | 0 | [Lange et al., Eq. 2 and following paragraph, Table II](https://arxiv.org/pdf/2010.06620) |
| Yb⁺ E3 | −5.95 | 0 | 0 | [Yb⁺ rows in Table 1](https://doi.org/10.3389/fphy.2023.1104848), electronic approximation in [Eq. 3](https://arxiv.org/pdf/1407.4408) |
| Yb⁺ E2, alternative | +1.03 | 0 | 0 | [Same table, 5d state](https://doi.org/10.3389/fphy.2023.1104848), same approximation |
| ¹³³Cs hyperfine | 2+0.83 | −1 | +0.002 | [Huntemann et al., Eqs. 3–5 and following text](https://arxiv.org/pdf/1407.4408), [Lange et al., Eq. 2](https://arxiv.org/pdf/2010.06620) |

**VERIFIED arithmetic.** Adopt the published differential −6.95 with E3 −5.95, effectively E2 +1.00. The individually tabulated coefficients instead imply −6.98. Keep both. In $10^{-18}/{\rm yr}$ with A, M, X denoting log drifts of α, μ, Xq,
$$
C=(-5.95-2.83)A+M-0.002X,\qquad Y=-6.95 A,\quad M=9A/13400,\quad X=0 .
$$
At Y=−6.8 this gives $C=-1999931/232825\simeq-8.58985$ and E2/Cs $C-Y=-1.78985$. Keeping E3 fixed and using −6.98 gives −8.55293 and −1.75293. The latter clock combination is algebraically redundant. The observed −31±34 for E3/Cs allows both and zero. Even the coefficient spread exceeds the small proton contribution.

**CONDITIONAL protocol.** Separate preparations, local oscillators, pulses, reservoirs, headings, scattering and counters. Preregister locations, launch classes, epoch windows and packet IDs. Compare sealed records later, retaining silence in the launch inventory. No shared drive, common stop pulse, pairing on success or final-reading alignment. A delayed meeting does not imply equal durations. The moduli are a common physical background. Independence is conditional on it and on absence of further correlated fluctuations.

**REFUTED sufficiency of private logs.** Each Ramsey channel measures atom minus local oscillator in fractional changes. Add an arbitrary drift to both Cs and its oscillator. This leaves every local mark and Y unchanged while moving C. Require a measured differential oscillator phase history through an independent reciprocal link, with delay, dead time, location, relativistic and exposure corrections. Transfer records must be logged during operation and can be compared afterwards without driving either rail. Use signed comparisons at a specified epoch, accounting for unequal window centroids for linear trends. Swap references as a control. A year, phase references and transfer are supplied. The numerical example assumes perfect reference corrections and frozen background per block. The historical measurements calibrate a ratio law and do not establish independent rail operation.

## Two kinds of variance

**CONDITIONAL counting law.** Each attempt produces a fresh private Ramsey outcome $y=\pm1$ with $P(+)= [1+\mathcal V_i\sin(D_i\epsilon_i)]/2$ and $D_i=2\pi\nu_i\tau_i$. Here ε is fractional detuning. Mark every move including zero rewards with
$$
z=y/(\mathcal V_iD_i),\qquad b_i=E z=\sin(D_i\epsilon_i)/D_i,\qquad
q_i=\mathrm{Var}(z)=1/(\mathcal V_iD_i)^2-b_i^2 .
$$
The small-signal gain is unity. Use the reference-corrected signal so $b_3'-b_C'=C$ in fractional units at commissioning. With varying oscillator corrections add them per shot to the linearized estimate and propagate their covariance. Record $R_i=\sum r$, $W_i=\sum r(1+z)$ and $Z_i=W_i-R_i$. Subtract the **same device's** motor record, including negative and zero moves.

**VERIFIED conditional moments.** For independent fair first exits with m=L or L/2 the expected step counts are $m^2$. A draws 3 or −1 equiprobably. B writes $4-4hu$ with incoming and outgoing headings h,u. Then $E R_i=L^2$, $E\sum r^2=(5,8)_i L^2$. Write $v_3=(2L^4+10L^2)/3$ and $v_C=(32m^4+208m^2)/3-64m$ at m=L/2. Conditioning on each complete transport log gives
$$
E[(W_3-W_C)^2]/L^4=(b_3-b_C)^2+
[(1+b_3)^2 v_3+(1+b_C)^2 v_C]/L^4+(5q_3+8q_C)/L^2.
$$
For Z replace $1+b_i$ by $b_i$ in the variance term. At quadrature the raw transport term is $4/3+62/(3L^2)-32/L^3$, or 6528/4096 at eight. Its absolute variance grows like the square of the original mean. The projection contribution grows only as $L^2$. The corrected difference removes the transport floor at zero detuning. Fixed nonzero detunings leave an order-$b^2$ floor. Normalization uses the baseline mean squared throughout. The corrected mean itself vanishes at calibration.

**VERIFIED bias control.** With independent identically prepared copies of each type, T618's $E(A-B)^2-[E(A-A')^2+E(B-B')^2]/2=(EA-EB)^2$. Use signed means to retain direction. Cross-correlating A and B adds −2 Cov if within-type copies stay independent. Copying a fair bit reduces unit-bit disagreement from 2 to 0 with identical marginals. Random reassignment inside preregistered classes diagnoses correlation without optimizing a match.

### What quantum time adds

**UNRESOLVED universal variance.** [Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885) condition on a clock. The constraint supplies no unique resolution kernel. For an ideal translation clock with $p_T+H=0$, projection at T gives ordinary unitary evolution. Smearing that projector by centered Gaussian time error of variance $s^2(T)$ multiplies a coherence of gap ℏω by $\exp(-\omega^2s^2/2)$ by the Gaussian characteristic function.

**CONDITIONAL alternatives.** For independent jitter per shot put this factor once in visibility. At quadrature it inflates q by $\exp(\omega^2s^2)$. For a whole-run reference instead, independent elapsed-time errors contribute $s_3^2/T_3^2+s_C^2/T_C^2$ to a plain fractional difference. A private whole-run frequency error multiplies $R_i/L^2$ in the weighted readout. Its contribution becomes $E[R_i^2s_i^2(T_i)/T_i^2]/L^4$ per rail in linear response, assuming conditional centering. Never count the same error again as visibility loss.

**CONDITIONAL fundamental-decoherence benchmark.** Use the order estimate in [Gambini and Pullin, p. 5](https://arxiv.org/pdf/gr-qc/0603090) with unit coefficient $s=t_P^{2/3}T^{1/3}$ and rounded $t_P=5.39\,10^{-44}$ s. Two independent equal exposures give plain relative variance $2(t_P/T)^{4/3}$, about $4.07\,10^{-58}$ at 1 s or $1.59\,10^{-56}$ at 64 ms. For designed durations scaling as $L^2$ this decays as $L^{-8/3}$. The comparison durations do not synchronize the random exits. Persistent fractional offsets instead give a constant floor. **REFUTED** Slower variance growth as a universal consequence of conditional time.

**CONDITIONAL T620 check.** Exponential population decay with lifetime τₚ gives coherence $\exp[-T/(2\tau_p)]$ in the lifetime-limited case and Lorentzian FWHM $2\pi\Gamma_{\rm Hz}\tau_p=1$. Additional Markov dephasing γ raises the product to $1+2\gamma\tau_p$. The fractional-power example is generally non-Lorentzian. [T620](../../../../experiments/T620/result.md) admitted sodium 1.0010±0.0025 and rubidium 0.9994±0.0032 out of ten, with a shared lifetime method. Keep Sr broadening 1.83 and the separate pion energy row 1.076±0.037 outside that comparison. No usable independent nuclear width. These rows identify neither a universal jitter nor Yb⁺ and Cs contrast.

## 7d · Every start, including silence

**VERIFIED finite calculation.** First exit through attempt 64 inclusive at L=8, private cap per rail, one packet per launch including partials, independent retention p=15/16. A separate ledger retains launch, exit and attempt flags through deletion. Exact recursion extends each state (x,h) by each private choice r, carrying path count n, total reading e, total squared reading f and summed squared marks k to $(n,e+nr,f+2re+nr^2,k+nr^2)$. Absorbed states leave the recursion. No Monte Carlo.

| VERIFIED per launch | E3 | Cs |
|---|---:|---:|
| Kept complete | 0.597109 | 0.930370 |
| Kept partial | 0.340391 | 0.007130 |
| Deleted complete | 0.039807 | 0.062025 |
| Deleted partial | 0.022693 | 0.000475 |
| Expected attempts N̄ | 44.920435 | 15.896133 |
| Mean motor reading given kept completion | 34.0438 | 61.8574 |
| Total retained motor reading per start | 42.1129 | 59.6105 |

**VERIFIED.** Joint kept completion probability 0.555532. The unnormalized retained difference is −17.497590 turns per start even at zero drift. Let I indicate retention. Count erased packets with zero contribution and preserve the denominator. For per-move first and second motor moments $(\mu_r,\nu_r)=(1,5),(4,32)$ the unbiased signal estimator is $IZ/(p\mu_r\bar N)$ including retained partials. Survival to the next attempt is predictable, so its variance at quadrature is $q\nu_r/(p\mu_r^2\bar N)$. State-dependent deletions invalidate this correction. If erasure depends on the unobserved mark, report bounds or leave it unresolved.

**VERIFIED stronger result after the motor calculation.** Keep all Ramsey marks. $I\sum z/(p\bar N)$ is unbiased over starts with variance $q/(p\bar N)$ at quadrature. This improves variance by **exactly 5 and 2** for any private predictable cap independent of the marks under the specified routing. The score at zero for fractional detuning is $I\mathcal V D\sum y$, giving Fisher information $p\bar N/q$. The estimator attains its inverse locally, including unknown common offset by differencing independent estimates. The packet average $I\sum z/(pN)$ instead has variance $q E[1/N]/p$ for N positive. Conditional and per-start unbiasedness differ. A private random detuning shared within one packet, adding covariance v between marks at the same marginal q, changes optimal per-bit weight to one proportional to $1/(q-v+Nv)$ by inverse covariance weighting. The packet average then has a floor v/p. Test within-packet lag correlations before using the bound.

**CONDITIONAL cost.** Use unit contrast, 1 ms and illustrative 642 THz versus 9,192,631,770 Hz ([SI definitions](https://www.bipm.org/en/measurement-units/si-defining-constants)). At eight, q₃ ≈ 6.15×10⁻²⁶ and qCs ≈ 3.00×10⁻¹⁶. Corrected motor difference variance is 3.747×10⁻¹⁷ unlimited or 4.023×10⁻¹⁷ capped with erasure. The efficient capped value is 2.011×10⁻¹⁷. The unlimited motor needs about 5.08×10¹⁷ independent pairs for unit signal-to-noise on the central one-year displacement against an exact baseline. Two equally noisy epochs double the required number per epoch. This toy apparatus would be an inefficient discovery instrument.

**CONDITIONAL thermodynamics.** At quadrature each independent unbiased outcome costs at least $k_BT\ln2=2.8710\,10^{-21}$ J to reset at 300 K for degenerate memories in a cyclic isothermal protocol without side information ([Landauer test](https://doi.org/10.1038/nature10872)). The mean Ramsey-only bound per pair is 2.2968×10⁻¹⁹ J for 80 unlimited attempts or 1.7460×10⁻¹⁹ J for 60.81657 capped attempts, including later-erased attempts. Count a reset only once. Loss is not itself proof of thermodynamic erasure. Routing, inventory, oscillators, communication and flags cost extra resources outside this bit bound. Correlations, compression or a retained copy change the entropy accounting.

## 7c · One falsifier per area

| Area | Evidence at this checkpoint | Decisive input | Next falsifier |
|---|---|---|---|
| Time and clocks | **CONDITIONAL** C/Y ≈ 1.26321 | Corrected references and the same rolling field | Reject a zero signed drift residual after swapping references |
| Mechanics and relativity | **CONDITIONAL** Phase integrates proper time | Velocity, paths, potentials and transfer delays | Reverse the paths and test the predicted integrated phase |
| Quantum matter and measurement | **VERIFIED** Variance factors 5 and 2 at quadrature | Fresh private marks and retained motor histories | Reweight identical raw packets and test both factors |
| Electromagnetism and optics | **CONDITIONAL** E2/Cs −1.790×10⁻¹⁸ per year | Adopted optical differential | Measure E2/Cs in a disjoint run with independent references |
| Strong and nuclear | **CONDITIONAL particle physics** Xq drift zero and proton/electron drift +6.57×10⁻²² per year | Strong threshold cancellation and fixed light masses | Detect a nonzero nuclear response after optical subtraction |
| Weak interaction | **UNRESOLVED** Four rank-three Dirac blocks on a separate geometry | Physical normalization, soft B−L breaking and lepton mixing | Show every normalized sneutrino direction violates a mixing bound |
| Statistical and many-body | **CONDITIONAL** 1.746×10⁻¹⁹ J capped Ramsey reset minimum | 300 K, unbiased blanks, no side memory | Measure cyclic heat below the bound with entropy stores closed |
| Condensed matter | **UNRESOLVED** Trap and support drift can imitate C | Independently mapped strain and temperature | Change substrate and test residual invariance |
| Fluids | **CONDITIONAL** Pressureless coupled density scales as mass times inverse volume | Conserved comoving number | Test continuity against a separately measured mass drift |
| Plasma | **UNRESOLVED** Propagation and field shifts | Dispersive delay and Stark maps | Change density and test the corrected link residual |
| Gravity | **CONDITIONAL** Ti–Pt η ≈ −9.70×10⁻¹⁶ | Earth composition, unscreened long range | Establish the opposite sign for positive α drift |
| Astrophysics | **CONDITIONAL** α lower in the past on the chosen rolling branch | Same field in absorbers, no screening | Find robust opposite sign at matched redshift across species |
| Cosmology | **CONDITIONAL** Ωkin ≈ 2.52×10⁻⁷ and 1+wχ ≈ 7.21×10⁻⁷ | Cold start and hidden positive source | Exclude the linked kinetic fraction at independently fixed A |

**CONDITIONAL cheapest cross-sector falsifier.** Reprocess an existing independent-reference E3/Cs comparison spanning two epochs, if its oscillator transfer and missing-record ledger survive. Measure one signed residual $C-kY$ with $k=117643/93130$ and variance $\sigma_C^2+k^2\sigma_Y^2-2k\,\mathrm{Cov}(C,Y)$ plus independently assessed link and sensitivity systematics. Test both published sensitivity choices. A reproducible discrepancy beyond the uncertainty budget refutes this joint closure. The published central residual is −22.41 in the stated units, smaller than even the reported Cs uncertainty. The required raw ledger and covariance are **UNRESOLVED**. A comparison of weights alone can test transport more cheaply but cannot test the particle coupling.
