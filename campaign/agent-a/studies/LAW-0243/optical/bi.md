# Which bismuth chalcogenide is closer to 20 meV?

[Agent B #524](https://github.com/prabhatg/no-time-physics/pull/524) · [Protocol](bi-plan.md) · [Evaluator](bi.py) · [Results](bi.log)

**Bi₂Se₃ is closer than Bi₂Te₃.** The mixed crystal Bi₂Se₁.₅Te₁.₅ is closer still in the same [Raman study, Table 2](https://arxiv.org/pdf/2008.11412#page=9). Frequency selection does not measure trace strength. The upper fully symmetric lines in the two centrosymmetric parent crystals are Raman active. Their linear polar response vanishes by inversion, unlike [wurtzite ZnO](README.md). A disordered alloy needs separate local symmetry and mode analysis.

## Conditional signal and linewidth

For a projected internal relaxation length ℓ per unit equal linear strain, normalized by the square root of cell mass, b_j/M_cell=Ω_j² ℓ². To make the comparison useful without assigning an unknown length, quote rates **per squared ångström**. Take the parent flat kinetic band of width W=m×10⁻⁶/2 centered at m+1.5W and use the measured Raman FWHM as a trial homogeneous Lorentzian width 2h. Integrate the full-line profile over [m+W,m+2W]. The area is the difference of the endpoint arctangents divided by π. Multiply by .00507607 times (Ω_j ℓ/5000 m s⁻¹)² with ℓ=1 Å. Here ℏΩ_j=hc ν_j. This uses the ideal unit efficiency and local density from [LAW-0242](../../LAW-0242/spectrum.md).

| Sample | Upper line cm⁻¹ | Energy meV | Width cm⁻¹ | b_j/M for 1 Å in m²/s² | Tags per kg year for 1 Å |
|---|---:|---:|---:|---:|---:|
| Bi₂Se₃ | 173±1 | 21.449 | 19.65 | 1.062×10⁷ | 2.33×10⁻⁹ |
| Bi₂Te₃ | 134±1 | 16.614 | 13.96 | 6.371×10⁶ | 2.92×10⁻¹⁰ |
| Bi₂Se₁.₅Te₁.₅ | 161±1 | 19.961 | 28.19 | 9.197×10⁶ | 3.40×10⁻⁹ |

The central lines all miss the band in a delta-line model, including the alloy. Its frequency uncertainty spans the target. Instrumental broadening, disorder, sample temperature, the phonon self-energy, off-shell vertex, and the difference between optical scattering and gravitational absorption can all change these rates. This is a sensitivity calculation. The table does not establish that an individual line has nonzero ℓ. An eigenfrequency or its pressure derivative concerns the Hessian or its derivative, whereas force under strain is a mixed displacement–strain derivative. An optical Raman derivative of polarizability is another independent quantity.

## What published pressure data can supply

For an axial site at conventional fractional coordinate z, the nonaffine derivative is c dz/df along a specified strain path, where c is the initial hexagonal length, f=(2ε_a+ε_c)/3 and ε_a,ε_c are relative lattice changes. This removes the affine displacement z dc/df. Changing the periodic image adds a constant to z and does not change this derivative. Each pair of opposite sites moves with opposite signs and the inversion center is fixed. Let p and q be derivatives for Bi and the outer chalcogen X. For a harmonic linearization with the two A₁g modes spanning those displacements,

    L² = [2 M_Bi p² + 2 M_X q²] / [2 M_Bi + 3 M_X] = ℓ₁²+ℓ₂².
    Ω₁² L² ≤ (b₁+b₂)/M_cell ≤ Ω₂² L²,      0 ≤ b₂/M_cell ≤ Ω₂² L².

These bounds apply to that **particular path**. The following illustrative evaluations combine finite pressure differences with the ambient Raman frequencies 73,173 or 62,134 cm⁻¹. They are conditional on extrapolating the slopes and ignoring changes in frequencies and mode shapes. They are not rigorous material intervals.

* **Bi₂Se₃.** Read the first-principles hydrostatic curves in [Fig. 3, p.15](https://arxiv.org/pdf/1602.05854#page=15) approximately at 0 and 2 GPa. Interpret the three distances as nearest-neighbor lengths for outer Se–Bi, central Se–Bi and adjacent outer Se across the gap. At each pressure use projected lateral offset a/√3 for each bond and vertical heights h_i=√(d_i²−a²/3). Solve c=3(2h₁+2h₂+h₃) using the plotted c/a. The fractional heights are h₂/c and (h₁+h₂)/c. The resulting uncompressed a=4.186 Å and c=29.171 Å compare to 4.143 and 28.636 quoted experimental values on p.5. The path has ε_a≈−.01529 and ε_c≈−.02009. This reconstruction gives L≈2.44 Å, hence a pair strength per mass of 1.13×10⁷ to 6.32×10⁷ m²/s² along this path. Varying each readout by ±.005 in its plotted units gives sampled corner extrema 1.77–3.30 Å. Treating the gap as a vertical distance instead gives 1.77 Å centrally and a less consistent lattice. These checks illustrate sensitivity, without asserting graphical precision or a unique geometric reduction.
* **Bi₂Te₃.** Use [Zhang et al., Table 1](https://uhp.iphy.ac.cn/article_list/2017_articles/ZhangJL_PB.pdf#page=3) Rietveld coordinates. Between 1 and 3 GPa, ε_a≈−.01420 and ε_c≈−.00961. The two site slopes give L≈.368 Å and the path interval 1.84×10⁵ to 8.61×10⁵ m²/s². Changing the upper pressure to 2 or 4 GPa gives 1.42 or 2.96 Å. The changes in z are small, and differentiating this table is unstable.

## Why these paths cannot determine the scalar result

Hydrostatic stress produces unequal strains in the two directions. A scalar dilation corresponds to (1,1) in (ε_a, ε_c). At a calibrated pressure slope (A,C) with A≠C, the two derivatives of any internal coordinate can be shifted by λ(C,−A) without changing its measured pressure slope. Its scalar derivative changes by λ(C−A). In particular there is an exact null rival. A mechanical realization with the same relaxed elastic energy and zone-center force matrix K uses

    U=½ εᵀ C_rel ε + ½(u−Pε)ᵀ K (u−Pε).

Changing P by that shift leaves the relaxed stiffness and the pressure path unchanged while changing clamped stiffness. Independent measured clamped stiffness would further constrain these rivals. [Z3](bi.log) checks the rank example. Multiple finite pressures sample a curve rather than independent directions at one state. Even a smooth extension from the entire pressure curve need not determine the transverse derivative.

A decisive test would refine both internal positions at positive and negative controlled **equal** strain, then project onto the measured mass-normalized A₁g eigenvectors, or determine two independent strain derivatives at the same reference state. No reliable absolute trace rate for these materials follows from the sampled tables. Both the Raman clock scale and diffraction lengths are externally calibrated. Order-based emergence of either remains open, and a same-record metric remains possible.
