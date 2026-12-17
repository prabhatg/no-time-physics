# What the published gravity limits actually constrain

[Experiment note](note.md) · [Plan](plan.md) · [Tabulated inputs](lee.csv) · [Calculation](screen.py) · [Output](screen.log) · [Independent nuisance test](../force/README.md)

**The force predicted at 36.33 μm survives the direct limits examined here.** For the attractive, unscreened potential −G m₁m₂(1+α exp(−r/λ))/r, the absolute strength limit interpolated from Lee is about 1.26 there. The proposed α=1/3 lies below that limit by a factor of 3.78. This measures the gap to a published exclusion curve. It does not estimate the experimental work needed for discovery.

## Which 95% limit?

[Lee's dissertation](https://digital.lib.washington.edu/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download), §11.4 and Table 11.4, pp. 133–135, gives the fitted α, its error and two distinct exclusion conventions. The absolute value bound K integrates the normal approximation over [−K,K] to .95. The positive contour uses the upper branch of the Δχ²=6.17 surface. Compare the correct columns. [The paper](https://arxiv.org/pdf/2002.11761#page=4) quotes 38.6 μm for unit strength and shows both curves. These are the same experimental program and must not be combined as independent data.

[The numerical transcription](lee.csv) covers 8.9–100 μm using the printed rounded ranges. Reconstructing the normal integral gives a maximum absolute probability discrepancy of .00518 or less. Log interpolation between consecutive rows reproduces the published unit-strength absolute crossing to .03 μm. Treat precision beyond about a micrometre cautiously. The corresponding α=1/3 crossings are approximately **54 μm** (absolute, bracket 50–56) and **57 μm** (positive contour, bracket 56–63). Straight-line interpolation moves these by .29 and .20 μm. For a relativistic scalar, these correspond to lower mass edges near 3.65 and 3.46 meV respectively. This translates one experiment's table and introduces no new confidence interval. A scalar with another wave speed needs the corresponding change in mass conversion.

| λ in μm | Absolute 95% | Positive contour | Absolute limit / (1/3) |
|---:|---:|---:|---:|
| 20 | 21 | 26.3 | 63 |
| 35.63 | 1.36 | 1.65 | 4.07 |
| 36.33 | 1.26 | 1.53 | 3.78 |
| 36.80 | 1.20 | 1.46 | 3.60 |
| 45.19 | .577 | .689 | 1.73 |
| 51.55 | .383 | .450 | 1.15 |
| 56 | .300 | .350 | .900 |
| 63 | .218 | .251 | .654 |
| 100 | .0766 | .0813 | .230 |

Every point between 20 and 50 μm survives these interpolated limits. From 63 through 100 μm the candidate lies beyond both. The intermediate decision depends on range and convention. The 35.63–36.80 μm examples come from the [parent profile variations](../../LAW-0243/thermal/README.md). Neither these endpoints nor the two older mass fits at 45.19 and 51.55 μm are a confidence interval from cosmology. A free incoming oscillation can move the target outside the narrow range.

## Other controls and scope

I independently examined the competing limits via [Lee Fig. 5](https://arxiv.org/pdf/2002.11761#page=4), [the UW group's summary](https://www.npl.washington.edu/sites/default/files/annual-reports/2020-CENPA-Annual-Report.pdf#page=73) and [Murata, Fujiie and Suzuki, Figs. 3–4 and §7](https://arxiv.org/pdf/2605.18212#page=9). The table below identifies the primary sources that inform the comparison. No other curve in these compilations removes the band near 36 μm. This is a check of the direct universal Yukawa envelope and selected complementary experiments. It is not an exhaustive new combination of every experiment, and there is no joint likelihood here.

| Experiment | What was checked |
|---|---|
| [HUST 2020, Tan et al.](https://doi.org/10.1103/PhysRevLett.124.051301) | 210 μm minimum gap, 48 μm unit-strength reach. Fig. 6 and the UW overlay place α=1/3 at 36 μm outside the excluded region. Shield vibration coupled to residual voltage mattered. |
| [HUST 2016](https://doi.org/10.1103/PhysRevLett.116.131101) | 295 μm minimum gap, 59 μm unit-strength reach. Compare HUST 2007 and 2012 curves in Tan 2020 Fig. 6. HUST's longer-range measurements also matter toward and beyond the 100 μm end. |
| [Eöt-Wash 2007](https://arxiv.org/pdf/hep-ph/0611184#page=4) | 56 μm unit-strength reach. Superseded here, as are the 2004 and intermediate UW curves in Lee Fig. 5. |
| [Stanford 2008, Table V](https://arxiv.org/pdf/0802.2350#page=11) | At 34 and 66 μm the 95% limits are 250 and 150. Compare [2003](https://arxiv.org/abs/hep-ph/0209325), [2005](https://arxiv.org/abs/hep-ph/0508204) and [Colorado oscillators](https://arxiv.org/abs/hep-ph/0210004) in the UW comparison. |
| [Chen et al.](https://arxiv.org/abs/1410.7267) and [levitated vector sensor](https://arxiv.org/abs/2412.13167) | The differential Casimir improvement extends to 8 μm. The vector sensor reports strength limits near 10⁶ above 10 μm. Neither closes this gap. |
| [Miniature pendulum 2026](https://doi.org/10.1038/s41467-026-78187-4) | The reported 654 μm minimum separation gives about 18 e-folds at the central range. No numerical exclusion inferred from separation alone. [UW's 20 μm effort](https://www.npl.washington.edu/sites/default/files/annual-reports/CENPA_Annual_Report_2025.pdf#page=142) was described as a prototype, so it contributes no limit here. |

## How to interpret the design arithmetic

At the center the interpolated error is .405. At fixed range, reducing every error uniformly with no change to the model, 5σ at α=1/3 would require 15 times that error, or a 6.08-fold precision increase. The earlier 5.55 and the [nuisance study](../force/README.md) use different weighting and nuisance assumptions on overlapping data. None establishes the actual improvement achievable. These are local forecasts without trials corrections.

The slab estimates use a separate synthetic apparatus. Summing the point potential over transverse separation gives 2πλ exp(−z/λ) in magnitude. Differentiating the energy per area and integrating over two depths gives

    |P_Y| = 2π G α ρ₁ρ₂ λ² exp(−d/λ) (1−exp(−t₁/λ)) (1−exp(−t₂/λ)).

The [Agent B example](https://github.com/prabhatg/no-time-physics/blob/071881153664b52f5849d0c92900d7440baf97a2/campaign/agent-b/drafts/review-2026-12-14/pr525/law243_b.py) uses 20 μm thicknesses and densities of 19,000 and 15,000 kg/m³, yielding 5.43 pPa at 20 μm. Here two thick plates of density 19,300 kg/m³ give 39.6 pPa. A direct integral over summed depths checks the thick limit. For comparison use the uniform parallel-plate electric pressure ε₀V²/(2d²) and [Buenzli and Martin Eqs. 4–5](https://arxiv.org/pdf/0709.4194#page=2), taking ζ(3) k_B T/(4πd³) for ideal thermal pressure. A dissipative model omitting the TE zero mode halves that value. Real force budgets require a spatial patch spectrum, the shield transfer function and both actual shield gaps.

This is a numerical comparison of published statistics and a prospective engineering example. It adds no formal theorem. No independent torsion observations were acquired. Time, gap, material density and gravitational calibration are supplied. Identical records are compatible with a fundamental metric.
