# Additional cross-sector checks

[Plan](bridge-plan.md) · [Arb and Z3](bridge.log) · [Current extension](current-plan.md) · [Current checks](current.log) · [Heavy loop](loop/README.md) · [Collider audit](../LAW-0212/lhc/README.md)

## A source for the two-form

**Analytical construction and Z3 checks.** The finite-η towers supply a direct fundamental −ηF²/4 in soft canonical normalization. η=.01 exceeds πα/4=.00573132727, the unit-charge spinless stability floor. This floor does not settle relativistic spin stability. The zero-η calibration is retained only as a control.

Separately, couple a two-form B to a closed oriented string history Σ with S_int=g∫Σ B. Distributionally J^{μν}(x)=g∫Σ dX^μ∧dX^ν δ⁴(x−X). Under B→B+dΛ the variation is g∫∂Σ Λ=0, so ∂_μ J^{μν}=0 in the weak sense. This current may coexist with B∧dA for a smooth one-form A on a spacetime without a boundary, since d²A=0. For a chain of oriented tetrahedra set J=∂₃T. [Z3](current.py) checks ∂₂J=0 for arbitrary real weights on all 35 tetrahedra with seven vertices and arbitrary gauge shifts on links. Removing a face allows nonzero variation. This is a combinatorial example, independent of the order generator.

A second example with explicit transverse spectral support is J^{μν}=g ε^{μνρσ}∂_ρV_σ for a free massive vector. Commuting derivatives gives conservation. Project a Euclidean momentum onto one axis. Each transverse two-form polarization then couples to a transverse vector amplitude of magnitude g√Q. Its current covariance is g²Q/(Q+m_V²), up to contact conventions. This supplies a possible positive weight after removing Q. The choice of vector masses and residues to realize [the old K_B](../LAW-0211/matrix/README.md), mixing phases and extra gravitational stress remains an independent hypothesis. Neither example derives η or supplies an uncounted free sector in the scale proof.

## Collider data

**External observations with conditional numerical comparison.** The [full comparison](../LAW-0212/lhc/README.md) keeps the former 99% induction ceiling of 127.67 GeV distinct from experimental confidence levels. In the 101–127.67 GeV band, [CMS, Tables 7–8 and Figs. 8f and 10f](https://arxiv.org/pdf/1305.0491) excludes the detector-stable benchmark of a unit-charge Dirac singlet produced by Drell–Yan γ/Z exchange (574 GeV lower limit) and the direct long-lived stau benchmark (339 GeV). At 126 GeV the latter's observed upper cross section is .16 times the model. [CMS at 13 TeV](https://arxiv.org/pdf/1609.08382) also gives 550 GeV for the unit-charge fermion. Do not transfer a lower limit to a region outside simulated coverage.

For prompt singlets with muon-only mixing [ATLAS](https://arxiv.org/pdf/1506.01291) removes 114–127.67 GeV. The electron-only quoted range starts at 129. [Compressed smuons](https://arxiv.org/pdf/2503.17186#page=34) test the band for the specified left/right production and bino splitting 30–40 GeV. Weak representation, form factors, lifetime and branching fractions matter. There is no model-independent exclusion. The new 91-group fit changes the spectrum behind the ceiling and sits far above this mass band. Its extra rows have no derived production or relic history.

## Triplet measurement

**Certified heavy-loop component only.** [Explicit determinant expansion, polarization sum and phase-space integral](loop/README.md) are carried unchanged from LAW-0212 and replayed. Put A=−(π²−29/3)/[3(π²−9)]. A single charged Dirac contributes 11/15 of the degenerate charged group by comparing c+d/4. The 91-group example adds

    ΔΓ_o/Γ_tree=(α/π) A [18(m_e/M₁)⁴+(51+11/15)(m_e/M₂)⁴] ≈ −4.689×10⁻⁷⁶.

[Arb](bridge.py) uses outward mass boxes at leading order. This is the contribution of the new fields only with a minimal local heavy determinant. The two-point filter does not specify the four-point regulator. An electron at M=m_e is outside this expansion. The full triplet coefficient and radiative corrections remain open.

## Differential free fall

**Prospective Z3 sensitivity, no measured ξ bound.** Keep the [scalar mass-squared shift ξℛ](../LAW-0211/metric/README.md) and use a weak static source, sign convention ℛ=2∇²Φ. For a sinusoidal component with nonzero acceleration and wavenumber k, ℛ=−2k²Φ. The force correction per mass −ξ∇ℛ/(2m²) changes the acceleration factor to 1−ξ(k/m)². Assume two elementary probes of mass m and 2m with the same ξ, only that component, negligible back reaction and common readout. Then

    η_fall=2(a₁−a₂)/(a₁+a₂)=−3z/[4(1−5z/8)],  z=ξ(k/m)².

For k/m=10⁻⁶, positive mean and a stipulated |η_fall|≤10⁻¹³, [Z3](bridge.log) excludes |ξ|≥.133334 and allows both ±.133333 in the stated leading model. The mode would require a controlled matter gradient. The ideal vacuum exterior instead has ∇ℛ=0 even with tides. [MICROSCOPE](https://arxiv.org/pdf/2209.15487#page=5) reports Ti/Pt (−1.5±2.3 stat ±1.5 syst)×10⁻¹⁵. Substituting this into the hypothetical bound would assume a Ricci gradient and composite matrix elements that the calculation lacks. Neither this test nor the loop derives duration or distance.
