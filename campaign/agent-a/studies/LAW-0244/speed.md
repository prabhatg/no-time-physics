# Does a line and a force determine one causal speed?

[Agent B #526](https://github.com/prabhatg/no-time-physics/pull/526) · [Spectral and Fisher checks](cone.py) · [Log](cone.log) · [Measurement resources](order/README.md)

**Yes for one identified pole with constant quadratic dispersion.** A more general theory can preserve even the complete separate static and zero-momentum responses while changing propagation. The comparison tests a shared cone under hypotheses. It cannot establish a common origin of time and distance.

## Normalize the source

In light units take a canonically time-normalized scalar with Lagrangian

    ½[(∂ₜφ)²−u²|∇φ|²−ω₀²φ²]+g φ T,      u=c_f/c>0.

In a static vacuum the point Green function is exp(−ω₀r/u)/(4πu²r), including the coefficient fixed by flux through a small sphere. At zero wavevector the pole is ω₀. With the same source on both ends, g₀=1/(√6 M), G=1/(8πM²), the extra attraction has α=(g/g₀)²/(3u²). Varying u while fixing α requires g=u g₀. Keeping g fixed instead changes α. This preferred-frame variation is a local test model. Its cosmological metric completion is unspecified.

The minimal metric theory fixes u=1 and g=g₀. For a common pole the ratio is

    (h_P ν−E_kin) λ/(ℏ c) = 2πν₀ λ/c = u.

h_P is Planck's constant. The product can be measured with cycles and a propagation reference. No measurement of ℏ is implied since it cancels. The formula needs the vacuum pole, a kinetic correction, known geometric response and negligible screening or medium shifts. Group speed of a nonrelativistic quantum is different. The candidate at the inherited fit predicts 1.31335 THz with an illustrative .657 MHz halo width. The prior [13 meV photon cut](../LAW-0243/tests.md) already exceeds its energy by 2.39 times. A sufficiently precise calorimetric or resonant line does not yet exist here.

## A counterexample and a way to close it

Take two real fields with positive inverse propagator in Euclidean variables I+H t+G x, source J=(1,1), t=−ω² after continuation, x=k² in normalized units. Set H=diag(1,1/4). One theory has G=H, the other G=diag(1/4,1). The full measured susceptibility is Jᵀ(I+Ht+Gx)⁻¹J. At x=0 both theories have identical gaps and residues. At t=0 the full functions coincide by permutation. Yet the speeds change from (1,1) to (1/2,2). At ω²=1/2 and k²=1 the readings are 14/9 and 28/15. Thus a finite-frequency response at a nonzero wavevector can identify which static range belongs to which line. This two-pole example needs an extra visible mode and permits a faster-than-light branch. Scaling both G matrices by 1/4 keeps the ambiguity with speeds at most one, though the common reference speed then becomes 1/2.

A useful positive result applies to finite positive quadratic systems. Normalize the mass matrix to I by congruence and impose 0<G≤H, i.e. all characteristic speeds at most light speed. Suppose the complete static response agrees with the unit-speed prediction from the temporal response at every x>0. Write B=I+xG, A=I+xH. Then B⁻¹−A⁻¹ is positive semidefinite by conjugation and inversion. Zero expectation in J implies (B⁻¹−A⁻¹)J=0. Thus (H−G)(I+xH)⁻¹J=0. Varying x around zero yields (H−G)HⁿJ=0 for all n. The two operators coincide on the driven subspace. Invisible modes remain unconstrained. For an exact single pole on both axes with matching scale the source is itself an eigenvector of each by positivity of the residues, without a speed cap. Partial lines and finite precision weaken both conclusions.

This is an analytical identifiability result. [Lean](History.lean) checks the two-mode algebra and a positive weighted cap. [Z3](checks.log) tests the swap and cap. The [five-gap test](order/README.md) gives a route to detecting a mixture in one restricted geometry.

## Forecast for the joint reading

For Gaussian errors on independent log line and log range estimates with information E and L, the information for log u with unknown log mass is EL/(E+L). With correlated calibration add twice their covariance to the variance of the sum. For example a common clock-unit change and inverse length-unit change can cancel. When α varies with u at fixed g, use whitened projected force derivatives v=∂logλ and w=∂α of the mean after removing gains and calibration columns. The log-speed column becomes d=v−2w/3 at unity. The mass column is −v and receives the line information, giving d·d−(d·v)²/(E+v·v).

Use the [95-run geometry and priors](force/README.md) and a **synthetic** independent line of rms fractional error 10⁻⁶, hence E=10¹². The [direct design matrix](cone.py) uses local fitted gains for the signal derivatives. The first number in each cell is information for log speed, the second its inverse square root. At u=1 these are also first-order scales for u. Large widths are warnings about weak identification.

| Design | α fixed | α free | g fixed |
|---|---:|---:|---:|
| Perfect gap, original torque | 9.70 / .321 | .125 / 2.83 | 1.80 / .746 |
| Gap and soft curvature | 8.70 / .339 | .114 / 2.96 | 1.62 / .785 |
| Gap and free curvature | 1.87 / .730 | .034 / 5.41 | .221 / 2.13 |
| 6× torque, 10× gap and curvature precision | 335 / .0547 | 4.34 / .480 | 62.2 / .127 |

These are conditional forecasts with no observed joint signal. The [GW170817 and GRB 170817A delay](https://doi.org/10.3847/2041-8213/aa920c) gave a relative propagation constraint of −3×10⁻¹⁵ to +7×10⁻¹⁶ under source timing assumptions. It concerns the detected gravitational wave and photons. Its precision does not transfer to this distinct scalar pole.
