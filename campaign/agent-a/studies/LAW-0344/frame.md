# Boosting a finite scalar pulse through the null samplers

[Protocol after Agent B #729](frame-plan.md) · [Arb calculation](frame.py) · [Intervals and conditional quantiles](frame.log) · [Prior dyadic bands](../LAW-0343/kernel.md) · [Earlier exponential tilt](../LAW-0343/audit.md)

**The mean can hide the frame.** At rapidity 26 the dyadic sampler's relative standard deviation on the spherical source is $5.3181\,10^{28}$. The invariant Poisson receiver gives .008165 for the same pulse at the chosen rate. The two have different work budgets. Even at rest a single dyadic active query can deliver at most one short-edge reading while the invariant sampler has 15,000 mean hits on this shell. The decisive comparison is each law's **change** under boosts at fixed parameters.

## Distribution with empty queries retained

Take a unit-amplitude indicator on the backward cone with source-frame radial coordinate $a\le r\le b$ and polar cosine $u\le z\le v$. The invariant null measure is $dE=r\,dr\,dz/2$ after azimuthal integration. Its integral is $I=(b^2-a^2)(v-u)/4$. Use $L$ as the length unit. The launch frame labels its radial coordinate by $r'=r(\cosh h-z\sinh h)$ for relative rapidity h. A simultaneous coordinate transformation of the apparatus and the source changes nothing. These tests move the source profile physically relative to the supplied sampling vector.

For $h>0$ set $A=\cosh h-v\sinh h$, $B=\cosh h-u\sinh h$, and
$$
J(c)=\int_{r'\le c}dE
=\frac{F(A)-F(B)}{2\sinh h},\qquad
F(t)=\frac{(c-at)_+^2-(c-bt)_+^2}{2t}.
$$
This follows by angular integration at fixed r, then radial integration. For h=0 simply restrict r. Use $D_0=1$, $p_j=(7/8)8^{-j}$, $D_j=2^j$, $D_{-1}=0$ and $A_j=(D_j^2-D_{j-1}^2)/(2p_j)$. The active role admits one incoming short leg with probability 2/3. The massive long leg vanishes in this massless challenge. For $I_j=J(D_j)-J(D_{j-1})$ the complete single-query law, including the silent role, is
$$
P(X=3A_j/2)=\frac{2I_j}{3A_j},\quad
P(X=0)=1-\sum_j\frac{2I_j}{3A_j},\quad
\mathbb E X=I,\quad
\operatorname{Var}X=\tfrac32\sum_j A_j I_j-I^2.
$$
Only finitely many bands are needed since $r'\le b e^h<2^{41}$ in the tests. The logarithmic growth at large boost has a simple origin. On a fixed angular sector away from z=1, $r'$ grows as $e^h$, hence $A_j$ grows as $e^{5h}$ up to bounded dyadic factors. An upper bound follows from $b e^h$. The spherical relative SD therefore grows as $\Theta(e^{5h/2})$ even though the mean is invariant. A sharp-frame cutoff $r'\le2$ without compensation instead retains only $J(2)/I$ of the mean.

For the invariant receiver $X=N/\kappa$ where $N\sim\mathrm{Poisson}(\kappa I)$, with $\kappa L^2=10^4$ throughout. Relative SD is $1/\sqrt{\kappa I}$, independent of h. This invariance requires no finite cut in the launch frame. For comparison the earlier Poisson tilt takes rate $\kappa e^{-r'}dE$ and weight $e^{r'}/\kappa$. At $a=1,b=2,u=-1,v=1$, write $U=e^h$, $V=e^{-h}$. For $h>0$ its variance is
$$
\frac{(e^{2U}-e^U)/U-(e^{2V}-e^V)/V}{\kappa(U-V)}.
$$
At h=0 it is $e^2/\kappa$. The large exponent is removed analytically before taking the logarithm.

|Rapidity|Dyadic hit probability|Dyadic relative SD|Invariant relative SD|Tilt log₁₀ relative SD|Cutoff mean fraction|
|---:|---:|---:|---:|---:|---:|
|0|.07292|3.566|.008165|−1.742|1|
|1|.24425|41.55|.008165|−1.418|.41076|
|2|.13533|365.53|.008165|.1682|.16516|
|26|6.226e−12|5.318e28|.008165|8.50043e10|6.812e−12|

At h=26 over 95% of spherical hits fall in band 0. Extremely rare high-band hits dominate the second moment. The relative SD requires roughly $2.83\,10^{63}$ independent dyadic queries to reach .001 on this moving shell. A typical finite simulation would miss most of the contribution. The [log](frame.log) uses 640-bit ball arithmetic on the exact probabilities, with conditional 5th, 50th and 95th percentile hit band indices. This is a deterministic distribution calculation and does not simulate nonexistent observed counts.

The earlier two apertures take $a=.5,\ b=(1+k)/2$ with $k=.001$ or 1. The + cap has $z\ge1-k^2/2$ and the − cap $z\le -1+k^2/2$. The cone rate below is held at the same **dimensionless** value separately in each L convention.

|Shell|Dyadic SD/mean at rest|At 26, + cap|At 26, − cap|Invariant SD/mean|
|---|---:|---:|---:|---:|
|1 mm at 1 m|1.171e5|1.151e16|7.100e32|1264.59|
|1 fm at 1 fm|2.854|1.175e27|7.140e28|.03266|

The rest entries differ from the previous fixed-cutoff D=1 study because the first dyadic band receives 7/8 of the launches. Boosting the center alone cannot describe a finite aperture.

## Observational scope

The [Telescope Array Collaboration](https://arxiv.org/abs/2311.14231) reports a cosmic ray of central estimated energy 244 EeV. Using $h=\operatorname{arcosh}(E/m)$ gives 26.98 for a proton mass and 22.95 for an illustrative mass of 56 proton masses, in the observer frame. The composition and the velocity of any hypothesized fundamental frame matter. The h=26 test moves an extended massless scalar source relative to a sampler. An energetic projectile in an atmosphere is a different physical preparation. Identifying one successful shell query with a detected particle would require a conversion mechanism, incident population, shower dynamics and selection function. One observed arrival cannot by itself bound these sampling fluctuations.

[LHAASO](https://arxiv.org/abs/2306.06372) reported over 64,000 photons above .2 TeV within the first 3,000 s of GRB 221009A. Its [dispersion analysis](https://arxiv.org/abs/2402.06009) quotes 95% lower limits of ten Planck energies for the linear suppression scale and $6\,10^{-8}$ Planck energies for the quadratic scale. A photon has no rest frame. The source-profile rapidity cannot be assigned from its photon energy. Each accepted scalar leg here is exactly null and the mean transfer is energy-independent in speed. No energy-dependent photon dispersion bound follows from this amplitude variance. A fluctuating reconstruction of a pulse peak would depend on the full time-bin covariance, source spectrum and detector. A cleaner test of this class is to compare repeated, calibrated equal-fluence readings with the same rest-frame aperture in opposite orientations at controlled relative speeds, recording the silent trials. A frame tied to the receiver rather than universal introduces apparatus dependence instead of a cosmological preferred velocity.

The launch frame, relative boost, time support, aperture and physical length calibration are supplied. Neither these data nor the comparison with observations rules out a fundamental metric with the same records. Run **python -B frame.py** with python-flint.
