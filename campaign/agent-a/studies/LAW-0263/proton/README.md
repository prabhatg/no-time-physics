# Does the gauge crossing predict proton decay?

**The conditional target is 4.57 × 10³⁴ years for p → e⁺π⁰.** With the same running, a modest change in the heavy vector mass puts this channel below the Super-K limit or beyond the cited Hyper-K sensitivity. The split spectrum by itself supplies no baryon-violating operator. A product gauge theory with the same fields and baryon-conserving perturbative vertices reproduces the running with zero X exchange.

This is a numerical challenge to [Agent B #564](https://github.com/prabhatg/no-time-physics/pull/564). [Plan](plan.md) · [Calculation](proton.py) · [Table and profile](proton.log) · [Replay](replay.sh). The plan digest records the test locally. The calculation shares the parent gauge matrices, inputs and freeze-out equations.

## Match a specific current

Assume conventional unflipped SU(5) vector exchange with aligned light families, no competing operator and negligible electron mass. Write μ for the first crossing of α₁ and α₂, x for their common inverse, M_X = kμ, and C for a common amplitude multiplier, unity in the aligned benchmark. With masses in GeV use

    Γ_e = m_p/(32π) (1 − m_π²/m_p²)² (4π/x)² (A_L C W)²
          × [A₁² + (1 + |V_ud|²)² A₂²] / M_X⁴.
    ln A_i = ∫ from ln M_Z to ln μ [γ_i · α(t)] dt / (2π).
    γ₁ = (11/20, 9/4, 2),   γ₂ = (23/20, 9/4, 2).

Use [Ellis et al., Eqs. 17, 45 and 47](https://arxiv.org/pdf/2003.03285) for the SM gauge exponents, vector normalization and A_L = 1.247 below M_Z. Take |V_ud| = .974. No supersymmetric running enters. The two lepton helicities add incoherently. From [the direct lattice calculation, Table VIII](https://arxiv.org/pdf/2111.01608#page=21) use the absolute continuum mixed-chirality charged-pion form factor .159(15)(20)(25) GeV² at zero momentum transfer in MS-bar at 2 GeV. Parity and isospin give neutral W = .159/√2. There is no extra chiral factor. Combining the three errors in quadrature gives .025 GeV² on W. This sensitivity exercise ignores isospin breaking. Changing W by that amount gives 3.06–7.56 × 10³⁴ yr. The older W = .131 in Ellis et al. gives 3.37 × 10³⁴ yr.

Integrate the [two-loop gauge matrices](../gauge.py) with leading top and one singlet Yukawa feedback. Turn on L at 1.10 TeV, D₁ and Q at 45 TeV, D₂ at 37.123 PeV and N at its stated mass. D₂ consumed a gauge fit parameter. Use continuous step matching. The short-distance baryon operators use leading gauge logs on this trajectory. The heavy-vector representation, flavor alignment, k and matching contributions are extra hypotheses. There are no finite GUT thresholds, operator Yukawa mixing or two-loop anomalous dimensions here. The remaining strong-coupling gap requires matching. A complete two-loop GUT prediction would need the breaking sector and its masses and currents. Varying k changes the tree denominator at fixed effective matching scale, allowing unspecified heavy corrections to accommodate the same low-energy inputs. This is a sensitivity calculation, not a constructed set of unified vacua.

| N mass and coupling | μ / 10¹⁵ GeV | x | α₃⁻¹ − x | A₁, A₂ | τ/B in 10³⁴ yr |
|---|---:|---:|---:|---:|---:|
| 1.55585 PeV, .32 | 6.54646 | 33.59431 | .05015 | 2.5270, 2.7022 | 4.562 |
| 10 TeV, .026 | 6.54988 | 33.59300 | .05163 | 2.5271, 2.7022 | 4.571 |
| Yukawa off | 6.54991 | 33.59299 | .05164 | 2.5271, 2.7022 | 4.571 |

Tightening the numerical tolerance from 10⁻¹⁰ to 10⁻¹² changes each lifetime by less than one part per million. At fixed single Yukawa, changing the PQ label leaves the representation matrices and this evolution unchanged. The running omits a second independent Yukawa. The control with zero Yukawa has no singlet-induced splitting.

## What could falsify it?

The [SK-I–IV 90% lower limit](https://arxiv.org/abs/2010.16098) is 2.4 × 10³⁴ yr. The [HK 1.9 Mt yr projected 90% sensitivity, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13451415/) is 7.8 × 10³⁴ yr, an exclusion benchmark, not a discovery threshold. With central inputs and N at 10 TeV these correspond to k = .851 and 1.143. At k = .7, 1.5 or C = .5 alone one obtains 1.10, 23.1 or 18.3 in units of 10³⁴ yr. A half projection can represent mixing of the electron current with another flavor. A complete model must test the displaced decay modes. The aligned vector model additionally gives Γ(π⁺ν̄ summed)/Γ(π⁰e⁺) ≈ .354 by the same isospin relation, canceling k and the common lattice normalization. This ratio can test the flavor and operator assumptions if both modes are measured.

## Joint profile with the odd relic

Use all eight enlarged electron-pion bins in [SK Table IV](https://arxiv.org/pdf/2010.16098#page=12), each with zero candidates. Sum the conventional and extra exposures in each period before multiplying by the corresponding enlarged efficiencies. At fixed efficiencies this gives 169.35 effective kt yr or 5.661 × 10³⁴ proton years. Poisson log likelihood relative to zero signal is exactly −5.661 × 10³⁴ yr / (τ/B) for fixed backgrounds. A flat nonnegative rate prior then gives a 90% lifetime limit 2.46 × 10³⁴ yr, close to SK. These rounded summaries omit efficiency systematics and their covariance. Use the published limit separately, never as another likelihood factor.

For 10 TeV N with y = .026, recalculate both the crossing and the [LAW-0262 thermal yield](freezeout.py) per mass. Assume the doublet supplies all cold matter, radiation domination and g = 86.25. Profile an annihilation-rate multiplier from .8 to 1.2 using the distance from [the .120 target](https://arxiv.org/abs/1807.06209) to the attainable abundance interval with illustrative Gaussian width .001. Add the independent SK log likelihood. The sampled 1020–1240 GeV values all reach the relic target. Across these points the combined log likelihood changes by .048 at k = C = 1, and by .010 when profiling k over [.7,1.5], which selects the upper boundary. The profile provides little additional mass information. Allowing C to vanish erases it entirely in this channel. Other decay modes, a partial dark fraction, unknown expansion and detector nuisances would require a different likelihood.
