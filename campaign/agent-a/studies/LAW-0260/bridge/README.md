# Does one common axion reheat the colder copy?

**Independent physical attack.** Gluon scattering alone can leave a cold copy nearly untouched even when visible axions scatter frequently. A thermally accessible **6 TeV carrier** changes this conclusion in a grey kinetic model. The change survives a low-momentum stress. A tenfold rate suppression restores low radiation. No measured likelihood or lower bound on the microscopic transfer is implied.

[Protocol](plan.md) · [Empty copy](seed.md) · [Carrier extension](threshold.md) · [Solver](hot.py) · [Runs](hot.log) · [Bounds](cap.log) · [Lean](Bridge.lean)

## One mediator, two heat capacities

Take comoving energy fractions V, W and U in visible, mirror and axion radiation. Assume internal equilibrium separately in each matter bath. Use g = 106.75 for both and T = TΣ initially, with total energy π²gT⁴/30, T ∝ 1/a and H = h T²/M, h = π√(g/90). Write x_i = V^(1/4), W^(1/4) respectively and y = gU. For constant degrees of freedom the bath temperatures are x_i T. For N = ln a and R_i = Γ_i/H, use

    y′ = Σ R_i (x_i⁴ − y),    (x_i⁴)′ = R_i (y − x_i⁴)/g.

Transfer conserves total energy by construction, vanishes in common equilibrium and increases thermal entropy since the flux has the sign of the temperature difference. The entropy statement assumes a thermal axion spectrum. In the resolved stress, propagate two comoving energy bins split at p = T. Give the lower bin its equilibrium weight from the integral of q³ exp(−q) up to q = 1/x_i, normalized by 6. The soft control places all released axions there and reduces its rate to .01, adjusting the hard rate to preserve the original energy average at x_i = 1. This is a sensitivity test of blocked soft interactions. Thermal masses and spectral widths have not been computed.

### A bound in the gluon limit

Use f² = M m_p and [Bouzoud and Ghiglieri, Eqs. 3.5–6](https://arxiv.org/pdf/2404.06113), Γ = k T_i³/f² with k = g_s⁶ ln(2.25/g_s²)/(64π⁵), g_s² = 4π × .06. This leading thermal benchmark uses a number rate as an energy rate. Define dL = k T dN/(h m_p). In the grey model y never exceeds Y = max(1,y₀) because its derivative at Y is nonpositive. For the mirror x,

    4g dx/dL = y − x⁴ ≤ Y,
    dy/dL ≤ 1 − (1 − Y/g)y.

The latter uses Σ x_i⁷ ≤ Σ x_i⁴ ≤ 1 and Σ x_i³ ≥ 1−Y/g. Hence 4g Δx ≤ min(LY,(L+y₀)/(1−Y/g)) for Y<g. Even complete prompt release at the parent energy ceiling gives L < 4.754. Starting W=.0001, U=.01 gives W_final < .000157. [Arb and Z3](cap.py) check the arithmetic and finite implications. Lean verifies local signs, shell algebra and budget rearrangement. Integration and the kinetic ansatz remain analytical assumptions and derivations.

An exactly empty bath has no incoming mirror gluons and the rate ∝ W^(3/4) is non-Lipschitz at zero. Choosing the positive-temperature extension does not prove physical ignition. For a separate seed estimate use virtual axion exchange gg → g′g′ with vertex coupling d = α_s/(2πf) in −daG G̃/4. In the massless local EFT the two vertex polarization and color sums each give 4d²s². Including the propagator and initial averaging gives d⁴s²/16 and σ = d⁴s/(512π) for identical final gluons. Integrating Maxwell–Boltzmann incoming distributions with 16 states each, an initial pair factor 1/2, relative speed 1−cos θ and energy p+q gives 48d⁴ T_v⁹/π⁵. Integrating this direct source divided by total density and H with T_v ≤ T gives <4.38×10⁻¹³ in W, or <.000814 in fourth root. For a positive added source S in W′ the extra contribution to the x upper bound is at most (∫S dN)^(1/4), by comparing with the sum of the original linear upper envelope and that fourth root. This estimate extrapolates the local vertex above its range for a light carrier. It does not bound triplet, radial or nonperturbative production.

## The triplet changes the result

For a carrier of mass m with phase Yukawa m/f, integrate [D'Eramo, Hajkarim and Yun, Eqs. 4.6, C.1 and C.2](https://link.springer.com/content/pdf/10.1007/JHEP10%282021%29224.pdf) for Q Q̄ annihilation and Qg and Q̄g scattering. Use 36 and 192 initial states respectively. With z=m/T_i, u=√s/T_i and λ the dimensionless two-body triangle function divided by s², the contribution to f²Γ/T_i³ is

    Q(z) = Σ g₁g₂ ∫ du u⁴ λ f²σ K₁(u)/(16π²).

This divides reaction density by T_i³/π². Add k z⁴/(1+z⁴) for a phenomenological gluon threshold. At z=1, Q=.00835 vs k=.00002393. A constant rotation of degenerate-charge right-handed fields preserves the norm of the single phase vertex in the vacuum mass basis. The new off-diagonal **radial** source need not alter the common phase coupling. Extra channels during the roll are outside this calculation.

Evolve to T=200 GeV and use ΔN = (2.85792 U + 7.4472 W)/V with free axions and a full mirror with standard internal late temperature ratios as in [the prior card](../../LAW-0259/card.md). The .3 gate requires W<.03873 even for U=0 and W<.03465 at U=.01. At the earlier conditional .1374 gate the latter becomes .01417. No posterior is recomputed.

| m in TeV | TΣ in TeV | Initial U, W | Final W | Grey ΔN | Soft ΔN | Grey ΔN at .1 Q |
|---|---|---|---:|---:|---:|---:|
| 6 | 300 | .003822, .0000099136 | .06451 | .545 | .542 | .0290 |
| 90 | 400 | .0099, .0001 | .46825 | 6.642 | 6.664 | .0364 |

These added release tests use supplied fractions. At 600 TeV, U=.01, W=.0001 the gluon-only result .02788 rises to .65315 with the 6 TeV carrier. At 100 TeV the carrier yields .35607. In the earlier vacuum c=5 control at 175 TeV, .229 without transfer rises to .707 with the carrier. Those older fractions are held as calibration controls after replacing the carrier. Full symmetry stays at ΔN≈7.47. The initial seed and opacity have different roles. A larger m can enhance exchange through the Yukawa while thermally accessible, before Boltzmann suppression takes over.

LSODA with 64→128 Laguerre nodes and step cap .05→.025 changes ΔN by <2×10⁻⁷ across six reference cases. This measures numerical sensitivity only. Main systematics include assuming equilibrium triplet densities and a common number-averaged opacity even at unequal temperatures, ignoring triplet entropy (10.5 extra effective degrees at high T), treating all baths as radiation above and below their own thresholds, ignoring ongoing release, and imposing standard mirror neutrino heating. The calculation cannot certify a cosmological exclusion. The .545 vs .029 gap is 4.7 times the [ACT DR6 benchmark](https://arxiv.org/abs/2503.14454) uncertainty .11 under identical late free-streaming assumptions. Counts alone determine neither temperature nor rates. Both metric time and lengths enter the apparatus and a fundamental metric remains allowed.
