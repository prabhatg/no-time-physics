# Distance tests at fixed early geometry

## Calibration, prior work and unique scale

The [prediction record](gate.md) fixes flat GR, photon propagation, physical matter and radiation densities, recombination and drag redshifts. Assume all matter except baryons behaves as cold dust. Fix the one energy scale by the acoustic angle. No prior average or DESI or low-z calibration is used. The controls are Λ and a constant w=−.9 rolling background Q. Q is one control, much narrower than general quintessence. The expansion rule is an instance of an [interaction energy depending on matter density](https://arxiv.org/abs/hep-ph/0209322). The distinct proposal is its particular visibility function together with the phase law.

Let u=√a, C=ωm−ωb, y=v a³/C, and H₁₀₀=100 km/s/Mpc. With v=ρ*/ρcrit,100 define

$$
P=a^4 H^2/H_{100}^2=ω_r+ω_m u^2+v u^8 F,\quad
F=2\sqrt y/(1+y),\ 1,\ u^{-0.6}
$$

in the record, Λ and Q cases respectively. Integrate 2u/√P from u(z) to 1 for comoving I, and from zero to the relevant epoch with an extra factor [3+9ωb u²/(4ωγ)]^(−1/2) for sound distance S. Units are c/H₁₀₀. Solve πI*/S*=301.471. The drag horizon is 146.9742 Mpc for all three to this precision. The resulting (v,h) pairs are (.353168,.671383), (.317816,.678865), (.278236,.649059). The record density ratio today is x₀=.341594.

**Uniqueness for the record rule.** Write P=a C(R+A) with R=(ωm+ωr/a)/C ≥1 and A=2y^(3/2)/(1+y). Its logarithmic derivative with respect to v is E=A(3+y)/[2(R+A)(1+y)]. On 0<y≤1, E grows at fixed R because R[(3+y)²−4y]−4yA>0. It also grows when R decreases. If y*≤1/4, all later E exceed the earlier values, including at y≥1 where E≥.5/(R+1)>.26/(R+.2). The latter expression is E at y=1/4 for that R. Hence the weighted logarithmic derivative of I*/S* is negative. The zero-v angle exceeds the target. For y*≥1/4, A*≥.2 and A≥A*(a/a*)^(3/2) after recombination. Bounding the distance integral from above by 4√[a*/(C A*)] and S* below by a*/√[P*(3+9ωb a*/(4ωγ))] gives πI*/S*≤82.31. This excludes another branch. The control elasticities grow monotonically because their power of a exceeds one.

## Frozen curve for a future independent release

The prediction is a function of redshift. Its first-order tangent w₀=−.75462, wₐ=−.56936 comes from x=x₀(1+z)³ and wₐ=−3x₀/(1+x₀)². Do not extrapolate the tangent. H is in km/s/Mpc.

|z|Record w|Record H|Λ H|Q H|
|---:|---:|---:|---:|---:|
|0|−.75462|67.138|67.887|64.906|
|.25|−.90018|79.086|77.280|75.954|
|.5|−1.03551|91.385|89.479|89.278|
|1|−1.23210|120.726|120.933|121.952|
|2|−1.40218|201.847|204.504|206.185|

Use the next release's new information only, conditioning on DR2 with the joint covariance if necessary. If the mean returns exactly to the Λ prediction, the record penalty is D², or 19.12 for a repeat of the 13-point precision. No claim of independence for a cumulative release. No DR3 BAO likelihood was located in the search. Repeated testing matters [across releases](https://arxiv.org/abs/2607.28918).

## Observation and likelihood

[DESI DR2](https://arxiv.org/abs/2503.14738) found a 3.1σ preference in a flexible two-parameter fit with CMB, changing to 2.8–4.2σ depending on added supernovae. [DES-Dovekie](https://arxiv.org/abs/2511.07517) brought its comparison to 3.2σ with weak Bayesian preference. [Unite](https://lss.fnal.gov/archive/2026/pub/fermilab-pub-26-0737.pdf) reports 3.3σ at maximum posterior and 3.1σ at maximum likelihood, again with weak Bayesian evidence. These are different questions from testing a fixed function. See the [review](https://arxiv.org/abs/2606.21826) and a [coupled thawing example](https://arxiv.org/abs/2610.23497). The host-mass study cited by B at 2607.24443 was not independently verified here and supplies no score.

1. Use the [13 means](desi_mean.txt) and [covariance](desi_cov.txt) from [0447](../LAW-0447/cosmology.md). Respect each row's label including the reversed last pair. Predict D_M/r_d=I/S_d, D_H/r_d=H₁₀₀/(HS_d), D_V/r_d=(z D_M² D_H)^(1/3)/r_d. [All individual predictions](acoustic_review.log).
2. The [Planck compression](https://arxiv.org/abs/1808.05724) follows 0395 and 0447. The shift √ωm I*=1.746860 in each model. Conditioning on central angle and baryons leaves χ²≈1.058 in each from the correlated precision matrix. There is no second angle contribution. These results condition on a common assumed matter density and ignore spectral and perturbation constraints.
3. [Dovekie files](https://github.com/des-science/DES-SN5YR/tree/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT) and [Unite unanchored COSMO files](https://github.com/RyanCamo/Unite/tree/432f1dfd0338c714440b4dd3ee2d799de1e35988/3_DATA_AND_LIKELIHOOD/unite_data) provide inverse total covariance W, including statistical noise. Mirror the upper triangle. Never add MUERR again. Use z=zHD>0 and luminosity distance proportional to (1+zHEL)I(z). Keep all released rows and correlations, including duplicate observations. Project out one intercept via W⊥=W−W1(1ᵀW1)⁻¹1ᵀW.
4. [Reduction](reduce_sn.py) archives the upper triangle of the Gram matrix for centered MU−5 log₁₀[z(1+zHEL)] and Chebyshev orders 1–18 on rescaled log(1+z), using W⊥. [Offline code](geometry.py) expands 5 log₁₀(I/z) and evaluates the quadratic form. Dropping to order 14 changes χ² by <4×10⁻⁸. Full-array scores agree within 10⁻⁶. Direct SN-only flat Λ fits give Ωm=.33032 and .31029 respectively, matching published central values. These fits are diagnostic only.

For rival J let Δ=χ²(record)−χ²(J), D the whitened separation after the same projection, and Z=(D²−Δ)/(2D). Gaussian fixed-curve log likelihood ratio is −Δ/2. Z is standard normal under J and has mean D and unit variance under the record model. Report upper-tail p under J, lower-tail p under the record model and power Φ(D−2.32635) at one-sided size .01. No look-elsewhere correction or discovery interpretation. Between-endpoint data can disfavor both endpoints at a chosen size.

|Test|χ² Λ|χ² record|χ² Q|Δ vs Λ|D vs Λ|p Λ|p record toward Λ|Power|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|DR2 BAO|20.022|9.589|53.508|−10.433|4.373|.000363|.1603|.980|
|Dovekie, 1,820 rows|1633.169|1633.450|1638.589|+.281|3.764|.03253|.02747|.925|
|Unite, 2,884 rows|2783.120|2797.638|2811.664|+14.517|5.284|.10236|.0000296|.998|

Against Q the corresponding (Δ, D, p Q, p record, power) are (−43.92, 8.027, 7.44×10⁻¹², .101, >.99999), (−5.14, 1.826, .0102, .690, .308) and (−14.03, 2.415, .0000196, .955, .535). Nominal absolute BAO upper-tail probabilities on 13 entries are .0947, .7271 and .00000074 for Λ, record and Q. The supernova omnibus statistics are insensitive to a particular smooth residual among thousands of entries. In particular Dovekie's very low χ² per degree of freedom cautions against literal Gaussian coverage. See [all tests](geometry.log). The directed Unite test fails the fixed record hypothesis and neither supernova comparison rejects Λ at .01. **Gate 1 fails.**

## Stress tests

- Treating geometry blocks as independent for illustration, the sum of CMB, BAO and one SN Δ is −10.15 for Dovekie and +4.08 for Unite. Never add both. At ωm=.142 the two sums become −1.60 and +12.80, at .144 they become −19.06 and −5.14. BAO alone changes from −.55 to −20.44. Unite alone continues to cost 13.35–15.29. The alternate compression at angle 301.462 gives −9.94 and +4.30. This strong calibration dependence precludes claiming parameter-marginalized odds.
- Freeing a common multiplicative BAO scale for each curve gives χ² 12.50 and 9.53 for Λ and record. [Project](ruler_review.py) the whitened record vector perpendicular to the Λ template. The resulting unit direction has a standard normal projection under every Λ scale. Z=2.059, p=.01975, power=.804 for the fixed alternative. Both thresholds fail.
- Additional Unite cuts z>.01 and z>.0233 leave 2,778 and 2,566 rows, with penalties 13.56 and 12.36. For each cut take the Schur complement of the discarded block in the precision matrix before refitting the intercept. [Full data validation](direct.log) · [workflow](https://github.com/prabhatg/no-time-physics/actions/runs/53238879291). These exploratory cuts do not recalibrate host masses, selection, dust or velocities. No covariance between releases is assumed known.
