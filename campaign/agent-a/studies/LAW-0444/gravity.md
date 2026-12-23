# What happens to the gravitational length?

**Stop the order-only prediction.** A continuous family of models passes schedule independence with different grains. At a single event insert a unitary rotation of two internal modes through angle θ. Disjoint rotations commute for every θ. A second uncoupled oscillator fixes a reference angle. Their dimensionless gap ratio can be varied without changing schedule invariance, even if the address system and reference clock are held fixed. Changing the strength of the visible-to-hidden divergence mismatch is another allowed deformation. An internal positive mass matrix sits in the local potential and also drops out of the [lapse bracket](theory.md). Neither H8 nor H8+ fixes its scale. The following is a **separate diagnostic of LAW-0443**, not a fitted replacement for this failure.

## One applicable published power-law constraint

[Supplemental lock](supplement.md) · [Calculation](limits.py) · [Values](limits.log)

For [the old three-dimensional spectrum](../LAW-0443/flux.md) the long-range fractional correction to the point potential is $(4d/3)L/r$ and the force correction is $(8d/3)L/r$, where d=0.2958828982. Both are attractive. The coefficients differ by a factor of two. The factor 4/3 in the potential assumes unscreened linear Fierz–Pauli exchange with the massless Newton coefficient calibrated at large range. The weighting of the return spectrum is also an assumption. Nothing in schedule invariance selects 0.789021.

[Lee et al. (2020)](https://arxiv.org/abs/2002.11761) report separations down to 52 μm and a 95% limit of 38.6 μm for a gravitational-strength **Yukawa** term. Different mass shells have correlated geometry and nuisance responses. An exclusion curve for a single Yukawa range is insufficient to integrate a continuum likelihood. In particular $0.01\times52/0.789021=0.659$ μm is correct **if** there were a 1% point-force limit there. The cited 52 μm endpoint alone supplies no such limit.

A directly matched template exists. [Hoyle et al. (2004)](https://arxiv.org/pdf/hep-ph/0405262), Eq. 2 and Table XIV, give a 68% constraint on $|\beta_2|$ of 0.0036 for their own experiment, with the added fractional potential $\beta_2(1\ {\rm mm}/r)$. Thus
$$
\beta_2=0.000394510531\,(L/\mu{\rm m}),
\qquad L_{\rm equivalent}=9.13\ \mu{\rm m}.
$$
This is a leading-template translation of a published scale, not an exact confidence interval for the full spectrum or the strongest available limit. Their minimum separation is 137 μm. At the translated scale $L/r\simeq0.067$ there. A full recast would integrate the complete source and detector geometry over the actual spectral weight, including the isolated massive line. A variable density, cutoff or additional suppression changes this mapping.

The table supplies an absolute constraint, without the signed central estimate and likelihood needed by the locked statistical analysis. **No observational Bayes factor or measured Fisher information for L is claimed.** Instead, here is an explicitly synthetic sensitivity calculation. If a future measurement had mean zero and Gaussian standard error 0.0036 in $\beta_2$, its likelihood relative to GR would be $\exp[-L^2/(2s^2)]$ with $s=9.12523$ μm. Information would be $1/s^2=0.0120$ per μm². With L uniform on [0,U] the GR-to-free factor would be $U/\int_0^U\exp[-L^2/(2s^2)]dL$. The 95% quantile is computed for the corresponding truncated Gaussian.

|U, μm|Forecast factor|Forecast 95% quantile, μm|Power for L=U, one-sided size .01|
|---:|---:|---:|---:|
|0.1|1.00002|0.0950|.0103|
|1|1.00200|0.9498|.0133|
|10|1.20294|9.2741|.1093|

Power is $\Phi(L/s-2.32635)$. The formal 99% power target of 42.46 μm lies outside a reliable small-grain approximation at the closest experimental separations. It cannot be advertised as an achievable sensitivity.

## Other observations and what they test

The following are inherited comparisons, not new fits. GR has fixed mean, with Gaussian density divided by its maximum where indicated. A second model with the same likelihood on the entire prior has factor one, regardless of the quality of fit.

|Probe|What the model can support|
|---|---|
|[Cassini](https://doi.org/10.1038/nature01997), γ−1 = (2.1 ± 2.3) × 10⁻⁵|GR z=0.913, density 0.659 of peak. At L=10 μm the leading **local** potential-ratio shift at a representative $10^9$ m is −1.97 × 10⁻¹⁵. This is not the Doppler observable. Finite solar profile, orbital calibration and path integration are necessary to fit that observable. At sufficiently large L to cover the entire experiment without screening the old ratio approaches 0.665 and fails.|
|[GW170817](https://arxiv.org/abs/1710.05834)|In the common-front approximation the speed observable has no L dependence, Fisher information zero and factor one versus GR for every prior. The [0443 arrival calculation](../LAW-0443/data.md) gives 0.10 per second under a uniform 0–10 s launch lag. The 838 comparison there was versus an unrelated broad speed prior. The projected tail and threshold-dependent detection could change arrival estimates.|
|[Double pulsar](https://doi.org/10.1103/PhysRevX.11.041050), decay ratio 0.999963 ± 0.000063|GR z=−0.587, density 0.842 of peak. For L=10 μm, separation $9\times10^8$ m and frequency 2/8834 Hz the illustrative static fraction is $8.77\times10^{-15}$ and the prescribed circular-source extra power fraction $1.53\times10^{-17}$. Neither equals a prediction for the measured orbit. A binding and strong-field model is missing.|

For Cassini and the pulsar the **leading approximation that drops all L corrections** gives unity likelihood ratios and no information by construction. Quoting precise finite-L evidence without the missing response functions would be unwarranted. No product combines these disparate measurements.

## Cosmological stop

A massless state plus a continuum resembles [Randall and Sundrum](https://arxiv.org/abs/hep-th/9906064) at the level of spectral structure. Their warped geometry does not supply this flat low-mass density. Compare [Garriga and Tanaka](https://arxiv.org/abs/hep-th/9911055), with a relative large-distance potential correction of order $1/r^2$ rather than $1/r$. One cannot borrow its nonlinear, bending or stability result. The extra attractive point force here falls as $1/r^3$ and cannot alone give flat large-radius circular speeds around a compact source.

For exact four-dimensional de Sitter space, retaining independent ordinary massive spin-two representations in $0<m^2<2H^2/c^2$ violates [Higuchi's condition](https://www.sciencedirect.com/science/article/pii/0550321387906912). The gapless continuation is retired. In the [0443 shifted construction](../LAW-0443/curvature.md) both $\eta=HL/c$ and $\eta=2HL/c$ leave the ordering unchanged. Only the latter clears the forbidden interval. No symmetry here picks that coefficient. The shifted construction remains an exploratory comparison. Passing a single mass inequality does not establish consistency on evolving backgrounds.
