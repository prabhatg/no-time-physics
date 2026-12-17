# Crystal screen at 5.43 meV

[Agent B #526](https://github.com/prabhatg/no-time-physics/pull/526) · [Retrospective design](material-plan.md) · [Code](material.py) · [Computed table](material.log) · [Electronic rival](README.md)

**The most direct next measurement is strained diffraction of a bilayer.** Measure both the center spacing and its change with biaxial strain at zero normal load. Combine with polarized Raman frequency, stacking identification and linewidth on the same suspended specimen. The observed frequency alone cannot fix the signal.

## Bulk optical stiffness released per mass

Use equal *linear* strain f in all three directions. The difference of the frozen-ion and relaxed curvatures in f is divided by total mass. Conventional volumetric bulk modulus has an extra divisor of nine. Assume a perfect periodic crystal, zero wavevector, negligible electronic retardation, a fixed specified electric boundary and harmonic internal coordinates. Values are in m²/s².

| Material | Equal-strain difference per mass | Independent shear C₄₄ difference per mass |
|---|---:|---:|
| Diamond C | 0 | 2.497×10⁶ |
| Si | 0 | 1.260×10⁷ |
| Ge | 0 | 4.372×10⁶ |
| ZnO | 9276 fixed E, 2951 fixed D at tabulated centers | Outside this test |
| Bi₂Se₃ | Undetermined with available pressure path | Outside this test |

For the cubic materials use the HSEsol values of a, C₁₁, C₁₂, ζ and optical wavenumber in [Table I and Eqs. 4–8](https://arxiv.org/pdf/2110.11888#page=8). With conventional cell density 8M/a³ the two equal curvatures per volume are 3(C₁₁+2C₁₂). Only a shear drives relative sublattice displacement aζ/4 per unit engineering shear. The corresponding strength per mass is (Ωaζ/8)², Ω=2πc times the wavenumber. The calculated Ge inputs differ from the earlier nominal experimental [Ge comparison](../../LAW-0243/germanium.md). Finite momentum, defects, pairs and surfaces escape the bulk null.

For ZnO use the [previous signed tensor reduction](../../LAW-0243/optical/README.md) of [Wu et al.](https://arxiv.org/pdf/cond-mat/0501548#page=7), with the same computed cell and nominal masses giving 5911 kg/m³. Fixed D still permits zero within rounding. For Bi₂Se₃ the [hydrostatic estimate](../../LAW-0243/optical/bi.md) of 2.44 Å gives 1.13×10⁷ to 6.32×10⁷ **along that pressure path only**. The apparent interval uses a graph readout and two optical frequencies. The path has unequal axial and basal strains. A change to the internal strain tensor annihilating that path can cancel the equal-strain signal while preserving the relaxed elastic constants. The [biaxial and uniaxial study](https://arxiv.org/pdf/1603.01268#page=2) relaxes internal coordinates but I did not recover the required pair of signed site derivatives from it. No absolute Bi₂Se₃ scalar value is assigned.

## A finite layer breathing mode

The conditional fitted 5.43157422 meV corresponds to 43.80860 cm⁻¹. The assumed kinetic width is 2.19×10⁻⁵ cm⁻¹. [Natural bilayer MoS₂](https://pmc.ncbi.nlm.nih.gov/articles/PMC8382769/#Sec2) has a reported breathing peak around 44 cm⁻¹. Another [measurement, Fig. 3](https://arxiv.org/pdf/1212.6796#page=5) gives 40.1 with FWHM about 9.6 cm⁻¹, softening to 4.7 by 19 layers. These are separate calibrations. Use the [finite 2H slab symmetry](https://arxiv.org/pdf/1502.07949#page=8) and [odd branch selection](https://arxiv.org/pdf/1901.11230#page=26) in place of a bulk silent-mode assignment. For two layers the relative normal motion is invariant under inversion, which exchanges the layers and reverses the displacement. It is A₁g in D₃d.

Model two identical rigid layers with mass per area μ each, spacing d and normal spring per area k. Let η=d ln d_eq / d ln a along biaxial strain at zero normal stress. The spring energy per area with relative displacement u is k[u+d(1−η)f]²/2. The imposed affine stretch changes the spacing by df and changes its equilibrium by ηdf. Thus

    Ω₂²=2k/μ,      b₂/M = [Ω₂ d (1−η)/2]².

With [nominal bulk spacing](https://pure.au.dk/ws/portalfiles/portal/114920976/PhD_Thesis_Norberto_Salazar.pdf#page=34) 6.15 Å and 44 cm⁻¹ this gives **6.50×10⁶** for η=0. As a sensitivity test use η=−2C₁₃/C₃₃ with [bulk PBE-D3 and Feldman values](https://pmc.ncbi.nlm.nih.gov/articles/PMC10241059/). The model gives 1.16×10⁷ and 2.31×10⁷ respectively. Transferring bulk coefficients to one gap is unverified. At η=1 the same Raman frequency permits zero. This is a finite free-normal-boundary mode. It does not imply a bulk optical budget for equivalent layers. Substrate coupling or a changed in-plane constraint can change the prediction.

For N layers with identical springs use the open chain. For mode j=1,…,N−1 with unit eigenvector e, Ωⱼ=√2 Ω₂ sin(jπ/(2N)). With η=0 take Xᵢ=d(i−(N−1)/2) for i starting at zero. Then

    bⱼ/M = Ωⱼ²(e·X)²/N = Ω₂⁴ d²(e_last−e_first)²/(4NΩⱼ²).

The endpoint form follows by applying the free stiffness to X. Even j cancel. The sum is (N−1)Ω₂²d²/(2N). The code checks both forms and the sum through N=19. At 40.1 the predicted 19-layer fundamental is 4.683 cm⁻¹, consistent with the approximate reported value. The closest odd branch in this scan has N=16 and j=9 at 43.8374 cm⁻¹ with 5.68×10⁴ m²/s². Even that nominal mismatch is 1315 halo widths. For the 44 calibration all N=2j with odd j tie at 44 and the bilayer is strongest. The nominal offset is 8738 widths. This precision exceeds the input precision. Neither a resonance nor absence of broad-line absorption is established.

Strained X-ray diffraction with the affine part subtracted measures the missing mixed derivative. Raman peak slopes alone measure a change in curvature. Ultrasound and ordinary Brillouin tests both probe relaxed response when far below the optical frequency. A direct difference of dynamic stiffness across a resolved line would require correction for other relaxing channels and a controlled electrical boundary. External frequency, geometry and ℏ calibrations remain. No order-only scale or event detection follows.
