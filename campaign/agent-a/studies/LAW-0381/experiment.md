# What could be measured?

[Calculations](controls.py) · [Outputs](controls.log). Experiments proposed here are synthetic. Published summaries are used for scale, with no claimed new observations.

## Clock test of the two threshold responses

Suppose both log masses move by the same small σ while U, C, light masses, electroweak breaking and all light threshold corrections stay fixed. This adds a scalar coupling hypothesis to the gauge fit. With flat trace and one-loop running, $\delta K_i=-\Delta b_i\,\sigma/(8\pi^2)$. The photon has $1/e^2=5K_1/3+K_2$. With $\alpha=e^2/(4\pi)$ and $m_p$ proportional to the three-flavor strong scale, integrate the infrared coefficient 9 at fixed charm, bottom and top thresholds. Then
$$\delta\ln\alpha=2\alpha\sigma/(3\pi),\quad
\delta\ln\mu=2\sigma/9,\qquad
\delta\ln\mu-\pi\,\delta\ln\alpha/(3\alpha)=0,\quad\mu=m_p/m_e.$$
For fixed $G,\hbar,c$, the fractional change of $Gm_p^2/(\hbar c)$ is twice the second reading. This connects the strong scale to a possible clock observation, with no calculation of static $m_p/U$. [B #804](https://github.com/prabhatg/no-time-physics/pull/804) agrees the relevant one-loop logarithmic sensitivity of proton gravity to αs(U) is about 74 with heavy masses fixed, compared to [69.82 at two loops](../LAW-0380/running.md). Six-flavor evolution alone overstates it.

**Protocol.** Compare co-located Yb⁺ E3/E2 and optical to microwave or molecular transitions. Use independently characterized sensitivity vectors, a redundant third ratio, common optical transfers and explicit gravitational height corrections. Estimate correlated slopes or two quadratures at a preregistered modulation frequency. Test for common response first. Then test whether the slope normal to (1,143.50) is zero, propagating the covariance of simultaneous data. For an actual experiment report the nuclear magnetic moment, electronic and molecular structure assumptions, environmental correlations, dead time and blind frequency trials. Vary reference species and labs. A null pair of slopes leaves zero coupling possible. An independently detected common modulation with an incompatible ratio would falsify this particular displacement model.

[Lange et al.](https://doi.org/10.1103/PhysRevLett.126.011102) report marginal drifts 1.0±1.1 and −8±36 in $10^{-18}$/year. Applying the benchmark gives residual −151.5 with possible standard deviation 121.85–193.85 in the same units over all covariances. This is inconclusive. The second drift alone maps to $\dot\sigma=(-36\pm162)\,10^{-18}$/year. See also [2026 clock comparisons](https://www.nist.gov/publications/optical-clock-frequency-ratios-uncertainty-32-10-18) for between-run systematics. Frequency precision alone is not drift precision. The strategy of correlating α and μ is established [prior work](https://doi.org/10.1209/epl/i2006-10393-0).

A moving profile adds $CT_i\delta f(x_i)$ to the relevant high K, including $2CT_i x_i f'(x_i)\sigma$ for moving masses at fixed shape. Changing only an integral moment need not change any sampled value. Independent W and G displacements, changing C, an electron shift or a local kinetic coefficient destroy the fixed ratio. Proton sigma terms, light quark response and nuclear binding have been held out. A clock signal would test the joint response, not uniquely identify the heavy particles.

## Independent force control

Use the [0380 scaled source geometry and pulse conventions](../LAW-0380/instrument.md). For scale s=1,2,4, choose R=.2s m and T=.1s seconds where s is a dimensionless multiplier. Interrogate opposite ±.08 m/s streams with a closed split, mirror and recombination sequence at 0,T,2T. Keep $b=\hbar kT/(2mR)=.003$, $k=1.61\,10^7$ rad/m and the source at 100 kg. Normalize by $\Phi_*=.02685443775$ radians. Assume weak fields, matched wavefronts and small unwrapped phases. The control integrates the exterior potential difference over triangular arm separation, first order in the source. It inherits the pulse, finite light mode, momentum and detuning limitations of 0380. Record preparation, velocities, loss, both output ports, optics and source reversals for every setting.

For each velocity, inverse square plus a linear tide gives $P_s=A+B s^3$. Estimate complex fringes per prepared label and average with the same fixed weights at every scale before taking the angle. A deterministic common additive tide factors out. Compare $|8P_1-9P_2+P_4|/(7\Phi_*)$. Swap accepted fractions .505/.495 to .495/.505 at the middle scale. Equal total acceptance and fringe modulus can hide this swap. Assume positive acceptance and no port or phase bias within each label.

|Exterior Yukawa injection, range .2 m|Raw contrast|Correct labels|1% symmetric tag errors|
|---|---:|---:|---:|
|0|.00206709|0|.00008186|
|.005|.00373694|.00166198|.00174416|
|.00001|.00207043|.00000332|.00008519|

At 50% misclassification all improvement disappears. A calibrated confusion matrix could be inverted away from 50% at a statistical cost. For a continuous cloud, test convergence under finer velocity bins and audit conditional acceptance, including distributions within bins. The small signal needs an independently bounded systematic below about $3\,10^{-6}$ in this normalization. Pulse support, unwinding, quadratic tides and beam geometry can mimic it. Differential parity with shared finite light modes survives in the earlier calculation. Independent number records suppress the fringe. No change in quantum measurement dynamics is inferred, and no Yukawa amplitude is predicted by the gauge fit.

## Distinct time and distance trials

In a flat 1+1 causal preparation use disjoint sets of marks on a localized worldline, a prompt echo path with outbound and return speed c, and a separate reference interval. For uniform rate r the expected counts are $rT,2rR/c,rT_0$. Choose $T=T_0=2R/c$ for the baseline and $rT_0=10^5$. Duration comes from the first/reference ratio. Distance in units $cT_0/2$ comes from the echo/reference ratio. Order requires send before return. It gives neither the marker law nor a guarantee that the scatterer reverses promptly.

Vary duration by +4% alone, distance by +5% alone and then both. The mean triples are (104000,100000,100000), (100000,105000,100000) and (104000,105000,100000). With ±.4% errors per count, the baseline ratios lie in [.99203,1.00804], duration intervention in [1.03171,1.04836], distance intervention in [1.04163,1.05844]. Both separate from baseline and meet 1% relative precision conditionally. They need not separate from one another without channel labels. Independent Poisson counts give a baseline ratio standard deviation around .447% by linearization, with no deterministic error bound.

A 4% rate drift only on the duration sample copies the first change. A return speed $c/1.1$ or a turnaround delay of $.1R/c$ copies the second. Interleave references, compare both directions and change the reflector. Silent missed records and shared dead time need independent controls. Uniform rescaling of T and R with inverse rescaling of r leaves the statistics unchanged. Both readers use records given background preparation. Neither establishes metric-free dynamics. A fundamental metric with identical record statistics survives in every sector.
