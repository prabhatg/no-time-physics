# Test against measured orbital decay

[Fixed projection](gate.md) · [Input values and evaluator](data.py) · [Results](data.log)

**Reject the sole scalar channel on the stated orbits.** Energy conservation alone permits a channel radiating far too little. The leading uniform phase response also cancels for any redistribution of conserved charge. To predict gravity one must follow the first surviving multipoles.

## From static attraction to outgoing energy

Work in the long-wave rest frame with a conserved density $\rho=\sum m_A\delta^3(x-x_A)$, no velocity-dependent charge and no other radiative mode. Supply test masses and their kinetic terms, and take the field and interaction Lagrangian density

$$
\mathcal L=\frac{\dot u^2/c^2-|\nabla u|^2}{8\pi G}+\rho u .
$$

This projection assumes sources and detectors share the coupling. The static solution has $u=Gm/r$ and acceleration $+\nabla u$ toward the mass. Subtract self-energies. A passive scalar has positive field energy and outward flux $-\dot u\nabla u/(4\pi G)$, with source term $\rho\dot u$. Adding mechanical energy and $-\int \rho u$ cancels the work by continuity. The isolated continuum action has translation symmetry. This does not supply Lorentz-invariant matter dynamics on the growing network.

At large radius $R$, expand the retarded field with line of sight $n$,

$$
u=\frac{G}{R}\left[M+\frac{n\cdot\dot D}{c}+\frac{n_i n_j\ddot I_{ij}}{2c^2}+\cdots\right],
\qquad I_{ij}=\mu x_i x_j .
$$

Here $D$ is the mass dipole in an inertial center-of-mass frame. The monopole and dipole do not radiate at this order. With $T=I^{(3)}$, the spherical average of four unit vectors is the sum of three delta pairings divided by 15. Thus

$$
P_s=\frac{G}{60c^5}\left[2\|T\|^2+(\mathrm{tr}\,T)^2\right]
=\frac{G}{c^5}\left[\frac{\|T_{\rm STF}\|^2}{30}+\frac{(\mathrm{tr}\,T)^2}{36}\right].
$$

The GR quadrupole coefficient for the symmetric trace-free part is $1/5$. On a Kepler ellipse $\mathrm{tr}\,T=-2\mu GM\dot r/r^2$. The mean of $\dot r^2/r^4$ is $GM e^2(1+e^2/4)/(2a_{\rm orb}^5(1-e^2)^{7/2})$ by true-anomaly integration. Divide by the [Peters–Mathews](https://doi.org/10.1103/PhysRev.131.435) mean flux to obtain

$$
R_s(e)=\frac16+\frac{5e^2(1+e^2/4)}{576(1+73e^2/24+37e^4/96)}<0.171 .
$$

A separate Cartesian evaluator differentiates the Kepler second moment with the acceleration and jerk, weights by $1-e\cos E$ in eccentric anomaly and checks 512 and 4,096 nodes for both binaries, zero and 0.9. All differences below $10^{-11}$. Lean checks the trace algebra and bound given this formula. Positive independent copies with the same speed, density and fixed total Newtonian strength give only a convex average of the same ratio. No number of such copies repairs the loss.

|System and source|e|Published corrected decay / GR|Prediction|Residual / quoted SD|ln BF vs GR|
|---|---:|---:|---:|---:|---:|
|[J0737−3039A/B](https://doi.org/10.1103/PhysRevX.11.041050)|0.087777023|0.999963 ± 0.000063|0.16673214|−13,226|−87,462,039|
|[B1913+16](https://arxiv.org/abs/1606.02744)|0.617133|0.9983 ± 0.0016|0.16830183|−519|−134,550|

These are retrospective Gaussian summary comparisons with point priors, $\ln B=[(y-1)^2-(y-R_s)^2]/(2\sigma^2)$. Their enormous magnitudes illustrate the scale mismatch only. The conversion keeps the inferred masses, conservative binding derivative, timing propagation, kinematic corrections and orbit fixed. The predicted leading flux ratio is used against the reported baseline. Even inflating errors 100-fold leaves both beyond the locked five-error cut. No combined likelihood or raw arrival-time fit. A relativistic completion could change monopole emission at the same order via charge, binding or internal structure. See [Garrett](https://arxiv.org/abs/1102.5332) for a distinct scalar theory and [Sampson et al.](https://arxiv.org/abs/1407.7038) for scalarization. The failure concerns the locked source and sole-channel approximation.

**Exploratory escape.** Allow a tensor share $1-f$ and replace fraction $f$ of Newton's strength by this scalar. Linear independent radiation predicts $y=1-f(1-R_s)$ at fixed binding. The nominal upper endpoints $(1-y+1.645\sigma)/(1-R_s)$ are 0.000169 and 0.00521 using an unconstrained one-sided Gaussian interval. Fisher information is $1.75\times10^8$ and $2.70\times10^5$. No independent value of $f$ is derived. Compare a common fractional deficit in circular systems with the zero circular residual from [LAW-0439's volume hypothesis](../LAW-0439/timing.md). Its extra compactness factor was selected after the area failure. Nothing here derives it. Preserve the earlier extreme-mass-ratio forecast for future injection tests, subject to relativistic modeling and [scalar-charge degeneracy](https://arxiv.org/abs/2106.11325).

## Conditional grain test

Assume one maximally mixed trit per face and saturated area entropy as motivated by LAW-0419. Then $a^2=4\ln(3)G\hbar/c^3$. With $\ell_P=1.616255\times10^{-35}$ m this gives $a=3.38815\times10^{-35}$ m and the **chosen** $h=a/(c\sqrt6)=4.614\times10^{-44}$ s. No dynamics fixes the entropy equality or even trits. Replacing the alphabet or occupancy changes the grain. These figures are scales, with inherited uncertainty in G. They earn no derived-constant credit.

For $s=r/a$, unit direction $n$ and $C_4=\sum n_i^4$, the dimensionless potential at large separation obeys

$$
4\pi sK=1+\frac{5C_4-3}{8s^2}+O(s^{-4}).
$$

Expand the symbol to $k^2-\sum k_i^4/12$. The first inverse correction is $\sum k_i^4/(12k^4)$, whose transform off the origin follows by applying $\sum\partial_i^4/12$ to $-s/(8\pi)$. See [Uchiyama](https://doi.org/10.1112/S0024611598000458) for Green asymptotics. Radial force has three times the relative correction. The potential coefficient approaches +0.25 on axis and −0.0625 on a face diagonal. [Numerical checks](growth.log) at 128 give +0.250044 and −0.062489. The Bessel integral uses $t=u^{-2}-1$, scaled Bessel functions and the leading asymptotic for $2t>5\times10^8$. This is a numerical check, without a certified truncation bound.

For waves, $4\sin^2(\omega h/2)=(ch/a)^2 L(ka)$. At fixed direction the longitudinal group speed is

$$
v_g/c=1-(C_4-1/6)(ka)^2/8+O((ka)^4).
$$

The phase correction is one third as large. Matching $1-v_g/c=3(E/E_2)^2/2$ assumes $E=\hbar\omega$ and gives $E_2\ge2.21\times10^{19}$ GeV with the strongest effect on axis. This conditional transfer assumes common massless propagation and no lower-order Lorentz-breaking operators generated by interactions.

|Reading|Scale of proposed correction|What can be inferred|
|---|---|---|
|[Lee et al. torsion balance](https://arxiv.org/abs/2002.11761)|Axis point-force fraction $3.18\times10^{-61}$ at 52 μm|A Yukawa contour cannot price an anisotropic extended-body torque. Need the source mask, orientation, harmonics and covariance.|
|[GRB 090510](https://arxiv.org/abs/1305.3463), [LHAASO](https://arxiv.org/abs/2402.06009), [Xi & Shu](https://arxiv.org/abs/2508.00656)|Relative to quadratic lower limits $1.3\times10^{11},\,6\times10^{-8}E_P,\,10^{13}$ GeV, coefficient fractions $3.46\times10^{-17},1.10\times10^{-15},2.05\times10^{-13}$|Subluminal comparison only. The last two share a burst. Need intrinsic emission lags, energy response, orientation and propagation history.|
|[Optical clock comparison](https://arxiv.org/abs/1809.10742) and Hughes–Drever type tests|At 1 μm optical phase-speed contrast axis to body diagonal $1.26\times10^{-57}$|No electron or nuclear anisotropy Hamiltonian supplied. Clock orientation limits do not measure this coefficient directly.|
|[GW170817 and GRB 170817A](https://arxiv.org/abs/1710.05834)|At 100 Hz axis group shift $5.25\times10^{-82}$ if a tensor inherits the stencil|Published relative speed window about −3 to +7 parts in $10^{15}$. Need photon propagation and launch latency. The locked scalar has no tensor prediction.|

No experimental Bayes factors follow from these limits alone. For a sensitivity illustration only, center a fictitious Gaussian at zero with 95% upper endpoint equal to the quoted dispersion coefficient limit. Write $u=(E_{\rm limit}/E_2)^2$. The log likelihood ratio vs zero is $-(1.645u)^2/2$ and Fisher information for $\log a$ is $4(1.645u)^2$. Even the largest proxy gives $-5.67\times10^{-26}$ and $4.54\times10^{-25}$. A one-sided 1% test needs $4.653$ SD for 99% power versus the proxy signal of $3.37\times10^{-13}$ SD. No credible tabletop sensitivity to this grain follows.
