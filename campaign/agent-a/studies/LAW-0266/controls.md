# Four controls and the cost of the vacuum fit

[Arb calculation](controls.py) · [Values](controls.log) · [Prior spectra and experimental proxies](../LAW-0265/records/README.md) · [Dark threshold](dark/README.md) · [Matched partner shifts](bosons/README.md)

Use the [split benchmarks](../LAW-0264/controls.md) at N=10 TeV and the original [seven-flavor case](../LAW-0264/flavors.md). In the table, γ denotes |g_aγ| in 10⁻¹³ GeV⁻¹, μ is the gauge crossing in 10¹⁵ GeV and τ the conditional proton lifetime in 10³⁴ yr. The η column is the magnitude of a spherical 45 TeV cutoff mass correction divided by H₀². Compare .052662. The κ column gives the mixed L,N energy contrast over the fitted tree contrast at fixed Higgs amplitude, μ_sub=N. The last column gives E divided by the absolute sum of pure field-dependent one-loop differences at individual thresholds. The definitions are different diagnostics. They cannot be added together.

| Control | E/N | γ | μ | τ | η stress | κ stress | Vacuum fraction |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bare L | 2/3 | 9.63 | 6.148 | 3.548 | .001882 | 0 | 2.56×10⁻¹⁴ |
| S₂ | 8/3 | 5.74 | 6.148 | 3.548 | .001882 | 95.29 | 2.56×10⁻¹⁴ |
| Winding two | 14/3 | 21.10 | 6.148 | 3.548 | .001882 | 95.29 | 2.56×10⁻¹⁴ |
| Seven 45/300/45 | 8/3 | 5.74 | 14.753 | 46.737 | 3.887×10¹³ | 0 | 6.47×10⁻¹⁸ |
| Seven 100/100/30 | 8/3 | 5.74 | 13.407 | 30.656 | 6.87×10¹² | 0 | 3.46×10⁻¹⁶ |

The lighter cutoff entry rescales by (9×100²+12×30²+2×1.1²)/(15×45²+6×300²+2×1.1²), in TeV. The corresponding residual fractions .052662 divided by stress are about 1.35×10⁻¹⁵ and 7.67×10⁻¹⁵ for the two seven-flavor rows. The split controls pass this one cutoff test. The colored D₂ matching stress for D₁ at fixed tiny Yukawa is about −.02143 H₀² at its own scale. The [selected top contrast](prior/README.md) and other hard terms test different prescriptions. No prediction of a regulator-independent mass tuning follows.

All five still require κ≈4.33×10⁻²⁰ in the portal-only fit, set to roughly .5% for the force criterion, and a bare b shift ≈.002651. At the split threshold a 95.29-fold term costs a residual fraction .0105 or about .0000525 for .5% precision. The [fixed-v stress](spectra/README.md) then gives −.750 H₀² before independent curvature matching. Zero in the κ column means absence of this particular contrast. The original seven point fails the cold test. Both seven examples lack an acceptable split doublet. Their photon and proton entries are conditional on the benchmark operators.

## Separate every pure charged contribution

Let h=m_i²(z)/m_i²(1), p=h′(1), L=ln(m_i²(1)/μ_sub²) and Cᵢ=dᵢm_i⁴/(16π²). For each Dirac determinant Wᵢ=−Cᵢ h²(ln h+L−3/2). With h(0)=0 in the displayed profiles, Wᵢ′(0)=0 and 2Iᵢ=Cᵢ[(2−2p)L+2p−3]. Nonlinear profiles require additional local terms. At L=0 the difference Wᵢ(0)−Wᵢ(1)=−1.5 Cᵢ and Wᵢ′(1)=2pCᵢ. The numbers below are per listed multiplet or copy. E/|ΔW| gives the residual fraction at full force, further multiply by .005 at the precision goal. R/|Pᵢ| compares the origin slope allowance to the size of a cold slope transported by a linear term. It is not an actual generated origin mass.

| Assignment | Copies | Cᵢ in GeV⁴ | p | 2Iᵢ/Cᵢ | E/abs(ΔW) | R/abs(Pᵢ) |
|---|---:|---:|---:|---:|---:|---:|
| D₁ in first three | 1 | 7.790×10¹⁶ | ≈3 | ≈3 | 2.56×10⁻¹⁴ | 4.24×10⁻¹⁴ |
| L in S₂ | 1 | 1.854×10¹⁰ | 1 | −1 | 1.08×10⁻⁷ | 5.34×10⁻⁷ |
| L in winding two | 1 | 1.854×10¹⁰ | 2 | +1 | 1.08×10⁻⁷ | 2.67×10⁻⁷ |
| L in either seven | 1 | 1.854×10¹⁰ | 1 | −1 | 1.08×10⁻⁷ | 5.34×10⁻⁷ |
| Original D and Q components | 1+4 | 7.790×10¹⁶ | 1 | −1 | 2.56×10⁻¹⁴ | 1.27×10⁻¹³ |
| Original U | 2 | 1.539×10²⁰ | 1 | −1 | 1.30×10⁻¹⁷ | 6.44×10⁻¹⁷ |
| Lighter D and U | 1+2 | 1.900×10¹⁸ | 1 | −1 | 1.05×10⁻¹⁵ | 5.22×10⁻¹⁵ |
| Lighter Q components | 4 | 1.539×10¹⁶ | 1 | −1 | 1.30×10⁻¹³ | 6.44×10⁻¹³ |

D₁ uses the [colored profile](../LAW-0263/options.md), p=3−2ℓf/m_D. Bare L, Q, D₂ and N have zero pure difference and slope. Their constants still require matching to J. For example bare D₂ alone gives 1.5 C₂≈2.85×10²⁶ GeV⁴ at its own scale before subtraction. Its ratio to the CP allowance is about 9×10³¹. The Higgs tree contribution is −E after matching, with a separate cold offset. Standard Model masses that respond indirectly through v(z) share Higgs renormalization. See [top and Higgs sensitivity](prior/README.md). The table excludes mixed diagrams and strongly coupled vacuum energies, which cannot be inferred by counting Dirac states.

## What would pairing require?

For every tree mass matrix Y(Φ) pair the Dirac block with two complex scalar blocks YY† and Y†Y of identical multiplicity. [Lean](Trace.lean) proves the trace identity for arbitrary finite real matrices and their paired blocks, including non-diagonal mixing, and cancellation on a list of squared singular values. Complex singular-value reduction is analytical. The supertrace of M⁴ vanishes pointwise. Equality of the full spectra cancels the one-loop logarithms with common subtraction. A vanishing fourth moment alone at one background cannot do that. Scalar and fermion kinetic operators, gauge contributions and soft breaking still need a dynamics.

For equal nonnegative squared shifts Δ of both scalar blocks, cold Taylor subtraction in h gives a residual smaller than CᵢΔ/mᵢ² for h(0)=0. This requires additional matching operators for nonlinear h. A sufficient single-field √Δ ceiling at the full E budget is 8.82 MeV at 45 TeV for a triplet, 1.32 MeV at 300, 3.97 MeV at 100, 13.23 MeV at 30, and .442 GeV for L. Use the unrounded formula √(16π²E/dᵢ)/mᵢ and round down for strict use. The actual cold mass gap is bounded by Δ/(2mᵢ). Simultaneous shifts share the budget. At .5% the original linear spectrum permits only 64.37 keV common √Δ. The [partner calculation](bosons/README.md) finds that adding the partners changes the gauge crossing and greatly suppresses the estimated origin strong scale.
