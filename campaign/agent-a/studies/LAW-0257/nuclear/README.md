# Does nuclear binding break the scalar equivalence principle?

**No at leading monopole order for the stated matter coupling.** This addresses item 4 of [B’s review](https://github.com/prabhatg/no-time-physics/pull/551). The anomaly helps set the mass. Counting it as an extra charge on top of that mass would double count it.

## Matching the atom

Take an isolated, stationary neutral atom, weak fields, no gravitational self-energy or screening, and a single Jordan metric for all matter, including the regulator and threshold matching. In the Einstein frame the response at q=0 is β = d ln A/dq = 1/√6. B changes this derivative away from zero. With signature +−−− the QCD trace contains βₛ(g)G²/(2g) and Σ(1+γₘ)m ψ̄ψ, with the mass anomalous dimension defined by −d ln m/d ln μ. Matching the *whole* trace retains electromagnetic, electron and binding contributions. Individual decompositions depend on conventions. See [Ji on mass decomposition](https://arxiv.org/abs/hep-ph/9410274) and [Hui and Nicolis on scalar charge](https://arxiv.org/abs/1009.2520).

Translation invariance fixes the forward total stress tensor to 2pμpν in relativistic normalization (spin averaged, vacuum subtracted). The time components follow from the integrated momentum generator. In the rest frame the integrated spatial stress vanishes by integrating ∂ᵢ(xᵏTⁱʲ) for a localized stationary conserved system with no boundary load. Contracting and dividing by 2M gives M. Equivalently, if M=ZmH+Nmn−D, the universal response is βZmH+βNmn−βD=βM. Every level scales with A, so a co-located adiabatic frequency ratio is unchanged. This argument does not give an exact finite-momentum form factor. At the pole the expansion parameter (R/λ)² for R=10 fm is about 6.4×10⁻²⁰, or 6.4×10⁻¹² for a 0.1 nm atom. Neither is an error bound on an unknown slope. Macroscopic geometry must be integrated separately.

The result is independent of reheating at fixed background, range and matter action. Allowing separate scalar dependencies of dimensionless couplings or quark mass ratios would require new derivatives, including nuclear matrix elements. The trace identity alone fixes none of those. Neither the atom masses, 5 meV, 10.78 GeV nor v₀ emerge here. Even a relation between potential curvature and width requires an independently supplied scale.

## A rival with a measurable sign

Let qᵢ denote scalar charge per mass in units of β. Taking D′=(1−k)βD gives qᵢ=1+kD/M. Compare k=0 with k=1, a phenomenological omitted-defect rival. D includes the electronic binding difference relative to free hydrogen atoms. This choice avoids interpreting a neutral mass difference as pure nuclear energy. Use NIST values in u for [H](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=H), [Ti](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Ti), [Pt](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Pt), [W](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=W) and [2022 CODATA](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) for neutron, G and SI constants. [Inputs](slab.py) use rectangular ± one published uncertainty, allowing any correlations inside the box. These boxes have no joint confidence interpretation.

| Isotope | D/M |
|---|---:|
| ⁴⁸Ti | 0.0093747 |
| ¹⁹⁵Pt | 0.0085111 |
| ¹⁸⁴W | 0.00859611 |

For k=1 Ti accelerates more than Pt toward W. The difference of pair strengths is qW(qTi−qPt)/3 ≈ 0.00029035. The universal prediction is zero difference and common strength 1/3.

## Two opposed sources remove a degeneracy

Choose a uniform ¹⁸⁴W source of assumed density 19300 kg/m³ and thickness t=100 μm, gap d=52 μm, and equal thickness h=20 μm pure test foils. Take infinite lateral extent. Integrating exp(−r/λ)/r over transverse area gives 2πλ exp(−z/λ) at positive normal separation z. Integrate the source depth, differentiate, and average the test depth. The magnitude of the additional acceleration is

    F(d) = (2πGρλ/3) exp(−d/λ) [1−exp(−t/λ)]
    aᵢ(d) = qW qᵢ F(d) (λ/h) [1−exp(−h/λ)].

At λ=ℏc/(5 meV)=39.4654 μm, common acceleration is 2.0592×10⁻¹¹ m/s² for k=0. Resolving k=1 requires differential sensitivity below 1.794×10⁻¹⁴ m/s². A relative gap reduction λ ln(qTi/qPt)=33.781 nm mimics the entire one-sided ratio for **every** d, even with a perfect separation scan.

Independently modulate equal opposing sources, measuring each Yukawa amplitude separately after background removal. A rigid unknown foil shift δᵢ multiplies the two positive amplitudes by exp(±δᵢ/λ). Their product cancels δᵢ exactly. With unchanged source gains, the Ti product divided by the Pt product gives 1 or 1.0017134. A single-pole rejection test therefore needs product-ratio uncertainty well below 0.00171. Equal fractional gain errors of independent channels would need to be well below 0.000855 each. Common changes in both gaps, thickness mismatch, tilt, edge effects, surface forces and nonlinear response evade the cancellation. A source-spacing change of about 67.6 nm between foil runs alone can mimic the product ratio. No apparatus noise model is supplied.

## Measurement reach

- [MICROSCOPE](https://arxiv.org/abs/2209.15487) measured η(Ti,Pt) = (−1.5 ± 2.3 statistical ± 1.5 systematic)×10⁻¹⁵ with alloys. At a conservative 700 km from terrestrial matter ([orbit](https://arxiv.org/abs/1807.04512)), every source element’s force kernel relative to Newton is ≤(1+x) exp(−x) for x=700 km/λ. Its decimal logarithm is below −7 billion. For spherical Earth, all radial components have the same sign and obey this bound. [Solar torsion EP](https://arxiv.org/abs/2602.02815) constrains Be–Al at 2.1×10⁻¹³ (95%), with still worse range suppression. Neither distant-source test resolves the rival. Local spacecraft mass would require its own model.
- [Lee et al.](https://arxiv.org/abs/2002.11761) reached 52 μm separation and excluded unit strength above 38.6 μm (95%). The [earlier interpolation](../../LAW-0248/diagnostics.log) gives about .923 at this pole, a 2.77× strength gap for the common force. This is not a measured differential-foil sensitivity.
- A clock at d against a second at d+λ sees a universal extra potential difference of magnitude F(d)λ(1−1/e), hence fractional redshift 7.286×10⁻³³. The [Al⁺ clock](https://www.nist.gov/publications/high-stability-single-ion-clock-55-x-10-19-systematic-uncertainty) systematic uncertainty 5.5×10⁻¹⁹ is about 7.55×10¹³ larger, even before gradients and surface shifts. Order counts supply neither duration nor range here. Both need metric calibration. A fundamental metric reproducing these records remains allowed.

[Plan](plan.md) preceded arithmetic. The opposed-source test extends that plan. Run bash replay.sh or bash replay.sh --skip-lean with parent dependencies. [Eleven Lean implications](Ward.lean) cover algebra given matching, stationarity inputs and inverse gap factors. [Four UNSAT and three SAT checks plus 128/192-bit Arb](slab.log) test polynomial consequences, countermodels and conditional enclosures. The field-theory and slab integrations are analytical arguments outside Lean. Measurements are reference sensitivities, with no empirical, conditional or synthetic likelihood assigned.
