# Two measurements of the pitch

[Evaluator](observables.py) · [Numerical results](observables.log)

## The off-axis test

The old static Green expansion is from [LAW-0295](../LAW-0295/records.md). The wave in that comparison was a Euclidean-transfer photon. Here the physical tensor uses explicit time layers. Let $\mathbf n$ be the direction of separation or wave vector, $C=\sum n_i^4$ and $t_i=n_i^3-C n_i$. With $c=1$, for n layers per pitch and small $ak$,

$$
\Phi=-\frac{GM}{r}\left[1+\frac{5C-3}{8}\frac{a^2}{r^2}+\cdots\right],
\qquad
\omega=k\left[1-\frac{C-1/n^2}{24}a^2 k^2+\cdots\right].
$$

The static correction follows by transforming $a^2\sum k_i^4/(12 k^4)$ away from contact. The degree-four spatial spline gives isotropic second moments $5a^2/12$ in each axis regardless of subcell position, so its leading smoothing term is contact. Additional source anisotropy would have to be calibrated. In the minimal clock the axis and body-diagonal ratios of potential coefficient to radial group slowing coefficient are $8/3$ and −16. At arbitrary n the coefficient difference $K-5D=(5/n^2-3)/8$ gives an intercept test, where $K=(5C-3)/8$ and $D=(C-1/n^2)/8$.

Differentiate the translated interaction energy for acceleration $\mathbf g$, and measure the packet velocity by $\nabla_{\mathbf k}\omega$. For the components perpendicular to the shared direction,

$$
\frac{\mathbf g_\perp}{GM/r^2}=\frac52(a/r)^2\mathbf t+\cdots,\qquad
\frac{\mathbf v_{g\perp}}c=-\frac16(ak)^2\mathbf t+\cdots .
$$

Thus the leading terms satisfy $(kr)^2\mathbf g_\perp/(GM/r^2)=-15\mathbf v_{g\perp}/c$. At 22.5 degrees in a coordinate plane $t_\theta=-1/4$. The signed coefficients are −5/8 and +1/24. The ratio removes a and the isotropic time correction. It cannot determine n on its own. Axis and body diagonal are nulls.

**An adversarial change of instrument.** If force instead means a centered site difference, add $a^2\partial_i^3(1/r)/6$ to the unit potential derivative. Since $r^4\partial_i^3(1/r)=9n_i-15n_i^3$, the entire leading transverse term cancels. This is a different measured force despite identical fields. A work-conjugate detector must be specified.

I integrated the infinite-lattice Green function $\int_0^\infty dt\,\prod_i e^{-2t}I_{|j_i|}(2t)$ with independent degree-four source and detector weights. Differentiating the detector spline and separately differencing displaced potentials gives the following. Use $R=r/a$, $ka=2/R$. The force columns are normalized by $GM/r^2$ and multiplied by $R^2$.

|R|Work derivative|Centered difference|Work to walk-off ratio|
|---:|---:|---:|---:|
|8|−0.56970|0.06289|−13.662|
|16|−0.61174|0.01574|−14.679|
|32|−0.62177|0.00392|−14.922|
|64|−0.62421|0.00098|−14.981|

The wave derivative used here is the exact infinite-grid group velocity. The checks use asymptotic agreement, not interval-certified quadrature or a simulated detector.

## What existing experiments test

No detector scale or orientation fixes the free pitch. The following comparisons condition on the leading flat response and its specified matter readout. No combined likelihood is justified.

**Anisotropic short-range gravity.** The potential has exactly the leading noncontact angular shape of [Shao et al., Eqs. 1–2 and Table II](https://arxiv.org/pdf/1607.06095#page=3) for

$$
(k_{\rm eff})_{JKLM}=\frac{a^2}{12}\sum_{i=1}^3 e_{Ji}e_{Ki}e_{Li}e_{Mi}
$$

up to the unobservable isotropic contact convention. Here e gives the cubic triad in the Sun-centered frame. Inserting the tensor into the angular contraction gives $(3\cdot3/2-9+15C/2)a^2/12$. This is a matching of the nonrelativistic potential only. It does not identify a covariant effective theory.

Choose XYZZ since a pure isotropic contact cannot change it. The simultaneous fit gives $(−1.0\pm1.0)\times10^{-9}$ m² at **two** standard deviations. For rows $(1/2,-1/2,1/\sqrt2)$, $(1/2,-1/2,-1/\sqrt2)$ and $(1/\sqrt2,1/\sqrt2,0)$ the prediction is $+a^2/48$. A rotation of one transverse axis into the opposite sense with a compensating second sign flip gives the negative. Alignment gives zero. Use the single marginal Gaussian as a proxy, not an independent product of 14 reported errors. With pitch uniform on 0–10 μm, equal prior odds, and gravity with zero correction as reference,

|Orientation|ln LR at 10 μm|Bayes factor integrated over pitch|
|---|---:|---:|
|Positive|−0.00834|0.99723|
|Negative|+0.00832|1.00278|
|Aligned|0|1|
|Uniform rotations|Marginalized|1.00000079|

The sampled Haar integral uses 65,536 antithetic orientation pairs, seed 461, and 24 pitch nodes. Sampling SE about $4.1\times10^{-9}$ does not measure physical uncertainty. Fisher information for $a^2$ in μm² is $1.7361\times10^{-9}$ μm⁻⁴ in either tilted case. The prior is a small-pitch sensitivity window, not an upper limit. The present summary cannot resolve it. A stronger analysis needs the full force kernels, gaps, joint covariance and lattice rest frame. [Recent torsion-balance design work](https://arxiv.org/abs/2610.06982) motivates independent azimuth and registration controls. A [Yukawa exclusion](https://arxiv.org/abs/2002.11761) is not the likelihood for this angular interaction.

**GW170817.** Take the [reported delay](https://arxiv.org/abs/1710.05834) $1.74\pm0.05$ s and the [0443](../LAW-0443/README.md) benchmark distance 40.7 Mpc. Give photons the reference cone. For an axis wave at 10 μm pitch, $(c-v_g)/c=3(ak)^2/32$ gives extra travel time 0.173 μs at 100 Hz and 17.25 μs at 1 kHz. With intrinsic gamma lag uniform over [0,10] s integrate the Gaussian at measured delay plus extra travel time. At both frequencies the likelihood ratio to zero correction is one to numerical precision. The high edge of that prior corresponds to pitches 6.92 cm or 6.92 mm respectively. These are illustrative monochromatic scales. The observed timing is broadband. Emission and waveform inference are needed for a real limit.

**Lunar laser ranging.** For a circular orbit in a cubic plane, $\Phi=-GM/r[1+(3+5\cos4\theta)a^2/(32r^2)]$. Linearize about radius R. With radial and along-track displacements $a^2/R$ times $X\cos4\theta,Y\sin4\theta$, respectively, the rotating-frame equations give $19X+8Y=15/32$ and $8X+16Y=20/32$. Thus $X=1/96$. At 384,400 km and 10 μm pitch the fourth harmonic is $2.71\times10^{-21}$ m, around $1.6\times10^{-18}$ of [APOLLO's median nightly accuracy](https://arxiv.org/abs/2304.11128). Even an ideal zero-centered single reading has log LR of order $-10^{-36}$. This is a sensitivity check. No ephemeris fit, Earth orientation, solar perturbations or actual lunar residual likelihood was available in this calculation.

**Binary pulsars.** [Double Pulsar timing](https://arxiv.org/abs/2112.06795) tests quadrupolar damping to about 0.00013 at 95%. The [0440 summary](../LAW-0440/data.py) gives 0.999963 ± 0.000063. The long-wave GR reference has log likelihood −0.1725 relative to peak. At twice the orbital frequency the wave expansion parameter for 10 μm is $2.26\times10^{-33}$, and at 880,000 km the static parameter is $1.29\times10^{-28}$. A regular order-one perturbative correction would be unresolved. The rule does not derive self-consistent binary dynamics, so assigning that GR score to H24 would overstate the result.

**High-energy warning.** [Cosmic-ray gravitational Cherenkov bounds](https://arxiv.org/abs/1508.07007) can be much more powerful under continuum matter and specified vertices. The present source obstruction and native-wave alternative have different emission kinematics. Neither the rate nor the high-energy matter spectrum is established. A pitch in the sensitivity window should not be read as globally allowed.
