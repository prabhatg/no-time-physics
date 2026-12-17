# A protected vertex, a vulnerable scalar and three experimental targets

[Agent B review](https://github.com/prabhatg/no-time-physics/pull/566) · [Test design](winding.md) · [Coefficients and likelihoods](scale.py) · [Log](scale.log) · [Charge tests](tests.log)

## Matched effective theories

Use the [parent action and calibrations](../LAW-0262/README.md), [S₂ colored profile](../LAW-0263/options.md), one complex field Φ=X+iY with canonical real components, unit phase charge, f²=M_Pl m_p and matter coupling ln A=Y/(√6 M_Pl). Take D₁ and Q at 45 TeV, bare D₂ at 10 PeV and parity-odd L,Lᶜ,N at Dirac mass m=1100 GeV and Majorana mass N=10 TeV. Here Q has a bare mass. Set y_N=.02549897756 in y_N N L H_SM, h.c. understood. A single Z₂ parity protects the lightest odd state. Give L,Lᶜ,N,H_SM charges (0,−n,0,0). The opposite Yukawa is allowed at n=0 and held zero in this comparison. D₁ has unit winding so the color domain-wall number stays one. For z=|Φ|²/f² compare

| Control | m_L(Φ)/m | n | p_L at f | E/N | abs(g_aγ) in 10⁻¹³ GeV⁻¹ | Solar rate ratio | Fluid ΔN_eff proxy |
|---|---|---:|---:|---:|---:|---:|---:|
| Bare | 1 | 0 | 0 | 2/3 | 9.63 | 1 | .044252 |
| S₂ | (Φ/f) z²(3−2z) | 1 | 1 | 8/3 | 5.74 | .12596 | .025244 |
| Quadratic | Φ²/f² | 2 | 2 | 14/3 | 21.10 | 23.065 | .025053 |

The cold mass and gaugings enter the same truncated running, independent of the phase charge. Only S₂ preserves the common normalized color, weak and hypercharge anomaly. With unit color the weak condition 3q+n=1 for signed quark-doublet winding q has no integer solution at n=0 or 2. Gauge couplings meeting and universal anomalies are separate tests.

**Analytical selection rule, algebra proved in Lean.** A one-dimensional phase character χ and bilinear character ψ give χ(χχ⁻¹)ᵏψ=χψ. Any invariant mass of winding one of that form admits the linear operator. χ²ψ=1 instead forbids χψ=1 if χ is nontrivial. This is a statement about the mass-sector symmetry. The trace coupling and QCD explicitly break the continuous shift. An exact selection rule in a complete model needs control of the associated breaking terms. Additional multiplets, nontrivial contractions, holomorphic restrictions and correlated heavy sectors deserve separate tests. The [matrix analysis](texture/README.md) covers generic independent coefficients and a tuned counterexample with no vanishing entries. A [flat supersymmetric theory](partner/README.md) supplies a separate rival.

For quadratic mass, closed background insertions with no other phase carriers have 2p=2q and total degree 4p. This covers the pure fermion determinant and the displayed hard terms whose dependence is through d=|m_L|². Terms d ln d also have zero second derivative at zero. At fixed background the displayed singlet and D₂ curvatures both vanish. Specifically, replacing d=m² X²/f² by m² X⁴/f⁴ sends a linear-profile contribution C X²/2 to C X⁴/(2f²). At their respective matching scales the [parent formulas](../LAW-0263/matching.md) give C/H²=−50.30 and −9.753×10⁶. The induced quartic coefficients relative to the **magnitude** 2G⁴/f⁴ are −1.62×10⁻¹⁸ and −3.13×10⁻¹³. D₁ still has the parent colored sensitivity. Hard, infrared, thermal and finite matching terms are distinct.

## Two ways the curvature comes back

1. The invariant |Φ|² is allowed, as is the Higgs portal. Contracting one pair of scalar legs in |Φ|⁴ gives 8σ²|Φ|² for independent Gaussian variance σ² per real component. The resulting relative curvature is 8(C/H²)σ²/f². Using σ²=Λ_cut²/(16π²), a 1 PeV stress on the D₂ term gives −.216 H². This regulator exercise is scale dependent and requires a local operator valid across the shell. It is not a physical lower bound.
2. Take rows (L,F), columns (Lᶜ,Fᶜ) and entries [[0,bΦ],[cΦ,M]]. For charge +1 of Φ the heavy charges must be (+1,−1) in that order. This reverses the signs in the [follow-up on #565](https://github.com/prabhatg/no-time-physics/pull/565), which would work with conjugated fields and corresponding light charges. The determinant is −bc Φ². At f its magnitude equals m times the heavy singular value, at least mM. The trace grows as M²+(|b|²+|c|²)|Φ|², so the heavy pole carries the entire quadratic term. The [spectral coefficient](spectral.md) satisfies P=M²(|b|²+|c|²)≥2mM³/f². At M=f²/m, U≥1.3268×10⁴². Even M=10 TeV costs U≥1.48×10⁸. Light-only matching misses this effect. A new charged doublet changes the gauge equations above its mass, and large couplings invalidate the three-control extrapolation there.

A scalar mediator with potential M²|S|²/2+μ Re(S*Φ²) and h S L Lᶜ induces −μ²|Φ|⁴/(2M²) at tree level. The mass fixes |h μ|/M²=m/f². At M=f²/m and h=1 the induced coefficient is 2.23×10¹¹ times the tree magnitude. Its sign destabilizes the quartic unless other terms compensate it. Both examples test simple completions. Additional matching and symmetries can change either.

## Which quantities are identifiable?

At fixed f, m=y₂ f²/Λ determines Λ/y₂=2.07699×10¹⁵ GeV. This is .33782 times the effective gauge meeting at 6.14822×10¹⁵ GeV. Setting Λ to the meeting requires y₂=2.96016 or gives m=371.6 GeV at y₂=1. No count observable identifies Λ separately. With the additional conventional baryon-changing vector, [the updated lifetime and operator running](proton/README.md) require k/√|C|≥.90689 at the chosen SK limit, k=M_X/μ_meet. If Λ=M_X then y₂/√|C|≥2.68453 centrally or 2.968 with the upward lattice amplitude shift. Thus a unit coefficient and unsuppressed aligned current fail together. At k=C=1 the numerical partial lifetime is 3.548×10³⁴ yr with neutrino to electron pion ratio .3542. A different current removes this claim.

No existing calibration here measures p_L=d ln|m_L|/d ln r. Treat it as a prediction. The [thermal calculation](thermal/README.md) gives four times the radial width from n=1 to 2 yet nearly equal radiation proxies. The [coherent calculation](pulse/README.md) tests sensitivity to the phases ignored in a fluid. The [trace calculation](trace/README.md) includes equilibrium thresholds, the interacting SM fit, uncertainty stresses and an entropy inequality. Even with gρ as low as two, the stated transported libration fraction is bounded by 647.44 GeV/T. At 15 TeV the nominal estimate is .000377. Rotations and other preparations remain open.

For all three, [the inherited thermal relic](../LAW-0262/dark/README.md) gives Ωh²=.1125 at 1.10 TeV or .120 at 1.137 TeV before rate uncertainty. The [neutral matrix](../LAW-0263/options.md) gives a 1.991 MeV splitting, above the .404 MeV Xe benchmark, and an estimated 355–359 MeV charged splitting. This closes that endothermic channel under the velocity assumption. Elastic loops and the excited-state population still matter. The cold force at strength 1/3 and range 52.32 μm, pion track and conditional proton benchmark test shared assumptions. The photon rate most directly separates the controls.

## Statistics and costs

Use identical priors on shared physical parameters, common k,C and no Λ tie in the primary comparison. At equal m,y_N,D₂,N the relic and SK likelihood functions are identical, so each pair has conditional Bayes factor one for those data, including identical nuisance integrations. [Profiles](proton/README.md) propagate a lattice uncertainty and a rate multiplier. The fluid outcomes have no observational likelihood here. A matching prescription, choices of polynomial, gravity and two vacuum adjustments remain assumptions across this comparison.

| Increment over the common baseline | Effective additional continuous coordinates | AIC parameter penalty increment if identifiable |
|---|---:|---:|
| Bare with opposite coupling fixed, S₂ or quadratic, N fixed and Q tied | m, y_N, D₂ | 6 each |
| Release N | 1 | 2 |
| Release real opposite Yukawa where allowed | 1 | 2 |
| Reparameterize m by y₂ and Λ with no independent scale data | 0 more | 0 |
| Additional resolved mediator scale or adjustable portal | 1 each | 2 each |

These are slot costs under sufficient data. No regular AIC fit exists along an exact null direction. If N was selected using the tests, charge the extra slot. The [Fisher calculation](scale.py) assumes independent illustrative log errors .01,.05,.10 on m, neutral gap and D₂. Solve y_N² v²/2=δ[(N+δ)−m²/(N+δ)] at fixed N. In coordinates (ln y₂, ln Λ, ln y_N, ln D₂) the numerical Fisher eigenvalues are 0, 100, 1599.96, 20000.52. The common shift of the first two remains free. Threshold measurements are hypothetical.

For the 3.77 meV target assume Primakoff flux and conversion, each proportional to g². Use |g|=|E/N−z| α/(2πf). Conditional on one complete exposure, P(K=k|n,z,h)=exp(−λ) λᵏ/k!, λ=3+4h[(E/N−z)/(2/3−1.92)]⁴. Count accepted photon events in the preselected window, with fixed background expectation 3. Missing exposures stay missing. Integrate uniform z in [1.88,1.96] and h in [.8,1.2] with equal control priors. At central calibration the expected totals are 7, 3.504 and 95.261. With an independent known calibration the Poisson information for ln|g| is 16(λ−3)²/λ. Unknown flux can mimic the amplitude.

| Hypothetical K | ln BF(S₂/bare) | ln BF(quadratic/bare) |
|---:|---:|---:|
| 3 | 1.385 | −64.219 |
| 7 | −1.323 | −54.694 |
| 95 | −70.706 | 148.464 |

Quadrature at 48 and 96 nodes per axis agrees within 10⁻¹⁰. No solar counts were acquired. The example needs a known magnet, exposure, geometry, source spectrum and efficiency. These are sensitivity forecasts, with no claim about current instrumental reach or observed preference.
