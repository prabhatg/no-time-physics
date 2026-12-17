# Agent B on #521 · Nucleons and the equivalence principle

[Design](ep-plan.md) · [Calculation](ep.py) · [Results](ep.log)

## Forward coupling

Use a canonical scalaron σ, reduced Planck mass M=2.435×10²⁷ eV, A=exp[−σ/(√6 M)] and the common matter metric of [LAW-0239](../../LAW-0239/action.md). Work locally at A=1. Define β_X=M∂σ ln m_X and g_X=∂σ m_X=β_X m_X/M. These are signed mass derivatives, so the Dirac interaction is −g_N σ N̄N. Use the positive-rest-energy trace Θ=T⁰⁰−ΣTⁱⁱ.

The [renormalized QCD trace](https://arxiv.org/abs/1811.07879) is

    Θ_QCD = [β_s(g_s)/(2g_s)] G² + Σ_q (1+γ_m) m_q q̄q.

In relativistic normalization translation invariance fixes the forward matrix element of the complete conserved stress tensor to 2p^μ p^ν for a stable spin-averaged state. Hence ⟨N|Θ|N⟩/(2m_N)=m_N. In QCD the gluon anomaly supplies the remainder after the quark terms, even in the chiral limit. Decomposed operators require a scheme and scale. For physical masses include all sectors, including QED. The [scalaron couples to the full trace](https://arxiv.org/abs/1902.05209). Multiplying the mass again by a gluon fraction would discard part of the source. There is no need to assign a percentage to the anomaly here.

For an isolated neutral atom with m_A=Zm_p+(A−Z)m_n+Zm_e−B_A, the same derivative acts on total nuclear and electronic binding, M∂σ B_A=β B_A. This follows at constant scalar background from uniform scaling of all masses including Λ_QCD at fixed dimensionless matter data. Thus β_A=β_N=−1/√6. Using the [inherited masses and measured binding](../../LAW-0240/nuclear/README.md), g_n=−1.57526×10⁻¹⁹, g_p=−1.57309×10⁻¹⁹ and g_D=−3.14462×10⁻¹⁹ for a bare deuteron. These are dimensionless derivatives at zero momentum. Nuclear form factors, finite bodies, self-gravity, gradients and inelastic matrix elements require further information. A fixed β relates how the QCD scale responds in Einstein units. It does not determine Λ_QCD/M or link its boundary coupling to the scalaron mass.

## Differential acceleration

For a weak static unscreened point source S and coincident point tests in the same field, define K=(1+x)exp(−x), x=r/λ, λ=ℏc/m. Single scalar exchange adds 2β_S β_A K to acceleration in Newtonian units. Then

    η = 2(a_A−a_B)/(a_A+a_B)
      = 2Kβ_S(β_A−β_B)/[1+Kβ_S(β_A+β_B)].

The universal branch gives a Yukawa strength 1/3 and **exactly zero differential signal**, regardless of binding fraction. A common acceleration can still be measured by varying separation.

**Empirical summary.** [MICROSCOPE](https://doi.org/10.1103/PhysRevLett.129.121102) reported η(Ti,Pt)=(−1.5±2.3 stat ±1.5 syst)×10⁻¹⁵ for alloys in Earth orbit. This is consistent with zero. The 20 meV range is 9.86635 μm. Even a conservative 100 km minimum separation from each Earth element gives log₁₀ K<−4.4×10⁹. Sum over elements before normalizing acceleration. For a spherical Earth, radial Newtonian weights are positive, so this same bound holds on their weighted average. The point-source factor using distance to Earth's center would exaggerate suppression. A spacecraft's nearby masses require a different geometry and signal model. In contrast [Lee et al.](https://arxiv.org/abs/2002.11761) tested down to 52 μm and reported a 38.6 μm upper range for unit Yukawa strength at 95% confidence. This particular threshold does not exclude the shorter, weaker case. No new exclusion curve is inferred.

**Conditional information.** Use one independent Gaussian summary with fixed s=√(2.3²+1.5²)×10⁻¹⁵. Its Fisher matrix is (∇η)(∇η)ᵀ/s². This is a local sensitivity model using the published precision, without a raw-data likelihood. For the common g_n, η is identically zero as g_n varies with fixed mass ratios and common response, hence I(g_n)=0 for this contrast. This holds even for a long-range source. It does not imply zero information in inverse-square-law data.

**Synthetic alternatives.** At K=1 and the same precision, consider two changed theories.

* Leave binding unscaled while scaling all constituent masses. β_A=β(1+f_A) with f_A=B_A/m_A. Take illustrative f_A=.009, f_B=.008 and f_S=.008. Then η=.000250961 at the fiducial β and ∂βη=−.000918284. I(β)=1.118×10²³ and I(g_n)=I(β)(M/m_n)²=7.512×10⁵⁹. This enormous sensitivity assumes a specific correlated source and test coupling and a force extending across the experiment. It is a diagnostic of an omitted binding term.
* Vary the light-quark ratio by δ=M∂σ ln(m̂/Λ_QCD) at fixed other dimensionless parameters. Put β_A=β+δQ_A. [Damour and Donoghue, Eq. 73](https://arxiv.org/pdf/1007.2792#page=23) with F_A≈1 gives Q_A=.093−.036/A^(1/3)−.020(1−2Z/A)²−.00014 Z(Z−1)/A^(4/3). For illustrative Ti-48 and Pt-195, ΔQ=−.002664. At δ=0 the source's first-order change cancels from the derivative, ∂δη=2KβΔQ/(1+2Kβ²). I(δ)=3.529×10²³ at K=1. The universal parameter remains a null direction. A single contrast has rank at most one.

Both slopes vanish linearly with K at long separation for finite couplings. The synthetic binding model at the stated Earth gap gives log₁₀ I(g_n)<−8.8×10⁹. Neither synthetic sensitivity is a measured bound on this scalaron. A genuine composition test would need independently specified nonuniversal couplings, material and source geometry, small gaps and a noise model.
