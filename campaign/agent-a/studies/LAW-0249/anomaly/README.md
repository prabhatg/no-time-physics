# Can a larger reaction network evade electroweak screening?

**Conditional result.** For a fixed equilibrium plasma, any symmetric Markov relaxation network in which the field bias is the change of a linear combination of charges obeys

    Υ(ω) ≤ ω cᵀχ c / (2 f²),    ω>0.

Here Υ is the in-phase friction on the field velocity and c assigns a unit bias to each driven winding. This result permits arbitrary reaction rates and slow spectator charges. For the symmetric Standard Model at leading order the optimized charge cost is 4T²/79. At f≥T and ω=√6 H₀ the bound is .06202 H₀. Even a fast lepton-only drain leaves an upper bound of .08248 H₀. Both miss the .3 H₀ diagnostic. A second anomaly with different bias per charge, or an independent reaction removing all screening combinations, changes the result.

[Protocol](protocol.md) · [Network extension](extension.md) · [Lean](Anomaly.lean) · [Axioms](Anomaly.log) · [Checks](check.py) · [Log](check.log)

## Winding convention and normalization

This independent audit received the proposed parent current and the LAW-0248 benchmark, and uses an independent weak coupling .0338. Set v=φ̇/f and define Γ by the zero-bias variance of the winding change per volume and time with chemical feedback switched off. Write Λ=Γ/(2T). In a symmetric random walk the forward and backward event intensities are Γ/2 each, so detailed balance gives J=Λ(v−μ) to first order. The same result follows from the Einstein relation. For a cell of physical volume V the bare white current noise has two-sided power Γ/V. The sign convention is a positive field energy loss vJ. We take the normalization of φ times the topological charge density such that one unit winding receives bias v.

Three identical generations give ΔB=ΔL=3 per winding. In a symmetric massless plasma use common chemical potentials q, l and h for quark doublets, lepton doublets and Higgs. Fast Yukawa equilibrium gives right-handed potentials q+h, q−h and l−h. A Weyl degree of freedom contributes T²μ/6 to its linearized number asymmetry and a complex boson twice as much. Hypercharge neutrality and B=L=3n give

    6q+14h−6l=0,   2q=3n/T²,   3l−h=6n/T².
    μ=9q+3l=(79/4)n/T²,   χ_w=n/μ=4T²/79.

The independent quadratic free-energy check sums the multiplicities and gives n²/(2χ_w). Hence γ=Λ/χ_w=(79/8)Γ/T³. This agrees with [Eijima, Shaposhnikov and Timiryasov, Eqs. 2.3–2.6](https://arxiv.org/pdf/1709.07834#page=4), whose broken-phase factor is 9(869+333x²)/(792+306x²), x=Higgs expectation value divided by T. The 39/2 coefficient used as an illustrative rate in [LAW-0248](../../LAW-0248/tests.md) cannot be inserted unchanged with this variance and these spectator constraints. Neglecting h in B=L yields μ=39n/(2T²), hence 39/4 with the variance mobility. Counting a *one-way* equilibrium rate Γ/2 instead gives 39/2 multiplying that one-way rate. These approximations explain the size of the discrepancy without identifying the convention of every published washout calculation. The previous bias diagnostic was a proxy.

## Why screening survives slow spectators

Let S map reaction currents j to changes of charge densities b, let χ be the positive susceptibility matrix on the neutral subspace, and assume

    j=D(e v−Sᵀχ⁻¹ b),    ḃ=S j,     field power loss=v eᵀ j,

where D is real symmetric positive semidefinite at fixed T. If e=Sᵀc then the power loss is the time derivative of bᵀχ⁻¹b/2 plus the nonnegative quadratic dissipation in the reaction forces. For a unit harmonic drive exp(iωt) define z=χ⁻¹/² b=X+iY, C=χ¹/²c, M=χ⁻¹/² S D Sᵀχ⁻¹/². Then

    M(C−X)=−ωY,    M Y=−ωX,
    C·X=‖X‖²+‖Y‖²,   Re(eᵀ j)=−ω C·Y ≤ ω ‖C‖²/2.

The equality uses symmetry and the bound follows by adding the squares of 2X−C and 2Y+C. [Lean](Anomaly.lean) proves these identities and the bound for arbitrary real inner-product spaces under the two displayed harmonic equations and symmetry. Dividing by f² converts from v to velocity. The reduction from a plasma to this Markov model is conditional. Memory, propagating reactive modes, expansion and time-varying susceptibilities are outside this stationary theorem.

At leading order the unconstrained (B,L,Y_hypercharge) susceptibility in units of T² has diagonal (2/3,3/2,11/6), off-diagonal entries (0,1/3,−1) in BL,BY,LY order. Its Schur complement on the neutral subspace gives χ_BL/T² with diagonal (20/33,21/22) and off-diagonal 2/11. Provided other reactions conserve B and L, choose c=(x,1/3−x). Then

    cᵀχ_BL c /T² = 4/79 + (79x−17)²/5214.

Thus slow Yukawa equilibration can alter the response spectrum while preserving the optimized cap. Extra exactly conserved neutral constraints can decrease the charge variance. With new charge carriers recompute χ. If other reactions violate L only, c=(1/3,0) still gives a cap with coefficient 20/297. Even extremely rapid ΔL transitions alone leave baryon screening. If an undriven reaction instead changes B and L by one each, c_B+c_L must be both 1/3 and zero. The bound then need not apply. A second channel driven with the *same* bias per unit charge preserves it. Opposite drives per unit charge are a possible escape. A pure gauge sector without fermionic storage is another limit. See [Drewes and Zell](https://arxiv.org/abs/2312.13739), especially the discussion of additional gauge interactions in §3.2.

## Heat, noise and thermalization

For one winding coordinate allow a second relaxation d≥0 with equilibrium fluctuations. At fixed temperature

    J=Λ(v−μ)+ξ,   ṅ=J−d n+η,   μ=n/χ_w.
    vJ_mean-field = d(n²/2χ_w)/dt + Λ(v−μ)² + dχ_w μ².

The last line is deterministic. The decay of stored charge produces heat. For independent white noises ξ,η with two-sided powers 2TΛ/V and 2Tdχ_w/V, eliminating n gives

    K=J/v=Λ(d+iω)/(γ+d+iω)    in mean response,
    Re K = Λ [d(γ+d)+ω²]/[(γ+d)²+ω²],
    S_J = (2TΛ/V) [d²+ω²+γd]/[(γ+d)²+ω²] = 2T Re K/V.

Thus the noise driving φ has power 2TΥ/V. Keeping bare white noise after suppressing friction violates fluctuation–dissipation. At d=0 the DC dissipative current vanishes and charge fluctuations have equilibrium variance Tχ_w/V. At d=γ an independent drain restores half the bare DC friction. The time constant 1/(γ+d) is a charge relaxation time. It gives no independent proof of kinetic thermalization or of a bath forming from zero seed. The bath frame, temperature, physical frequency and volume are inputs. No duration or length follows from winding counts alone. A fundamental metric with the same records remains possible.

## Quantitative comparison and experimental tests

At T=200 GeV take [D’Onofrio, Rummukainen and Tranberg](https://arxiv.org/abs/1404.3565) Γ/T⁴=(18±3)α_w⁵ at α_w=.0338. The central γ=.0015683 GeV is 2.94×10⁹ H₀ for H₀=.533486 meV. For ω=√6 H₀ the single-mode screened-to-bare ratio is 6.94×10⁻¹⁹. At ω=5 meV it is 1.02×10⁻¹⁷. A lattice or transport calculation of the driven current spectral density could distinguish screened and unscreened response. The quoted 17% uncertainty is on bare diffusion. It provides no measured sensitivity to this frequency-dependent ratio. At 5 meV the optimized cap at f=T is .23728 H₀, while the L-only cap .31557 H₀ no longer excludes .3 by itself.

For kinetic density (1500 GeV)⁴/2 the linear-bias diagnostic requires f≥112500 GeV. At that boundary the optimized cap at √6 H₀ drops to 1.96×10⁻⁷ H₀. Actual central one-mode friction drops from 470 H₀ bare to 3.27×10⁻¹⁶ H₀. Smaller f entries in the [log](check.log) concern small-signal response only. A DC aligned drain yielding .3 H₀ at this f needs d≈1.00×10⁻⁶ GeV. As an exploratory dimensional test, d=T⁵/Λ_B⁴ corresponds to Λ_B≈23.8 TeV. A generic unsuppressed [first-generation dimension-six proton-decay operator](https://arxiv.org/pdf/1909.05853#page=2) instead faces a scale of order 10¹⁵ GeV, about 4.2×10¹⁰ times higher. [Super-Kamiokande](https://arxiv.org/abs/2010.16098) quotes τ/B(p→e⁺π⁰)>2.4×10³⁴ years at 90% confidence. This dimensional screen assumes order-one coefficients and favorable charge alignment across flavours. Protected flavour, hidden sectors or temperature-dependent operators need their own transport and low-energy matching.

For a static equilibrium bias with d=0 the ratio B/s=.003244 v/T at g_s=106.75. The [reference cosmic value](https://doi.org/10.1103/PhysRevD.100.063537) 8.7×10⁻¹¹ would require v/T≈2.68×10⁻⁸ if frozen there without dilution. A .1 bias would exceed the yield by 3.73 million times. Actual sphaleron freeze-out, oscillatory phase and entropy changes preclude treating this as a cosmological prediction. All these comparisons are conditional, with no fitted probability model.

Run `bash replay.sh` or `bash replay.sh --skip-lean` using the parent environment. Six Lean results, nine Z3 exclusions, two witnesses, and Arb calculations at 128 and 192 bits check the specified algebra and numerical comparisons. The initial diagnostic cap 1.6×10⁻⁹ on single-mode Υ/H failed at 5 meV for coefficient 15 and f=T, yielding 1.816×10⁻⁹. The replay uses an outward cap 1.82×10⁻⁹ for the enumerated points. This leaves the frozen .3 test unchanged.
