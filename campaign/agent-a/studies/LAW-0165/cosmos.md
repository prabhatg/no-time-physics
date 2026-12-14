# What rotation does a protected angle actually predict?

**CONDITIONAL bicubic prediction.** With the single visible E₈ and the leading anomaly couplings of [the geometry audit](axion/README.md), the low-energy photon response is proportional to the QCD angle response. A shift exactly shielding color has zero leading rotation. With no compensating negative curvature, the audit bounds homogeneous rotation from a Hubble-light direction since recombination by 2.62×10⁻²² degree. An alternative energy bound in one QCD well gives 9.82×10⁻¹⁸ degree with different assumptions. Neither bound is a general bound on pseudoscalars. The geometry does not predict a light rolling photon direction or the residual vacuum density. A frozen neutral component plus a constant has $1+w=0$; residual free kinetic energy instead redshifts as $a^{-6}$.

## A deliberately separate photon-coupled rival

**CONDITIONAL design.** Test what would follow if the color constraint were absent. This is an additional effective interaction, not a new mode demonstrated on this bicubic. In a flat HT history with a fixed *effective* integration constant use a dimensionless periodic angle θ and canonical field $\phi=f\theta$ with
$$
{\cal L}=-\tfrac12 f^2(\partial\theta)^2-B(1-\cos\theta)
-\tfrac14 F^2-\tfrac14 g_{\phi\gamma} f\theta F\widetilde F .
$$
Use the [frozen choices](protocol.md) $f=\bar M_P$, $B=0.7\rho_{c0}$, $\rho_{c0}=3\bar M_P^2H_0^2$, $g_{\phi\gamma}f=-1/(274\pi)$, $\Omega_m=0.3$, $\Omega_r=0.00009$. Hold other fields fixed and neglect the background gauge torque. Start at $a_*=1/1100$ with $\theta_*=\pi/2$ and vanishing momentum. These are supplied inputs including the scale of explicit shift breaking. No optical or polarization amplitude is fitted. A constant density in the Friedmann equation is chosen once for flatness today. Original global sequestering would require a full finite history and separate treatment of that density.

**VERIFIED evolution equations.** Let $\delta=\pi/2-\theta$, $P=a^3\dot\delta/H_0$, $E=H/H_0$, and D be dark density including the constant, divided by today's critical density. Proper-time differentiation is denoted by a dot. The canonical field equation and continuity give
$$
E^2=0.3a^{-3}+0.00009a^{-4}+D,\quad
P(a)=2.1\int_{a_*}^a\frac{y^2\cos\delta(y)}{E(y)}dy,\quad
\delta(a)=\int_{a_*}^a\frac{P(y)}{y^4 E(y)}dy,\quad
D(a)=0.69991+\int_a^1\frac{P(y)^2}{y^7}dy .
$$
Thus the dimensionless elapsed four-volume $U=H_0\Delta T/V_0=\int y^2dy/E$ measures the integrated torque directly, $dP/dU=2.1\cos\delta$. The combination $D-P^2/(6a^6)-0.7(1-\sin\delta)$ is constant by differentiation. Recovering it checks the flatness prescription.

### Existence and uniqueness without assuming a numerical trajectory

**VERIFIED analytic bound.** On continuous p=P/a⁹ᐟ² take the closed sup-norm ball of radius 0.853. Given p, compute D then E, δ and the new P by the displayed integrals. $E\ge1$ and $1/E\le a^{3/2}/\sqrt{0.3}$. Hence $D-D_0\le0.853^2/3<0.25$, $|\delta|\le0.853a^3/(3\sqrt{0.3})<0.52a^3$ and $\|p_{\rm new}\|\le2.1/(4.5\sqrt{0.3})<0.853$. Every continuous expanding solution satisfies the last bound even without assuming a sign. Cosine is positive throughout, giving increasing P and δ.

**VERIFIED contraction.** For p difference of norm n the D difference is below $0.57n$ and the difference of inverse E is bounded by $0.285 n a^{3/2}/\sqrt{0.3}$. The resulting δ difference is below $0.758na^3$. As $|\sin\delta|\le0.52$, the new p difference is bounded by $0.853(0.285+0.52\times0.758)n<0.58 n$. Thus there is one fixed point. The same upper bounds yield the strict inequality for nonzero n. The mapping uses the full scalar feedback on expansion.

**VERIFIED certificate.** [roll.py](roll.py) starts with those analytic bounds and intersects enclosing intervals seven times. Each cell uses monotone endpoint bounds for P, δ, inverse E and cosine. Rational integrals of the powers $a^2,a^{-4},a^{-7}$ are exact. Square roots use integer bounds. Alternating Taylor bounds bracket sine and cosine. Intermediate rounding is outward in units of 10⁻³⁶. Even a single enclosing pass bounds the solution. [All three resolutions](roll.log) cover it. At 2,198 versus 35,168 cells the total rotation interval widths are below 0.000052° and 0.0000033° respectively. [Exact scalar checks](tests.log) cover constants and diagnostics. A separate forward shooting check with an adaptive integrator gave δ₀≈0.285559 and the same signs. The enclosure is the primary evidence.

### Results without scoring the reported angle as a calibration

**CONDITIONAL observations.** Use the homogeneous geometric-optics endpoint law $\beta(z)=g_{\phi\gamma} f[\theta_0-\theta(z)]/2$ in radians with this handedness convention. See [Nakatsuka, Namikawa and Komatsu](https://doi.org/10.1103/PhysRevD.105.123509) for the tomographic idea. Treat emission as thin screens. A real CMB likelihood requires its visibility function and transfer kernels.

| VERIFIED interval under the supplied dynamics | Lower | Upper |
|---|---:|---:|
| Excursion δ₀, radians | 0.285510 | 0.285608 |
| Present P | 0.546259 | 0.546290 |
| Four-volume U | 0.265332 | 0.265343 |
| Volume-weighted mean cosine of δ | 0.980330 | 0.980422 |
| Constant offset divided by ρc₀ | 0.147318 | 0.147401 |
| Kinetic fraction today | 0.049733 | 0.049739 |
| 1+w for angle plus constant | 0.142113 | 0.142130 |
| 1+w for angle alone | 0.180002 | 0.180045 |
| β at z=1099 in degrees | 0.0095019 | 0.0095053 |
| β at z=7 in degrees | 0.0094684 | 0.0094718 |
| β at z=1 in degrees | 0.0075972 | 0.0076018 |

**VERIFIED checks.** $1+w_{\rm DE}=P_0^2/(3D_0)$ and the field curvature today is about $0.592H_0^2$. For the stationary control θ=0 and zero momentum, flatness simply assigns D₀ to the constant and β=0. Coupling zero also removes rotation. Reversing handedness reverses the sign. The initial energy of the cosine equals B, and Hubble friction only reduces that energy. Hence this release never passes $-\pi/2$ and its excursion is at most π. The same unit photon coupling therefore gives at most 0.10456° for any time since this release. Initial kinetic energy or external forcing would change this bound.

**CONDITIONAL comparison.** [Minami and Komatsu](https://arxiv.org/pdf/2011.11254) reported +0.35°±0.14°. The rival falls about 2.43 quoted errors below their central value, missing the frozen 0.07° lower screen. The aligned near-zero result is 2.5 quoted errors below it. These are differences divided by a quoted error, not a reanalysis of their likelihood. Keeping this trajectory, a photon coefficient about 36.83 times the trial value would reproduce the central angle. This post-score number is not a prediction. [A December 2026 calibration study](https://arxiv.org/abs/2612.13768) reports +0.05°±0.12° for Planck under a different calibration and a channel discrepancy. Both our cases are within one quoted error of that result. The analyses overlap and should not be combined as independent. A direction with no photon coupling and the supplied rival are not observationally distinguished here.

**UNRESOLVED interpretation.** This comparison does not establish dark energy from the angle. The chosen amplitude, decay constant, anomaly coefficient and initial position require a microscopic origin. A constant of order 0.147 of today's critical density still enters. Flatness calibrates its value, not its naturalness. No fit to cosmic expansion, structure growth or foreground maps is claimed.
