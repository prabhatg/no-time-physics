# LAW-0400 · Physical audit of the free-fall translation

A second reviewer received the question and earlier LAW context, independently checked the papers and constructed a countermodel before seeing the new likelihood code. This checks the physical interpretation of the published summaries. It does not reproduce the instrument or ephemeris fits.

**Scope of equivalence.** Under a field redefinition with local factor Ω, a tick count integrates ν dτ, so ν → ν/Ω cancels dτ → Ω dτ at each event. Likewise a rod count integrates proper length divided by local rod length. Ratios of integrated bare proper times along different paths need not be invariant. All apparatus, propagation and source terms have to transform together, including derivative terms for spatially varying Ω. A genuinely new universal scalar interaction can still change lensing or orbital dynamics with equal test-body accelerations. See [Dicke](https://doi.org/10.1103/PhysRev.125.2163) and [Faraoni and Nadeau](https://arxiv.org/abs/gr-qc/0612075).

**A rival that survives.** Let two materials have unequal responses qᵢ = ∂ ln mᵢ/∂u to a dimensionless scalar u. In a static weak field, expanding −∫ mᵢ(u)c² dτ gives acceleration −∇Φ − qᵢ c²∇u to leading order at low velocity. For a unit axis e toward the source, the signed Eötvös signal is

$$
\eta_{AB}\simeq(q_A-q_B)F_S,\qquad F_S=-c^2\,\mathbf e\cdot\nabla u/|\nabla\Phi|.
$$

A common change of units shifts both q's equally. A constant exterior u hides *any* difference. Even with a signal, rescaling an unknown source amplitude by t and the responses by 1/t leaves the product unchanged. For a supplied point-source profile u = βₛ Φ exp(−r/λ)/c², Φ = −GM/r, one obtains Fₛ = βₛ(1+r/λ)exp(−r/λ). Extended bodies require integrating over the source and projecting onto the instrument channel. At short range the terrestrial surface, satellite altitude and nearby terrain matter. A prescribed field neglects source recoil and field stress. A closed fifth-force model must include both.

**Measurement checks.** Signed values retain each paper's convention. Errors below are quoted at the summary level.

| Source and materials | Published result |
|---|---|
| [MICROSCOPE](https://arxiv.org/abs/2209.15487), Earth, Ti and Pt alloys | (−1.5 ± 2.3 statistical ± 1.5 systematic) × 10⁻¹⁵ |
| [Eöt-Wash, table 3](https://arxiv.org/pdf/1207.2442#page=11), Earth, Be–Ti and Be–Al | (+0.3 ± 1.8) and (−0.7 ± 1.3) × 10⁻¹³ |
| Same balances, Sun, same order | (−3.1 ± 4.7) and (−5.2 ± 4.0) × 10⁻¹³ |
| [INPOP17a lunar ranging, eqs. 5, 9 and 20](https://arxiv.org/pdf/1710.09167#page=8), Sun | corrected Δ_ESM = (−3.8 ± 7.1) × 10⁻¹⁴ |

Eöt-Wash used the projected terrestrial acceleration 0.0168 m/s². Applying another division by surface gravity would spoil that normalization. In the lunar fit use the authors' Earth-minus-Moon charge order in Eq. 20 despite the Moon-minus-Earth relative acceleration vector of Eq. 3. The fit also admits gravitational binding energy and Sun-dependent charges. Pooling all these rows as one common material contrast needs a separate model and covariance.

**Disposition.** A bound on |η| transfers to |Δξ| only with a calibrated nonzero source and a supplied material map such as Δq = C Δξ, giving |Δξ| ≤ η_limit/|C Fₛ| in that model. Composite mass sensitivities involve binding energy, and transition sensitivities involve level differences. See [Damour and Donoghue](https://arxiv.org/abs/1007.2792). The Higgs doublet has one curvature coefficient. Its constant vacuum contribution shifts the Einstein coefficient and supplies no exterior gradient. Even the direct local curvature shift of a free scalar vanishes in an ideal Ricci-flat exterior. A 125 GeV Higgs exchange has range about 1.6 × 10⁻¹⁸ m. Thus ξv²/M² is a coefficient scale. Treating it as η already postulates a new force and material response. No finite model-independent species bound follows here. A calibrated lab gradient with two different responses tests this last missing transfer in the analogue alone.
