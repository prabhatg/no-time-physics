# Can Brownian motion predict a force on a second gold mass?

[Local freeze](gravityplan.md) · [Calculation](gravity.py) · [Arb intervals and checks](gravity.log)

**Yes for the total linear response in thermal equilibrium.** For two prospective free torsion balances with a small-amplitude quality factor of 1000, the predicted movement of the second sphere after a force step on the first is **+375 nm after 88,649 s**, although the static displacement is **−1.41 nm**. Detecting the passive precursor is much harder than observing the driven deflection. With published small-amplitude damping the proposed correlation measurement falls short. Inferring Newton's constant also requires a separate identification of the force.

## Physical inputs and assumptions

[Westphal et al., measurement and supplement](https://arxiv.org/pdf/2009.09546) report a 90.7 mg test body, 183.8 mg effective mass, 3.59 mHz resonance, Q=4.9, about 2 nm/√Hz optical noise, a 150 μm conductive screen and a deliberately driven 92.1 mg source. The quoted high Q above 20,000 was at other equilibria and large amplitude. The [2026 one-milligram pendulum](https://doi.org/10.1038/s42005-026-02514-w) achieved Q=86,000 at 6.72 Hz on a different structure. Neither measured a passive pair as proposed here. [Resonating beams](https://doi.org/10.1038/s41567-022-01642-8) and [small-oscillator proposals](https://arxiv.org/abs/2008.10477) provide context. Compare [the earlier driven-source estimate](../LAW-0375/spectral.md).

Use two identical copies of the first test pendulum. The active spheres each have mass m, the calibrated effective mass per endpoint is M and the bare stiffness is $k=Mω_0^2$. Let both endpoint coordinates x be positive in the same horizontal direction along the centers. Let the two arms extend away from each other perpendicular to this direction. Use $G=6.67430×10^{-11}$ SI for a prospective signal, externally measured center gap r, calibrated optical gains, a supplied laboratory clock and T=300 K. Compensate constant forces to set the equilibrium. Retain only the mutual Newtonian Hessian of the two active rigid radial bodies. Displacements below a few μm are small compared with r. Real counterweights, fibers, housings, screens, tilt and self-gravity must enter an actual Hessian calibration. Their contributions were set to zero here. A 1 nm independent rms error per snapshot is assumed, comparable to the published white floor over an effective 0.25 Hz. This is an ideal point-sampling model. A physical filter must be measured and applied to the comparison.

## Transfer without G in the reader

The quadratic energy is $k(x_1^2+x_2^2)/2-C(x_1-x_2)^2/2$, with $C=2Gm^2/r^3$. Thus the common and relative squared frequencies are $ω_0^2$ and $aω_0^2$ for $a=1-2C/k>0$. Independent classical viscous baths have damping $γ=ω_0/Q$ and white force covariance $2Mγ k_B T δ(t-t')$. The static cross-covariance is negative. Put $s^2=k_B T/k$ and $C_{ij}(t)=\langle x_i(t)x_j(0)\rangle$. Turn on a calibrated positive force F conjugate to coordinate 1 from a stationary state. For a step lasting at least t, the classical equilibrium fluctuation–response relation gives

$$
 \delta\langle x_2(t)\rangle=\frac{F}{k_B T}\left[C_{21}(0)-C_{21}(t)\right].
$$

This prediction requires no stiffness fit if one uses observed covariances, known temperature and force. Compare [Kubo's response theory](https://doi.org/10.1143/JPSJ.12.570). Here it follows directly. Equilibrium displacements have covariance $k_B T K^{-1}$ for stiffness matrix K, and position–velocity covariance vanishes. The covariance propagated to t is the displacement block of the free propagator times that matrix. A step shifts equilibrium by $K^{-1}F e_1$, then the initial offset from the new equilibrium propagates freely. The formula probes the same conjugate channel. It cannot derive the absolute force calibration.

For the synthetic evaluator, with $u=ω_0t$, $b=1/Q$, $d_j=\sqrt{j-b^2/4}$, define
$$
 R_j=e^{-bu/2}\left[\cos(d_j u)+\frac{b}{2d_j}\sin(d_j u)\right]/j,
 \quad A=(R_1+R_a)/2,\quad L=(R_1-R_a)/2.
$$
In units of $s^2$, A is the autocovariance and L the cross-covariance. Use $V=A(0),c=L(0),H=c-L(t)$ and $F=10ks=1.9681×10^{-13}$ N. The lag chosen before scoring is $u=(\lfloor 2Q/π\rfloor+1/2)π$. A direct five-dimensional matrix exponential with the step as a constant extra coordinate reproduces H to better than $10^{-8}$, including zero response when C vanishes. Force sign is fixed by geometry. The sign change at high Q is a beating effect.

|r in mm|Equilibrium correlation|Common minus relative frequency in μHz|Displacement at 487 s for Q=4.9|At 88,649 s for Q=1000|
|---|---:|---:|---:|---:|
|2.6|−0.000669|2.399|−4.02 nm|+375 nm|
|3.4|−0.000299|1.073|−1.80 nm|+217 nm|
|5.0|−0.000094|0.337|−0.565 nm|+72 nm|

## What resolution is plausible?

All reaches here mean signal divided by its model standard deviation. They are neither experimental detections nor calibrated Gaussian false-alarm probabilities. The cost of equal-time sampling alone at 2.6 mm is about 56 million independent snapshot pairs for five noise units. Gaussian fourth moments give product variance $(V+u_m^2)^2+c^2$, with $u_m$ the normalized optical rms error. For one lag product $x_1(0)[x_2(0)-x_2(t)]/s^2$ the variance is $2(V+u_m^2)(V-A(t)+u_m^2)+H^2$.

* **Conservative blocks.** Use spacing $B=t+30/γ$. Every coordinate covariance over a gap z is bounded in magnitude by $Y e^{-γz/2}$ with $Y=V\sqrt{a/(a-b^2/4)}$. Gaussian pairing bounds the extra long-run lag-product variance by $8Y^2 e^{-30}/(1-e^{-30})$. For the driven mean in units of ten thermal displacements add $2Y e^{-15}/[100(1-e^{-15})]$ to $(V+u_m^2)/100$. Switch off at t and allow relaxation. Repeated-step mean bias is bounded by $2Ye^{-15}/(1-e^{-15})$ in the same units. At Q=1000 and 2.6 mm the lag estimate costs 59 years at this cadence, versus eight independent driven blocks or about 0.36 years. The step injects an average mechanical displacement energy $F^2V/(2k)=2.07×10^{-19}$ J in the shifted potential. The actuator, support recoil, removal work, heat and optical readout must be supplied independently.
* **Optimistic path benchmark.** For a perfectly observed mode with squared frequency j in SI units, the velocity drift derivative is −x and its diffusion variance rate is $2γk_BT/M$. Conditional information over duration D is $D/(2γj)$ in expectation, ignoring endpoint information. Fitting both mode frequencies gives a best asymptotic split variance $2γω_0^2(1+a)/D$. At 2.6 mm the ideal one-year ratios are 1.25 and 17.83 at the two Q values. This is a model-dependent information scale, not a demonstrated estimator.
* **Exploratory overlapping records.** Reuse passive samples every t/16. With A including optical variance only at zero and h a sampling offset in time, the covariance of two lag products is
$$
 W(h)=A(h)[2A(h)-A(h+t)-A(h-t)]+[L(h)-L(h+t)][L(h)-L(h-t)].
$$
Use the exact variance of N products, $[N W(0)+2\sum_{i=1}^{N-1}(N-i)W(i t/16)]/N^2$. The code bounds the truncated tail geometrically using $|W(h)|≤8Y^2 e^{-γ(h-t)}$ for h greater than t. The first implementation checked the zero-lag term against a stale 5 mm case. The corrected assertion evaluates it at 2.6 mm. At Q=1000 one year's ratios at 4, 8 and 16 sample steps per lag are 3.61, 4.39 and **4.43**. Three years at 16 gives **7.67**. At measured Q=4.9 the latter two 16-step results fall to **0.477** and **0.827**. These forecasts assume uninterrupted stationary operation, a known reference mean and stable lags. A driven comparison has additional noise. For example 16 separate driven blocks and the three-year passive record give combined signal-to-error about 5.2 under independence. This long exposure is a major obstacle. No clock drift, excess vibration or suspension aging has been simulated.

## What could defeat the inference?

1. **A static conservative impostor.** Opposite unscreened charges of about 48,784 elementary charges each exactly reproduce this inverse-square attraction, its Hessian, passive correlations and driven response at every gap. This is an alternative to the inferred force, not a claim about the screened Westphal apparatus. At one percent of the gradient, equal residual magnitudes would need to be below about 4,878 elementary charges in this unshielded example. Reverse applied bias, measure residual potentials, change density at fixed outer geometry and vary shielding. Gravitational response must follow the internal mass change after recalibrating inertia. 
2. **A moving ground.** A passive support coordinate z with energy $k_s z^2/2+h(x_1-x_2)z$ gives exactly the same reduced static term when $h^2/k_s=C$. With $k_s=1$ N/m at the closest gap, h is $7.90×10^{-6}$ N/m. The completed quadratic form is stable since a is positive. A massive support produces a frequency-dependent response and correlated noise. A sufficiently stiff, high-frequency hidden mode can copy the tested band. Monitor support motion and deliberately change its stiffness. A shield suppresses electric exchange but can transmit mechanical forces.
3. **Temperature and drive.** Multiplying all masses, stiffnesses, dimensional damping coefficients and bath temperatures by two preserves normalized dynamics and even the full displacement process while halving the response to a fixed physical force. Independent calibration defeats this degeneracy. With calibrated masses an active displacement injector can still recreate the same passive records while bypassing the force path. Use random force signs and withheld switch times, a measured actuator transfer, independent receivers, and a blocked-drive null. Check detailed balance in both directions. Common readout gain or a force on the shield can invalidate the held-out prediction.

The identical-mode and Markov assumptions, Newtonian low-frequency limit and separate stable standards are essential for these numerical costs. Motion toward the other body softens the restoring mode. Dissipation goes into the bath. Nothing here infers absolute time, distance, ℏ or G from the order. A fundamental metric producing the same records is allowed.
