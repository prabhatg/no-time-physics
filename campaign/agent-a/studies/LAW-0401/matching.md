# A conditional mass prediction to test in LAW-0402

**Median 177.9 GeV, central prior-predictive 95% interval 170.1–186.0 GeV.** Conditional on the common-dressing interacting branch, the specified calibration and the uncertainty distribution below. The actual [gravity calculation](pt.md) supplies **no physical interval**. The two facts have to travel together.

[Timestamped freeze](https://github.com/prabhatg/no-time-physics/commit/2d13017cbbadd7d19e16be649b2e13e0c13f1bcd) · [Inputs](freeze.md) · [Integration](path.cpp) · [Joint draws](predict.py) · [Outputs](predict.log) · [Separate integrator](cross.py)

This is a retrodiction challenge. The public result was visible in the earlier planning search. We have neither used that measurement to calibrate this chain nor calculated its residual, likelihood or model ranking here. The following transfer and prior are locked for the next study. The observed mass may not be substituted into any running equation.

## Matching prescription

1. At fixed reference 173 GeV take $g_Y=.3580\pm.0005$, $g_2=.64779\pm.0010$. These are the [paper's](https://arxiv.org/pdf/1803.04027) conventional anchors with **assigned** allowances, not independent precision electroweak fits. Use $\alpha_s^{(5)}(91.1876)=.1180\pm.0009$ from [PDG Eq. 9.25](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-qcd.pdf), and $\bar m_b(\bar m_b)=4.183\pm.007/1.645$ GeV from the [PDG 90% evaluation](https://pdg.lbl.gov/2025/listings/rpp2025-list-b-quark.pdf). The bottom listing is an input, not another test. Treat MZ and v=246.22 GeV as fixed reference conventions. An αs world average can contain collider information. Do not claim full independence from all top-related processes.
2. Run αs down to the sampled bottom mass and both up to 173 GeV at three loops with five flavors. In $a=\alpha_s/(4\pi)$ and $\ln\mu^2$ use $a'=-a^2(b_0+b_1a+b_2a^2)$ and $(\ln m)'=-a(4+\gamma_1 a+\gamma_2 a^2)$. The coefficients in path.cpp follow [RunDec](https://arxiv.org/abs/hep-ph/0004189). Central $m_b(173)=2.72211$ GeV, $y_b=\sqrt2 m_b/v=.01563497$. Switch to six flavors at the fixed reference with continuous αs, then apply .2% log matching uncertainty to g₃ and 1% to the bottom Yukawa. These allowances include omitted decoupling and electroweak details by assumption. Quoted numbers should not be read as a precision SM fit.
3. Take $K=10^{19}$ GeV centrally, log-uniform on $[10^{18},10^{20}]$. Run one-loop gauge couplings up to K. Put $X_*^{-1}=g_Y(173)^{-2}-2 h b_Y\ln(K/173)$ and $f_g=h b_Y X_*$. Hypercharge is frozen above K. For i=2,3 at $t=\ln(k/K)>0$, use $g_i^2=E/[g_i(K)^{-2}-h b_i(1-E)/f_g]$ with $E=e^{-2f_g t}$. This solves both sides of the sharp transition in the model.
4. Use $B_*>0$ as shooting coordinate and $D=(f_t-f_b)/h$. At each step $T_*=B_*+(X_*+D)/3$, $f_b=h(6B_*+X_*/12+D/2)$. Initialize log Yukawas from these limiting values 1,400 natural log units above K, integrate through the non-Abelian trajectory, turn gravity off at K, then evolve to 173. Multiply trial B by the squared observed-to-calculated bottom ratio until log mismatch <10⁻¹⁰. A smaller response of the top to a change in bottom is a result, not a reason to discard this calibration. The five-coupling model runs only to the weak reference. It excludes a scalar-potential stability gate and new intermediate particles.
5. Convert the predicted $y_t$ to $\bar m_t(173)=v y_t/\sqrt2$ with 1% Gaussian log electroweak matching allowance. Use the same sampled strong coupling for six-flavor three-loop QCD and solve $\mu=\bar m_t(\mu)$. At this scale use the [three-loop terms](https://arxiv.org/pdf/1502.01030#page=3) of the MS-to-pole formula with five light flavors treated as massless. In $\alpha_s/\pi$ the coefficients are 4/3, 8.23655 and 73.63725 at the retained rounding. Add an independent .30 GeV Gaussian remainder for higher orders and the pole ambiguity. This models theoretical uncertainty without eliminating the infrared ambiguity of a pole definition.
6. Finally multiply by $\exp(\epsilon)$ with $\epsilon\sim N(0,.02^2)$ for missing running terms. There is no calibrated probability law for omitted gravity operators. This is a conditional uncertainty model with explicitly exposed assumptions. The wrong-sign gravity branch is a structural failure and cannot be encoded as further measurement noise.

The central path gives $g_3=1.162874$, $f_g=.0096975461$, $f_y=.00011865949$, $B_*=1.04416\times10^{-5}$, $y_t(K)=.434356$, $y_t(173)=.963115$. Starting with 168.0565 GeV at the running mass's own scale, the conversion adds 7.7030, 1.6358 and .5027 GeV to reach 177.8981. The earlier [replication](critical.log) uses the EH values of g₃ and f_y instead of this bottom-mass calibration.

## Joint uncertainty and failure tests

The measure is conditional on calibration observations. We sample their compressed Gaussian errors with flat local calibration-coordinate priors, rather than assign independent broad priors to two gravity coefficients and fit them again. Their induced correlation is **.999994**. Treating them independently would often cross the unphysical branch edge. The common-model excess $f_y-f_g/82$ has a central 95% range [3.756,4.188] × 10⁻⁷. Under the split prior use the shifted edge instead. For forecasts this is the pushforward of a calibration distribution. It supplies no evidence that quantum gravity naturally selects those coefficients.

Use 8,192 scrambled Sobol points, seed 401, independent coordinates except for shared propagation of the same draw. For the constant rival use $\Delta f=f_t-f_b$ uniform on [−.0002,.0002], with $f_b$ recalibrated and no separate sign restriction on external f's. Real positive Yukawas and $f_g>0$ required. No discarded paths in the two ensembles. Four or fewer shooting steps each. No trimming of tails.

|Forecast or sensitivity|Median GeV|Central 95% GeV|
|---|---:|---:|
|Common, primary|177.89|170.09–186.00|
|Split, one extra parameter|177.79|168.71–187.27|
|Fixed K|177.89|170.22–185.84|
|αs and bottom input correlation ±.5|177.89|170.09–186.00|
|Omit extra running error|177.91|174.09–181.83|
|1% extra|177.93|172.74–183.10|
|5% extra|177.88|160.95–196.82|

The paired split shift runs from −4.29 to +3.55 GeV at the 2.5 and 97.5 percentiles. Its derivative near the origin is about 2.04 GeV per .0001 of differential dressing. The primary spread is dominated by the assumed running discrepancy. The uncertainty of the running mass **before** adding the final discrepancy is smaller, and cannot be used as an alternative precision claim.

**Numerical checks.** A second scramble shifts the primary endpoints by at most .031 GeV. Doubling the step counts and extending the UV integration to 1,800 log units changes the first 256 split forecasts by less than 10⁻⁵ GeV. The [cross-check](cross.log) evolves all five couplings simultaneously with DOP853, Brent shooting and an alternative QCD normalization. It gives 177.898066 GeV. It shares the equations and inputs. These are convergence tests, not rigorous bounds on the flow or on all possible roots.

**Higher-order stress.** Add only pure QCD two-loop terms below K, $-26 h^2 g_3^5$ in the gauge flow and $-108 h^2 g_3^4 y_i$ in both Yukawa flows (six-flavor QCD mass anomalous dimension). Recalibrate the bottom. The central result becomes 183.50 GeV. This 5.60 GeV shift exceeds the one-sigma truncation allowance and lies outside the no-extra-error interval. It remains inside the primary interval. The control is incomplete. Electroweak, mixed and Yukawa terms, consistent high-scale running and gravity matching could move it either way. Preserve the frozen widths and flag the risk of underestimated uncertainty. No sharper gravity prediction is claimed.
