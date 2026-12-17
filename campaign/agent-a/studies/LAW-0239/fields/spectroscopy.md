# Can laboratory spectra reject the split placement in LAW-0238?

**Yes for a specified terrestrial realization, conditionally.** No calculation maps those laboratories to the cold central event. This is a retrospective test of the [older hub photon](../../LAW-0238/gauge/README.md), independent of the new 3-form calculation.

[Comparison plan](spectro-plan.md) · [Rational inputs and Z3](spectro.py) · [Output](spectro.log)

## Which ratios would change?

Assume all the laboratories below share a stationary, isotropic patch with a pure hub photon, electron, positive muon and proton on the same leaf, minimally coupled with a single magnitude of charge. Work in leaf units. Set u=a/b, permittivity 1/u and inverse permeability u. Electric exchange has α_E=α₀u and static transverse current exchange has α_M=α₀/u. A pure Coulomb rate in fixed mass units scales as u²=.260101020001 for u=.510001. A local fit α₀→α₀/u cancels that change. Comparing two gross transitions also removes it. This is why a measured optical frequency alone cannot reject the placement.

Use two different interactions. At leading order for hydrogen neglect recoil and hyperfine shifts in the fine splitting. The Dirac Coulomb j=3/2 versus j=1/2 interval at n=4 is m_e α_E⁴/256. The 2S–4P gross spacing is 3m_e α_E²/32. For muonium the two Dirac magnetic vertices give the spin contact coefficient 8π α_M/(3m_e m_μ), multiplied by the 1S density (μ_red α_E)³/π, where μ_red is the electron–muon reduced mass. The triplet minus singlet spin factor is one. Divide by 3μ_red α_E²/8 for its 1S–2S gross interval. The resulting dimensionless expressions are

    R_H  ≈ α_E²/24
    R_Mu ≈ (64/9) α_M α_E r/(1+r)²,     r=m_μ/m_e
    R_Mu/R_H ≈ (512/3) r/(1+r)² / u² .

This cancels the unknown electric normalization, a shared time unit and the overall mass scale. It retains a dependence on magnetic interactions and the mass ratio.

## What was measured?

| Laboratory data | Input |
|---|---|
| Hydrogen at MPQ, Garching. [Beyer thesis, equations 7.3 and 7.4](https://edoc.ub.uni-muenchen.de/21102/1/Beyer_Axel.pdf#page=79), [Beyer et al., Science (2017)](https://doi.org/10.1126/science.aah6677) | Difference between the two 2S(F=0)→4P(F=1) lines with distinct j, 1,367,432.7 kHz, divided by the 2S–4P centroid interval 616,520,931,625.8 kHz |
| Muonium at LAMPF, Los Alamos. [Liu et al., PRL (1999)](https://doi.org/10.1103/PhysRevLett.82.711) | Ground hyperfine interval inferred from two Zeeman transitions, 4,463,302,765 Hz |
| Muonium at Rutherford Appleton Laboratory. [Meyer et al., PRL (2000)](https://doi.org/10.1103/PhysRevLett.84.1136) | Two-photon 1S–2S interval 2,455,528,941.0 MHz |

Published central values give R_H ≈ 2.21798×10⁻⁶ and R_Mu ≈ 1.81765×10⁻⁶. They give a double ratio **0.81951**. For an illustrative r=206.768 the leading prediction is **0.81748** at u=1 and **3.14292** at u=.510001. Relative to any common electric fit, the magnetic enhancement is 1/u² ≈ 3.84466.

Allow each predicted ratio an independent multiplicative factor from .8 to 1.2, with 200≤r≤215. Z3 finds no fit at the split value, and a fit at unity. This is an assumed error envelope for the entire comparison, including uncertainties in the experimental reduction. The measurement errors are far smaller, but the envelope is **not** an uncertainty derived from a split-metric theory. No significance or precision bound on u follows. Hydrogen F=1 corrections, line profiles, recoil, radiative terms, magnetic anomalies, Breit–Rabi extraction, clock transfer between laboratories and consistency of the published centroids would need recalculation for a precision claim. The range for r is an input. Inferring it from the same hyperfine measurement under ordinary QED would be circular.

A free multiplicative magnetic coefficient of about .26075 fits this one double ratio at the split value. Free mass ratios, environment-dependent parameters and validity of the effective theory only below atomic momenta are separate loopholes. Co-location on one metric is compatible with this test. A prediction confined to a dense stellar center would need its own observable transition, opacity and plasma treatment, and a model connecting emission to detection. No such transfer is implied by laboratory data.

Duration here uses calibrated detector frequencies and a metric. Length enters through the bound-state wavefunctions and the local metric, with ℏ and particle masses supplied. Neither is derived from order counts. A metric model reproducing the same records remains viable.
