# Measurements and conditional decisions

The [gate](gate.md) was [committed](https://github.com/prabhatg/no-time-physics/commit/a4081d55179709b42747b948b2046a4f6dfed78a) before evaluating the new candidate. The previous results were known. The comparisons are retrospective. Four .0125 slots cover the two longest holds, the primary integrated flavor comparison and the contact-budget scan family. No pooling. Supplementary tests, historical reports, the directional refinement and reference sharing were developed or selected after the gate.

## 1. Cesium, fixed two-contact law

Use [Xu et al., Fig. 2](https://arxiv.org/pdf/1907.03054#page=2) and [Panda et al., Fig. 2](https://arxiv.org/abs/2210.07289). Copies from LAW-0492 are unchanged from the deposits. They are aggregate data products. All three files are credited under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Filenames changed. Calculations here are our own.

| Source | Original and local copy | MD5 |
|---|---|---|
| Victoria Xu et al., [Data for probing gravity by holding atoms for 20 seconds](https://zenodo.org/records/3451459) | Fig2A_rawData.csv, [Xu2a.csv](Xu2a.csv) | 72a22fa671cce2802546ea22f8d924b5 |
| Same | Fig2c_rawData.csv, [Xu2c.csv](Xu2c.csv) | eb8995325b36f1a5ad67e865dc67eda0 |
| Cristian D. Panda, Matt Tao, James Egelhoff, Miguel Ceja, Victoria Xu and Holger Müller, [one-minute interference data](https://zenodo.org/records/15227841) | Fig2 - new.csv, [Panda2.csv](Panda2.csv) | ab87a325bc5f79a7318a9aeb4f371af0 |

**Mapping.** In the downward coordinate an output imparts $q=F/B$ by the unitary $\exp(iq\hat x/\hbar)$ with $F=2.207\times10^{-25}\times9.8$ N. Replace the coherent potential $-Fx$ during the hold. A stationary support, opposite recoil, sharply calibrated hold, fixed wave packets, measured lattice geometry and compensation of external phases are assumed. A path separation d gives $\phi=qd/\hbar$. Zero source gives unit gain at fixed B with q set to zero. Reversing the force conjugates the phase and leaves visibility unchanged. A cosine alone cannot detect this sign. A force-free reference can also have no channel at all.

As in LAW-0492, an ideal directional perfectly reflected massless carrier with no extra power gives $P=Fc/2$. With one outgoing bosonic family and one recoverable unbiased bit per output the [entropy current ceiling](https://doi.org/10.1088/0305-4470/16/10/012) gives $B=\sqrt{\pi P/(3\hbar)}/\ln2=2.588572455\times10^9$/s. The assumed equality is deliberately generous. A single monochromatic mode with fixed momentum cannot simultaneously attain the coding ceiling. The [apparatus audit](atom-audit.md) discusses bandwidth, extra routes and the missing microscopic implementation. A locally generated choice need not send a bit downstream. The assumption about exported labels is essential to this numerical budget.

The specified contacts use $A=2B$ opportunities/s. With $L(z)=\exp[At(z-1)]$ in the [two-component gain](model.md), the slower damping is $D=4B\sin^2(\phi/4)$. The magnitude is bounded by $\exp(-Dt)$ for these small phases. Both exact components enter [atomcheck.py](atomcheck.py). The response of the slow component is $\sin(\phi/2)/(\phi/2)$ times $Fd/\hbar$, essentially unity here. No universal optimization over smaller B is justified. Full-turn phase aliases can suppress loss and also remove the required fringe slope.

[fringes.py](fringes.py) reads Xu milliseconds and Panda seconds, 150 and 160 aggregate points respectively. Fit a free offset and two signed quadratures at 12.7 kHz and 38,700 rad/s, as in LAW-0492. The Xu nine lattice periods give about 3.9 μm. The Panda separation is about 1.9 μm. The latter fit coefficient 38.7 is interpreted per millisecond. The primary template is a fixed measurement direction, not a free frequency estimate. U uses equal weights and W inverse squared reported errors. No individual impulse, common shot phase or complete launch record is available.

| Longest scan | Fitted amplitude U / W | Predicted upper limit | Conditional p upper U / W |
|---|---|---:|---|
| Xu 20.0208 s, 25 points | .067570 / .088078 | .000004242 | .002423 / .00000757 |
| Panda 70.0709 s, 20 points | .026665 / .022852 | .00003445 | .04788 / .10189 |

The Xu contrast is too high under both noise treatments. Panda is inconclusive under this test. The original authors use different visibility calibration and null simulations. The [score](score.log) and [independent evaluator](atomcheck.log) agree. The inherited descriptive [fringe log](fringes.log) reports zero-signal comparisons and .025 lower bounds only. The decision here uses the .0125 bounds in atomcheck.log.

**Error model.** After whitening by row multipliers $w_i=1$ or $1/\sigma_i$, assume spherical Gaussian errors up to a common scale. Project out the intercept. Let a be the norm of the fitted quadrature component and b the remaining norm. The allowed departure at each point from the baseline is at most the earliest-time cap C, so either norm can change by at most $\epsilon=C\|w\|_2$. The actual noise ratio must exceed or equal $(a-\epsilon)_+/(b+\epsilon)$. With two numerator dimensions and v remaining, the conservative tail is $[1+((a-\epsilon)_+/(b+\epsilon))^2]^{-v/2}$ with $v=n-3$. This avoids a Gaussian error on a positive amplitude. The test assumes a fixed template. Template selection from the same data, run correlations, feedback and selective survival can break calibration. The comparison is among detected atoms. In a balanced two-port measurement the probability of one port is $(1+\text{asymmetry})/2$. The all-launch probability requires handling losses.

**Other readings.** Interpreting Xu's fitted $8.4\pm.4$ s as a Gaussian estimate of the crossing at $0.5/e$ gives an upper crossing of 2.7402 s even with unit initial contrast. The conditional profile log likelihood advantage of an unrestricted crossing is 100.10 with power effectively one at the fitted alternative. This sensitivity depends on a fixed exponential normalization. At the six deposited spacing fits the predicted upper crossings range from 2.716 s at 3.917 μm to .00609 s at 82.708 μm, compared with 8.387 and 1.000 s. See [all rows](score.log). No error bars are supplied on that CSV. This is a transfer of the same assumptions across distances. It does not establish how the distances arose.

## 2. How much can arbitrary memory repair?

Permit any correlated history at a fixed number n of opportunities, summarized by any bounded mean $u_n\in[-1,1]$. The restriction is an **independent** Poisson count at each sharp hold and the same sequence $u_n$ throughout that scan. This includes a time-homogeneous Markov jump process with statewise bounded total intensity, by adding null contacts to reach the cap. Hidden contact number and arbitrary discrete memory can be included in the state. It excludes a continuous Hamiltonian between opportunities, a clock reading the same contacts, explicit dependence on holding times or an arbitrary setting-dependent preparation. A cap on the mean rate alone is insufficient.

The measured profile has the form

$$
y(t)=p_{m-1}(t)+\sum_{n\ge0}e^{-At}\frac{(At)^n}{n!}u_n .
$$

The polynomial is a nuisance baseline. Remove its m directions. In the same p formula take $v=n_{\rm points}-m-2$, using a frequency fixed at the nominal $Fd/h$. The prewritten tests cover 14 scans × 9 values of m × 2 weightings × 2 budgets × 2 methods = 1,008 comparisons.

1. The Charlier derivative bound $|y^{(m)}(t)|\le\sqrt{m!}(A/t)^{m/2}$ gives a uniform approximation error $2(H\sqrt{A/t_{\min}}/2)^m/\sqrt{m!}$ on a scan of half-width H. Multiply by the row-weight norm to obtain $\epsilon$.
2. For the weighted Poisson kernel column $v_n$ across the observed times and residual projector Q removing the polynomial, use $\epsilon=\sum_n\|Qv_n\|$. The unknown $u_n$ drop out by the triangle inequality. We bound the sum by discrete linear interpolation, second differences and two tail margins. See [derivations and numerical review](memory-audit.md), [full scan log](memory.log) and [independent Householder check](memcheck.log).

| Contact ceiling per second | Frozen outcome | Exploratory outcome |
|---|---|---|
| 2.589 billion | Xu 5 s adjusted p upper .000002711 U and .00000001184 W at m=6. Xu 10 s also fails both weightings | Consistent direction |
| 5.178 billion | Inconclusive after correction | A sharper bound at m=6 challenges it at Xu 5 and 10 s |

The smaller ceiling would require charging the full contact budget at B, whereas the paired model was explicitly given twice B. The higher ceiling therefore matters. After inspecting scores, the independent reviewer bounded the projection along the observed quadrature direction and the residual perturbation separately. The inequalities hold pointwise in all observations. At 32 steps per standard deviation, multiplying by 1,512 for three methods gives p bounds .0000631 U and .0000000931 W at 5 s, .0000205 U and .003366 W at 10 s. This correction **does not cover inventing a statistic after seeing data**. Retain the inconclusive frozen result. Numerical refinement is tabulated in [memcheck.log](memcheck.log). No formal floating-point enclosure is claimed.

With unknown Gaussian covariance on the retained space and principal standard deviations between s and $\kappa s$, replace the pure noise ratio q by $q/\kappa$ in the tail. For justification, the Gaussian quadratic form for exceeding q has two positive eigenvalues bounded above by $\kappa^2s^2$ and all v negative eigenvalues at most $-q^2s^2$, by restricting to the preimage of the residual space and applying minimax. The resulting 10 s W exploratory bound crosses .0125 at only $\kappa\approx1.106$. The deposited aggregates cannot certify that condition. The weighted simple sine residual sums at Xu 5 and 10 s exceed 120 and 248 on 22 residual dimensions. Unknown common scale cancels but relative error misspecification need not.

## 3. Weak interactions as a different stopping rule

For an antisymmetric neutral B pair, apply a quarter turn on each emission to the mass-basis phase. A decay competes at unit weight against a contact of weight $4x/\pi$, using $x=\Delta m_d\,\tau=0.773484\pm0.014675$ from [Belle II](https://arxiv.org/pdf/2302.12791). This fixes mean stationary unwrapped angle per lifetime. It assumes equal widths, independent sides after production, negligible CP asymmetry in mixing and faithful accepted flavor tags. It supplies a coupling specific to this sector. With contact probability p before decay, the expected phase starting at E is

$$
G_E=\frac{(1-p)[1+p(1+i)/2]}{1-ip^2},\qquad
\chi=\frac{1-|G_E|^2}{2}.
$$

[Direct summation](score.py) and [independent propagation](weakcheck.py) give .306229 versus [CLEO](https://arxiv.org/pdf/hep-ex/0005013) .198 ± .013 statistical ± .014 systematic. The Gaussian summary residual is −5.59 standard errors, conditional two-sided p $2.32\times10^{-8}$, power .99987 at smooth mixing. The smooth prediction is .18716. An independent-gap rival matching first and marginal gaps gives .31239. Negative correlation helps little here. [Weak audit](weak-audit.md) gives calibration alternatives, likelihoods and separate ARGUS and Belle II checks. The frequency came from an ordinary oscillation fit. A full alternative likelihood would require the raw detector model.

A device launched just before a mandatory silent close gives .18442. Thus the integrated fraction does not exclude every initial state. In the independent timed embedding the audit proves an asymmetry floor −.535 for arbitrary mixtures of the three initial states and any exposures. [Belle Table I](https://arxiv.org/pdf/quant-ph/0702267) has −.974 ± .080 at 6–7 ps, in tension even under the simultaneous-bin check. Its regularized unfolding may violate pointwise bounds. The next physical check must forward-model tag efficiency, resolution and backgrounds on reconstructed data. This is a separate exploratory observation, with no detector-level exclusion.
