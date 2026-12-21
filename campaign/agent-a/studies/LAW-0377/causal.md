# An elastic gap, a local clock and a switchable force

[Local plan](causalplan.md) · [Finite reader and bounds](causal.py) · [Log](causal.log) · [Earlier motion and filter challenge](../LAW-0376/joint.md)

**Conditional prediction.** Two counters reading equilibrium labels recover an equilibrium gap ratio and predict a period ratio. A separate counter tests the latter from local crossings. At the nominal setting a subsequent switch should require mean work $2.80 k_B T$. A hidden transverse coupling gives $2.44 k_B T$ with identical input records. This is a prospective physical model, with no observed switch or force data.

## Replacing the marked ladder

Use two nearby elastic devices i = reference, test. Take a neutral equilibrium signed longitudinal separation $L_i>0$ between sliders on parallel tracks. Instantaneous x can cross zero. This is a projected spacing of mean positions, not an average of absolute distances. With reduced mass m, stiffness k and an equilibrating three-state force actuator s in {−1,0,+1}, take

$$
 H_s=p^2/(2m)+k(x-L)^2/2-sFx .
$$

The relative coordinate removes center motion. Internal actuation applies opposite forces to the two sliders. Free center momentum is conserved. Elastic energy and the actuator energy belong to the same system. A bath exchanges energy and momentum in equilibration. The drive and its supports must pay for subsequent changes. The assumed constant force law has a common **energy zero as a function of x**, not merely a calibrated force gradient. Require equal label degeneracy and bare energy or independent correction. A switch with externally assigned probabilities has no such calibration power.

Assume a classical Gibbs state at inverse thermal energy β and integrate x,p. Completing the square gives the effective label energy $-sFL-s^2F^2/(2k)$. Therefore, writing $p_s$ for occupation,

$$
 A=\tfrac12\log(p_+/p_-)=\beta FL,\qquad
 B=\log(p_+p_-/p_0^2)=\beta F^2/k .
$$

Record one label at each independent preparation. A count-triggered bank of replicas would suffice. A serial experiment needs a way to mix and to latch labels without sampling preferentially at transitions. Counting changes alone weights fast states. No elapsed dwell times or spatial positions enter the estimator. A common change in β or F between *pairs* cancels from both ratios. Within the pair both quantities must be shared.

* **Length channel.** Read $D=A_t/A_r=L_t/L_r$ using the two signed occupation imbalances. No clock counts enter. A changed force on just one probe or a state energy odd in s biases this output.
* **Duration channel.** On independent copies fix s at zero, isolate and excite the oscillators with nonzero amplitude. Their periods are $P_i=2\pi\sqrt{m/k_i}$. Count reference positive crossings of its own center in the half-open gate of M test cycles starting and ending at test positive crossings. A local comparator needs only event order and device identity. Constant propagation delay changes the initial phase. With τ = $P_t/P_r$, the count is $\lfloor\phi+M\tau\rfloor-\lfloor\phi\rfloor$ up to the endpoint convention. Hence the error in count/M is at most $1/M$. Equivalently choose an open start and closed end with coincident ticks at the end included. No amplitude or gap information is used.
* **Test between channels.** Before unmasking the crossing count, predict $\tau=\sqrt{B_t/B_r}$ using only the even label combinations. The odd and even combinations share preparation noise. The duration check has independent records. Changing the test mass by a factor q leaves all single-device equilibrium label odds invariant and multiplies the period ratio by $\sqrt q$. Equal calibrated masses matter.

The devices supply their own imperfect clocks and rulers. No affine marking pitch or interval-volume clock is used. An arbitrary intensity of unmarked events, even depending on place and time, has no effect if all tagged events and their causal order are preserved. This says nothing about a density change that alters the dynamics or tag efficiency. A changed cadence of preparation is harmless only after adequate mixing. The equations still use a time parameter, a mechanical metric, a shared frame and stable clocks at the comparison site. This test concerns rest gaps, with no claim to measure a plunging marker during a wave. It avoids the old front and tone comparison by changing the apparatus. A reference whose material response tracks the test can hide simultaneous changes. A fundamental metric with these same records remains viable.

## Finite records and a later intervention

Choose $A_r=.9$, $B_r=.5$ at nominal calibration. Compare shared (force, inverse temperature) multipliers (1,1) and (.9,1.1). In each case choose $k_t/k_r$ equal to 1 or $1/1.04^2$, and $L_t/L_r$ equal to 1 or 1.05. Use 4096 test cycles and 250 million independent label preparations per arm per setting. The [log](causal.log) includes deterministic integer histograms within two events of each population expectation and all integer cycle outcomes. No random frequencies are called experimental measurements.

|Intervention|Reference crossings|Odds prediction for duration ratio, nominal bath|Gap reading, nominal bath|
|---|---:|---:|---:|
|None|4096|1.000|1.000|
|Stiffness only|4259 or 4260|1.040|1.000|
|Spacing only|4096|1.000|1.050|
|Both|4259 or 4260|1.040|1.050|

The following bound does not depend on choosing near-mean histograms. Conditional on the specified independent Gibbs preparations and complete detection, each bin is binomial. The probability that **any** of the 48 bins deviates by more than a fraction e = .002 from its nonzero mean is at most $\sum 2\exp(-Np_se^2/3)<7.285\times10^{-15}$ by a union bound. With $u=\log[(1+e)/(1-e)]$, the absolute errors on A,B are bounded by $u/2,2u$ respectively. Substituting adverse endpoints in each ratio gives less than .46% gap error and 1.82% predicted period error across all eight settings. Flags at 1.025 and 1.02 identify all changes throughout this guard. Direct cycle counting errs by at most .02442% for these ratios. The assertion covers one complete set of eight trials at that budget. Missing, undefined or unresolved records count as failures. There is no allowance for unmodelled drift or lost tags. At 100000 labels per arm per setting the same bound exceeds one and gives no guarantee.

After recording the predictions, prepare the conditional + ensemble independently and reverse the force suddenly while preserving x,p. Compare an independent energy meter with the forecast. For the specified work done on the device,

$$
 W=H_- - H_+=2Fx,\qquad
 \beta\langle W\rangle=2(A+B),\qquad
 \operatorname{Var}(\beta W)=4B .
$$

A rapid isolated switch supplies this energy through the work reservoir. Re-equilibration dissipates the mean excess $2B/\beta$ above the equilibrium free-energy difference $2A/\beta$. This uses a fast parameter change without an impulsive kick. Integrating an independently calibrated source power is one possible measurement. Merely computing work from a presumed force law on a measured coordinate would not test that law independently. The preparation and cost of resetting the meter and actuator are additional. The passive prediction error on the mean is bounded by .02001 in thermal units in the guard.

## Two exact rivals

1. **Hidden direction.** In two dimensions use isotropic stiffness, a common spectator in the nominal model, and neutral separation $(L/c,0)$ in the rival. Let the force for ± have direction $(\pm c,\sqrt{1-c^2})$ instead of $(\pm1,0)$. Keep the neutral force zero. Its norm and the dot product with the center are unchanged for every label, at any β. Thus the odds and neutral cycle counts match exactly. During a reversal only the first component changes. The rival predicts $\beta\langle W\rangle=2(A+c^2B)$ and variance $4c^2B$. At c = .8 the nominal reference prediction falls from 2.80 to 2.44 and the minimum mean difference among the eight tests is .32076. This is an extra physical degree of freedom with a compensating gap change. **Exploratory exposure.** For 50000 independent active trials, Gaussian sample-mean error above .05 has probability below $6.21\times10^{-13}$ per case for either model, since $4B<2.17$. Additional meter and switch errors need independent control. A transverse force sensor can also expose this rival.
2. **Actuator zero.** Translate the test equilibrium by δ and use coupling $-sF(x-\delta)$. Translation $x\mapsto x+\delta$ preserves every label probability, cycle and measured work, including responses to repeated switches with this source. This costs a change in the relative label energy proportional to F. A second sensor referencing a different mechanical origin or independent label-energy calibration at coincidence is required. Width cannot be deduced from these counts alone in this enlarged class.

## Apparatus scale and precedents

An illustrative micro-mechanical design at 300 K with k = $10^{-5}$ N/m and m = $10^{-15}$ kg would need a ±0.144 pN actuator, reference gap 25.90 nm, thermal rms 20.35 nm, and a work resolution suitable for a mean around $1.16\times10^{-20}$ J. Period 62.8 µs. Separate tracks allow overlap in projection. The two stiff, underdamped copies used for crossing counts need stable thresholds and negligible phase errors through 4096 cycles. At an assumed 1000 independent pairs per second the equilibrium labels alone take about 23.15 days. Real equilibrium switching rates, transverse alignment, detector loading, offsets and heat budgets have not been established. These numbers are design requirements.

[0058](../LAW-0058/README.md) used calibrated clocks, [0074](../LAW-0074/README.md) tested strict locality of spring response, [0169](../LAW-0169/README.md) and [0319](../LAW-0319/README.md) distinguish count estimators and supplied structure. Unlike spacelike order reconstruction in [Rideout and Wallden](https://arxiv.org/abs/0810.1768), the signed distance here comes from labelled matter in thermal equilibrium. [Douarche et al.](https://arxiv.org/abs/cond-mat/0504465) experimentally studied oscillator work fluctuations and [Manosas et al.](https://arxiv.org/abs/0902.3634) investigated dissipation in force spectroscopy. The equilibrium identities and counting rule use standard physics. No such study is being cited as a realization of this three-state device.
