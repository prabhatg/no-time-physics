# Does the gravitational count calibrate noise?

[Lock](protocol.md) · [Optical fits](score.log) · [Reanalysis](bench.py) · [Results](bench.log)

## Fix the parent before choosing its gain

LAW-0173 fixed a conditional dimensionless reduced coefficient $M^2\ell^2=1$ with $M^2=1/(8\pi G)$ in natural units. The dimensional length remained an input. LAW-0394 used $b\log D=2\pi$ per reduced area cell. Hence at D=3 the mean area per maximally entangled cut bond is $a_3=4\ell_P^2\log3$, using the ordinary $\ell_P=\sqrt{\hbar G/c^3}$. This is an entropy calibration to G, not an independent SI prediction of G. A single cut qutrit is maximally mixed. Reading a sequence of independent classical qutrit labels from it is an additional model for dynamics. A full uniform direction also needs information beyond that label.

Postulate a square cell and one independent draw per light crossing, so $\tau_3=\sqrt{a_3}/c=r t_P$, $r=\sqrt{4\log3}=2.096294$. Keep the 0418 directions n, common layer schedule and running average. The scalar increment uses m/3 and an optical axis d uses $m(n\cdot d)^2$, where m is an equiprobable ternary mark. Symmetric unit range, saturation and zero mean fix m to −1,0,1. Its variance is 2/3. For a long phase record at physical duration T the sum of squared weights scales as $T/\tau_3$ times a dimensionless filter norm. Each update is proportional to $\tau_3$. Relative to LAW-0418 the dimensionless power is consequently

$$
 A_3=(2/3)\tau_3/t_P=1.39752943.
$$

This prediction imports the crossing rule and saturated response. Replace m by gm with $0<g<1$. All labels remain distinguishable in the register, the area and state are unchanged, durations stay nonnegative and power becomes $g^2A_3$. Even a fixed local variance does not force low-frequency noise if successive draws are anticorrelated. Pairing m and −m cancels interior pairs in a constant filter at the cost of independence. Thus area entropy alone has no positive amplitude floor. The [finite checks](solver.log) include g=10⁻⁴. The reduction in power is a supplied coupling. A freely changing correlation length is another escape, with a different spatial prediction.

## Conditional observations and evidence

Use the [0418 spectral protocol and derivation](https://github.com/prabhatg/no-time-physics/blob/321ff434ed82081d24194f426637f68632e5519c/campaign/agent-a/studies/LAW-0418/data.md). Replayed [source](score.py), [Fermilab subset](holo.csv), [LVK data subset](gw.txt), [detector tensors](layout.py), [selection](extract.py) and [file hashes](sources.sha256) are unchanged. Original data are the [2016 Holometer release](https://holometer.fnal.gov/data/holo_data_PRL2016.csv) and [G2502630](https://dcc.ligo.org/LIGO-G2502630/public). Published O4a HL wave normalization is undone before fitting a synchronous tensor. Each central splitter refreshes an arm register. Passive end mirrors preserve it. Distant sites share every mark. The strain calculation assumes calibrated low-frequency response. These are the assumptions under test.

For fitted power y and noise SD s, use $s_A=\sqrt{s^2+k^2 A^2}$ and
$$
 \log[L(A)/L(0)]=\log(s/s_A)+\tfrac12[(y/s)^2-((y-A)/s_A)^2].
$$
Use k=.10 for Holometer and zero for the strain fit. Divide the predicted likelihood by its average over [0,r] for the fixed/free comparison. Recompute using uniform gain with $A=r g^2$, uniform power on [0,1] and the actual unsaturated family $A=A_3g^2$. The evidence compares restrictions on the response in each experiment separately. Equal predictions in a fixed background have equal likelihood.

|Data|A fitted ± noise SD|Upper 95%|Gain ceiling relative to saturated trit|Free power vs zero, uniform [0,r]|
|---|---:|---:|---:|---:|
|Holometer, 2,413 frequencies|.11180 ± .11523|.30800|.46946|.18590|
|O4a HL, 599 bins|−7.622×10⁻⁸ ± 1.872×10⁻⁷|2.318×10⁻⁷|.00040723|8.318×10⁻⁸|

* Holometer gives **6.28×10⁻¹¹** for saturated versus free power. The prior variants give log₁₀ ratios −10.52, −10.61 or −10.70. The fixed prediction fails even in this nearby comparison.
* The nominal O4a log₁₀ fixed/free ratio is −1.21×10¹³. This is an unreliable extreme extrapolation of weak-signal errors. The safer scale check is that predicted auto power exceeds the two representative median detector powers by factors 382 and 606. The free/zero ratio becomes .000271 for uniform gain over the broad family, or .000331 over the trit family. A free additive flat cross-power makes the attribution unidentifiable. A local responsive bath cannot retain the assumed perfect spatial sharing, as [shown here](locality.md).
* A [strontium cavity comparison](https://arxiv.org/abs/2612.00620) supplies a measured order 10⁻¹⁶ one-second instability. For a clock against many short fresh cavity trips the fractional variance is $A_3 t_P(1/5+4/9)/T$ including the sign of a locked resonance. The predicted one-second RMS is 2.20×10⁻²². At nominal mean square in 10,000 independent Gaussian observations with known SD 10⁻¹⁶ the design BF is 1 to displayed precision. No empirical joint clock likelihood is available.

One-sided size .05 nominal power rounds to one for the two optical tests at this amplitude. For 90% power against zero they need A=.34365 and 5.479×10⁻⁷ respectively, with the locked gain model. The variance test on the clock has power .05 to displayed precision. No likelihoods are multiplied. The spectrum identifies one amplitude combination per template with known calibration. In the continuum only $g^2\tau_3$ is measured. It has Fisher rank one jointly, rank zero for the derivative in g at zero, and the sign is lost. Gain, occupied fraction and unknown overlap cannot all be estimated from a single normalization. The 10% gain is an external prior. Neither a high prior penalty for a broad rival nor a tiny point prediction is an ontological advantage.
