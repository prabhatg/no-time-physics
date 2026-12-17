# Does the neutral gap fix a disappearing track or a recoil?

**No, even for real couplings.** The aligned and opposite-sign examples have identical neutral gaps and the same bare charged mass and singlet mass. At fixed charged radiative correction the proper decay lengths differ by 2.46%. Allowing that correction to move by the gap restores both charged splittings and the predicted decay length within a part per million, while the lighter state's tree Higgs response vanishes in the opposite-sign example. This last comparison spends one extra nuisance parameter. It is a sensitivity test, with no claim that this shift follows from a known two-loop calculation.

## What was tested

This independent calculation uses the public #582 mass inputs and the frozen design. It does not use a fit, random seeds, a detector simulation or a saved lifetime from the parent study. The tolerances beyond the derivative check and the common-shift test are exploratory diagnostics. Run `bash replay.sh` here, or supply its path from any directory. Tested with Python 3.12.16 and NumPy 2.3.5. The small external width table is included so the replay is offline. Digits in the log are for replay.

| Case | Neutral gap (MeV) | Charged gaps to 1 and 2 (MeV) | Branch to 1 | Proper length (mm) | Tree Higgs SI (cm² per nucleon) |
|---|---:|---:|---:|---:|---:|
| Aligned | 2.47178 | 345.652, 343.180 | 0.5060 | 6.94 | 2.49 × 10⁻⁵² |
| One Yukawa, inherited | 1.99146 | 344.285, 342.294 | 0.5049 | 7.02 | 4.99 × 10⁻⁵³ |
| One Yukawa, matched gap | 2.47178 | 344.552, 342.080 | 0.5060 | 7.02 | 7.68 × 10⁻⁵³ |
| Opposite, matched gap | 2.47178 | 343.180, 340.708 | 0.5061 | 7.11 | 0 |

Use the real symmetric neutral matrix with diagonal (0,0,N) and entries (12,13,23) equal to (m, y₁v/√2, y₂v/√2). All masses in the code are GeV. Set m=1100, v=246 and add r=0.34318013205 to the charged mass only. For equal Yukawas the symmetric doublet mixes and the light mass is m−δ. For opposite Yukawas the antisymmetric doublet mixes and the light state remains at m. Taking the determinant of the mixed block gives ‖y‖²v²/2 = δ(N∓m+δ), respectively. With y₂=0 the heavy root is N+δ by the trace, so its characteristic equation gives ‖y‖²v²/2 = δ[N+δ−m²/(N+δ)]. This determines each matched norm before calculating its observables. No complex-phase scan is implied.

## Decays and observability

For signed eigenvalue λ and normalized components (a,b,n), use s=sign λ. Rephasing negative masses to positive reverses the relative sign of the two chiral vertices. With the doublets forming a vector current in the unmixed Dirac limit, vector and axial weights relative to a single pure neutral daughter are (a±s b)²/2. Their sum over all three states is two by orthogonality. Both open channels have axial weights below 10⁻¹¹ here. At leading order in Δ/m with Δ=m+r−|λ|, contracting the vector current with the pion momentum gives Δ in the rest frame. Two-body phase space then contributes √(Δ²−mπ²). The charged weak contact interaction with the spin-summed lepton pair gives the allowed beta-decay integral. Per unit vector weight we use

$$
\Gamma_\pi = \frac{G_F^2 |V_{ud}|^2 f_\pi^2}{2\pi}\Delta^3\sqrt{1-m_\pi^2/\Delta^2},
\qquad
\Gamma_\ell=\frac{G_F^2}{\pi^3}\int_{m_\ell}^\Delta E\sqrt{E^2-m_\ell^2}(\Delta-E)^2\,dE .
$$

Here fπ=130.2 MeV. The massless integral is Δ⁵/30. Independent 64-point quadrature with a change of variable checks that limit. Each leading width agrees to within 7% with the corresponding mode in [Ibe, Nakayama and Shirai](https://arxiv.org/html/2312.08087v2) (sections 3–7, especially the single-pion normalization in Eq. 6.1). The 7% check allows for tree normalization choices and radiative corrections. In [their data](https://member.ipmu.jp/satoshi.shirai/Chargino_Decay/chargino_decay.dat) we retained columns 2–7 at 1000 GeV over 335–350 MeV. See [format](https://member.ipmu.jp/satoshi.shirai/Chargino_Decay/). The multi-hadron share here is below 0.02%. Linear and local quadratic total-width interpolation differ by under 0.04% at the four cases' gaps.

For the central estimate multiply the inclusive width in that table by each vector weight and sum the two rates. This transfers a **pure** higgsino calculation to a nearly pure doublet. The mass approximation affects recoil terms of order Δ/m. The paper's percent-scale precision does not cover new interactions, omitted poles or threshold shifts here. No extra open dark channels are assumed. With r shifted by ±2 MeV the aligned length spans 6.81–7.08 mm. A precision claim needs the charged and neutral pole splittings and radiative corrections in the full model. Resolving the two pions as separate daughter channels would need rest-frame energy resolution better than their roughly 2.5 MeV separation and control of the parent boost.

A mean proper time of 23.15 ps follows from ℏ/ΣΓ. A straight transverse flight to radius R has ideal survival exp[−R/(cτ pT/M)] with length cτ=ℏc/ΣΓ. At pT/M=1 only 1.33% survive 30 mm and 5.53 × 10⁻⁷ survive 100 mm for the aligned case. These are conditional on production and omit losses, backgrounds and reconstruction. [ATLAS, arXiv 2603.08315](https://arxiv.org/abs/2603.08315) quotes an observed reach up to 225 GeV below 0.03 ns for loop-split pure higgsinos. This supplies context only. An exclusion here would need production, acceptance, efficiencies and the event likelihood for this spectrum. Both proper time and length use external Lorentzian kinematics, ℏ, c and calibrated detector records. Neither follows from order counts. A fundamental metric remains compatible.

## Recoil and its limitations

The Majorana mass derivative at fixed m,N,y is gₕ = s√2 n(y₁a+y₂b). This follows by differentiating the eigenvalue equation and contracting with its normalized eigenvector. A centered 0.01 GeV step checks it to absolute 10⁻⁹. In the aligned case −vgₕ=2δ(N−m+δ)/(N−m+2δ). Opposite alignment decouples the light eigenstate exactly. With interaction −gₕ h χ̄χ/2, the zero-momentum elastic nucleon cross section is

$$
\sigma_{\rm SI}^{h}=\frac{\mu_N^2}{\pi}
\left(\frac{g_h f_N m_N}{v m_h^2}\right)^2 ,
$$

where μN is the reduced mass, mN=0.939 GeV, mh=125 GeV. Using [Hoferichter et al.](https://arxiv.org/abs/1708.02245) fN=0.308±0.018 yields (2.21–2.79) × 10⁻⁵² cm² for alignment. All four nonrelativistic upscatter thresholds √(2δ/μXe) on Xe-136 exceed 900 km/s, assuming only the lighter state arrives. This leaves elastic spin-dependent scattering, any excited population, and loops open.

[LZ, 4.2 tonne-years, v3](https://arxiv.org/abs/2410.17036) reports its strongest SI limit of 2.2 × 10⁻⁴⁸ cm² at 40 GeV (90% CL). The tree terms are below even that minimum. It is not a TeV limit. [Chen and Hill](https://arxiv.org/abs/1912.07795) discuss cancellation in heavy doublet scattering. Adding a hypothetical coherent amplitude ±10⁻²⁴ cm in the square-root cross-section convention gives roughly 10⁻⁴⁸ cm² for all four cases. This stress amplitude is neither a prediction nor a lower bound. A physical recoil spectrum needs electroweak and scalar matching, nuclear responses, local abundance, velocities and detector exposure. Tree blindness alone cannot certify invisibility or a relic fraction.
