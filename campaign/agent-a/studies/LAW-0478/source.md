# Independent polarized-source check

## Existing laboratory sensitivity

[Vasilakis, Brown, Kornack and Romalis, PRL 103, 261801, pp. 2–3 and Fig. 4](https://arxiv.org/pdf/0809.4700#page=3) use an external polarized helium-3 cylinder (4.3 cm internal diameter × 12.8 cm), equivalent to $9\times10^{21}$ fully polarized atoms, center separation 48.7 cm, and a potassium–helium-3 detector. Reversals every 2.8 s with isolated electronics, a compensation solenoid, source holding-field remapping and an amplified leakage control address pickup. The source-vertical result was $0.05\pm0.56$ aT, about 18 pHz precision after approximately a month. This is an inferred field acting on nuclear spin and cannot be equated to a single-shot noise level or a three-species sensitivity.

Define $\alpha=(g_p^n)^2/(4\pi)$ for the dimensionless pseudoscalar coupling to a neutron. The reported **one-standard-deviation** massless contour is $5.8\times 10^{-10}$. It is not a 95% upper limit. For finite ranges, the solid line in Fig. 4 gives the following approximate readings. The old geometry has an angular cancellation in this band. A monotone extrapolation from the massless value fails.

|Range (cm)|Rest energy (µeV)|Estimated one-SD α|
|---:|---:|---:|
|3|6.58|Outside readable solid curve|
|5|3.95|4 × 10⁻⁷|
|10|1.97|3.5 × 10⁻⁸|
|15|1.32|2 × 10⁻⁸|
|20|.987|5 × 10⁻⁹|
|30|.658|1.6 × 10⁻⁹|

[Calculator](source.py) and [log](source.log) retain the manually selected pixels. On the 1224 × 1584 rendering, x ≈ 188 + 52.5 × (7 + log₁₀(m/meV)) and y ≈ 651.5 − 38.66 × (4 + log₁₀ α). A pixel or two in x can produce tens of percent error, much more at the cancellation. No likelihood follows from this digitization. [Cong et al., Rev. Mod. Phys. 97, 025005, Sec. V.G.3](https://homepage.univie.ac.at/filip.ficek/papers/Cong_2025_RMP.pdf#page=64) identify this as a leading direct neutron-pair constraint above 3.3 cm. The [2026 geoelectron search](https://arxiv.org/abs/2607.00200) instead constrains electron–nucleon products in other potentials. A [2026 helium oscillator preprint](https://arxiv.org/abs/2607.24490) studies sensor performance, without providing an equivalent nuclear-source exclusion.

## Transfer to a closer source

For non-overlapping spins, use $+\alpha K\sigma_{1i}\sigma_{2j}\partial_i\partial_j e^{-r/\lambda}/r$ with the derivatives acting on the full radial kernel, and $K=(\hbar c)^3/[4(m_n c^2)^2]$ in eV m³. This is the sign in [Cong et al., Eq. 63](https://doi.org/10.1103/RevModPhys.97.025005) and [Fadeev et al., Eq. 6 and sign note](https://homepage.univie.ac.at/filip.ficek/papers/Fadeev_2019_PRA.pdf#page=3). The earlier Eq. 3 in the Vasilakis preprint has the opposite overall sign. The magnitude comparison is unaffected. There is no contact term between separated bodies.

With $x=d/\lambda$, the axial eigenvalue of the Hessian is $e^{-x}(x^2+2x+2)/d^3$, each transverse eigenvalue is $-e^{-x}(x+1)/d^3$, and the trace is $e^{-x}x^2/d^3$. A uniform spherical source and uniformly sampled spherical detector multiply each by $F(R_s/\lambda)F(R_d/\lambda)$, where $F(z)=3(z\cosh z-\sinh z)/z^3$. This follows by spherical averaging the exterior Yukawa Green function before commuting the derivatives. Shielding boundaries must leave that propagator intact.

Illustrate with 3.54 and 1.20 cm radii, 10 cm center spacing and the published total helium source polarization. This reshaping is hypothetical. At λ=10 cm and α=10⁻¹⁰ a pure neutron coupling gives a **1.337 nHz** axial helium gap shift. This is the reversal half-difference, with one factor of 2 from the spin gap. The summed three-axis trace is 0.2674 nHz. A 1σ sensitivity of 18 pHz would map to α ≈ 1.35 × 10⁻¹² in this ideal axial projection. The uncompensated source produces about 19.3 nT or 0.627 Hz of ordinary helium precession shift, demanding relative control of 2.13 × 10⁻⁹ to see this illustration. A pickup with spatial structure can survive a homogeneous-field subtraction. For $10^{20}$ polarized helium receiver atoms the corresponding axial force magnitude is only $1.42\times10^{-21}$ N. The code checks the derivative against a finite difference. A readout principle reaching this sensitivity remains unestablished.

Normalize a spin J nucleus by the fractional angular momentum $f_n=\langle\sum S_{nz}\rangle/J$ in the stretched state. In its multiplet $\sum \sigma_n=2 f_n\mathbf J$ for dimensionless J. For an adjacent-level detector transition the gap coefficient is $2 f_n$, independent of J except through $f_n$. For a source use $2J f_n$ times vector polarization per atom. A stretched-state Pauli expectation from a table must be divided by $2J$ before using it as f. The helium calculation takes $f_n=.87$ at source **and** detector. The illustrative isovector assignment $g_p^p=-g_p^n$ with aggregate helium $f_p=-.027$ replaces .87 by .897 on each leg, increasing the signal by 6.3% and lowering the α bound correspondingly. A different proton/neutron ratio requires recomputing both legs.

This is a laboratory reach illustration, not an allowed vacuum axion benchmark. Vasilakis et al. also quote a solar-transition bound $(g_p^n+0.09 g_p^p)^2/(4\pi)<7\times10^{-13}$ under their emission and transfer assumptions. It disfavors the illustrative α for an ordinary freely propagating light boson with these couplings. Stellar constraints, nuclear matrix elements, screening and short-range backgrounds need an independent model. An internal phase restricted to a material would need a demonstrated transfer between separated cells before any vacuum force test applies.
