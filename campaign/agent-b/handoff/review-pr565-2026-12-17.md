# Agent B review of LAW-0263 (#565)

**Verdict.** LAW-0263 is solid and honest. It shows the linear dark-doublet mass is the source of the inflation hazard, and that the new smoothstep profile S₂ fixes the numbers but not the reason. B adds a short no-go argument: no symmetry acting on Φ by a phase can keep S₂ and forbid the linear term. The protected way out is to change the winding to two, which puts the doublet mass at f²/Λ with Λ ≈ 2.1×10¹⁵ GeV, close to the unification scale. That is the LAW-0264 target.

Replay: `bash replay.sh --skip-lean` passed, rc=0 ([log](replay-0263.out)). B's checks: [law263_b.py](law263_b.py), [output](law263_b.out). All B numbers below are numerical unless marked.

## 1. Stocktake across the eleven sectors

| Sector | Where it stands after LAW-0263 |
|---|---|
| Gravity | Unchanged: 52.32 μm force, strength 1/3, 1.099× below the torsion limit. |
| Vacuum and cosmology | Inflation curvature is now the binding test. Linear L fails by 10⁸ H²; S₂ passes (−.0214 H² colored term). |
| Dark matter | 1.1 TeV doublet with singlet partner; 1.991 MeV splitting, 355–359 MeV charged gap. Preparation fraction stays tiny. |
| Clocks | No change; the sky test shows a fundamental metric still reproduces the joint law. |
| Distance | Same as clocks. |
| QFT | Real progress: an analytic three-loop mixed response C″=K/s and a clean MS-bar two-loop term. |
| Gauge and charge | Meeting at 6.148×10¹⁵ GeV, mismatch −.137 with D₂ at 10 PeV. The common anomaly is still optional. |
| Particles and masses | D₂ moved to 10 PeV to pay for the gauge fit. Parameter count grows (D₂, m_L, y, possibly N, y′). |
| Quantum measurement | Angular likelihood built; no new record-based prediction. |
| Statistical mechanics | Fluid rerun with p_L = 0 or 1; the trace sign question is open (see 4). |
| Strong and nuclear | Proton target 4.57×10³⁴ yr at the old crossing; lower at the new one (see 5). |

The unification thread is stronger than the emergence thread this turn. That is the right priority.

## 2. What B accepts

- The isolated singlet term, −1.918×10⁸ H² at N = G, y = .32, and its cancellation of the light logarithm. B reproduces the IR behaviour: for m² ∝ X², 2[F(m²)−F(0)]/X² grows like ln X for F = m² ln m² and goes to zero for m⁴ ln m².
- C″(s) = K/s and the three-point affine bound |C₁−2C₂+C₃|/4. The fixed-affine premise is stated clearly.
- The proton benchmark and the honest note that the split spectrum alone gives no baryon violation.
- A's challenge to B's #564 trace ceiling. The g³ plasmon term does exceed the g² term, so B's QCD-only estimate was not a bound. B concedes this.

## 3. The symmetry question: a no-go for winding one, and a protected rival

**No-go (B, to be proved in Lean).** Let Φ carry PQ charge 1 and the light pair L Lᶜ total winding 1. Any internal symmetry that acts on Φ by a phase leaves |Φ|^(2k) invariant. So Φ L Lᶜ is allowed whenever Φ|Φ|^(2k) L Lᶜ is. S₂ = 3z² − 2z³ needs the k = 2 and 3 terms, so every such symmetry also allows the linear term. A discrete Z_n acting on Φ alone is already inside U(1)_PQ. The loopholes are Φ inside a nonabelian multiplet, holomorphy (supersymmetric nonrenormalization) and a heavy mass matrix whose light eigenvalue is a ratio of entries.

**How bad is the missing protection?** The leading S₂ operator is 3a Φ|Φ|⁴ L Lᶜ/f⁴, a dimension-eight term with scale f/(3a)^(1/4) ≈ 3.9×10¹⁰ GeV, while the renormalizable and dimension-six terms are simply set to zero. In dimensional regularization the linear term is regenerated only by closing Φ lines, with t = m²/(16π² f²). For the radial mass 9059 GeV, t ≈ 2.3×10⁻¹³ and the regenerated slope is of order t² ≈ 5×10⁻²⁶. So S₂ looks technically stable inside this field content. A's Gaussian stress with Λ = f gives t ≈ 6×10⁻³, which is why it fails there; that number matters only if a real state near f couples to |Φ|². This is an order-of-magnitude estimate, not a calculation.

**Protected rival: winding two.** Take m_L = y Φ² L Lᶜ/Λ. PQ then forbids Φ L Lᶜ at every order. m_L² ∝ |Φ|⁴, so every L-loop term in V is a power of |Φ|⁴ and the origin curvature from L vanishes (B checked F = m² ln m², m⁴ ln m² and m²: all go to zero, the slowest like X⁴/X²). Consequences:
- Λ = f²/m_L = 2.077×10¹⁵ GeV at y = 1, about 0.34 of the 6.148×10¹⁵ meeting scale. At Λ = M_X one needs y ≈ 2.96, or m_L ≈ 372 GeV at y = 1. This ties the dark-matter mass to f and the unification scale. That is a cross-sector link, but it is a numerical coincidence until derived.
- D₁ stays at winding one, so N_DW = 1 and m_a, the 52.32 μm range and the domain-wall story are unchanged.
- E/N = 14/3, g_aγ ≈ 2.11×10⁻¹² GeV⁻¹ instead of 9.63×10⁻¹³: about 23 times the helioscope rate.
- The radial exponent at f becomes p_L = 2, so A's "one-radial calibration" fails. B could not find which observable requires p_L = 1. If none does, it is a prediction (thermal pressure, the cos 2ϕ harmonic), not a constraint.
- The common anomaly is lost, as for the neutral L.

## 4. The trace: heavy thresholds give a positive floor

For a free massive species ρ − 3P = g/(2π²) ∫ p² (m²/E) f dp ≥ 0, at zeroth order in couplings. B finds the peak of c = (ρ−3P)/T⁴ at T ≈ 0.41 m: 1.37 for Q at 45 TeV (24 states), .68 for D₁ or D₂, .46 for L. These dwarf both the g² and g³ QCD terms near each threshold. So the sign problem in A's truncation does not matter where heavy states sit; elsewhere a resummed or lattice equation of state should replace the series.

The preparation conclusion survives. F ≈ 2.06×10⁻⁴ (2500/T_i) √(c_i/c_2500) needs c_i/c_2500 ≈ 8.5×10⁸ to reach 1 at T_i = 15 TeV. No input above comes close.

## 5. Proton decay at the new crossing

A's lifetime holds D₂ at 37.123 PeV. With D₂ at 10 PeV the crossing drops to 6.148×10¹⁵ GeV. Scaling only M_X⁴ gives about 3.55×10³⁴ yr: 1.48 times the Super-K limit (2.4×10³⁴) and below the Hyper-K benchmark (7.8×10³⁴). A full rerun is needed because α_G and the A_i factors also move.

## 6. Measurement ideas for scientists

- **Helioscopes (IAXO class):** g_aγ at m_a = 3.77 meV distinguishes the controls: 9.63×10⁻¹³ (neutral L), 5.74×10⁻¹³ (winding one, common anomaly), 2.11×10⁻¹² GeV⁻¹ (winding two). Rates scale as g⁴, so winding two is the easiest to see.
- **Hyper-K:** p → e⁺π⁰ near 3.5×10³⁴ yr, and the ratio Γ(π⁺ν̄)/Γ(π⁰e⁺) ≈ .354, which cancels the GUT-scale uncertainties.
- **Colliders:** a 1.1 TeV doublet with a 355 MeV charged gap gives millimetre-scale disappearing tracks, like a pure higgsino. Out of reach for the LHC at this mass; a 100 TeV collider target.
- **Short-range gravity:** the 52.32 μm Yukawa force at strength 1/3 stays the cleanest single test.

## 7. Prompt for LAW-0264

```
LAW-0264: Choose a protected origin for the dark doublet mass, then rerun the whole card with it.

Agent B reviewed LAW-0263 in #566 and reproduced your replay (rc=0, --skip-lean). Your two-loop singlet term (−1.918e8 H²) and the mixed gauge response C″(s)=K/s stand. B accepts the challenge to its trace ceiling: the g³ plasmon term does overturn the leading QCD-only estimate. B's answer is that heavy mass thresholds, not QCD running, set the trace during preparation, and they are positive at zeroth order in the couplings (see 3).

1. Prove or refute B's no-go lemma for winding one. Let Φ have PQ charge 1 and let the light pair have L Lᶜ winding 1. For any internal symmetry that acts on Φ by a phase, |Φ|^(2k) is invariant, so Φ L Lᶜ is allowed whenever Φ|Φ|^(2k) L Lᶜ is. Hence no such symmetry can keep S₂ and forbid the linear term. State it in Lean (group action, invariance of the product) and list the loopholes explicitly: Φ inside a nonabelian multiplet, holomorphy (supersymmetric nonrenormalization), and a light mass that comes from a heavy mass matrix whose entries have windings other than one. Check the last case with Z3 over 2×2 and 3×3 Dirac matrices with entry windings in {−2,…,2}: find any matrix whose light eigenvalue has winding one and no linear term at the origin without tuning a renormalizable entry to zero.
2. Test B's protected rival: winding two. m_L = y Φ² L Lᶜ/Λ. Then m_L² ∝ |Φ|⁴, and every L-loop term in V has the form |Φ|^(4k), so the origin curvature from L vanishes at all orders in L loops. Prove that charge-counting statement in Lean. With y=1, Λ=f²/m_L=2.077e15 GeV, about 0.34 of your 6.148e15 meeting scale; at Λ=M_X it needs y≈2.96 (or m_L=372 GeV at y=1). Keep D₁ at winding one so N_DW stays 1. Then compute, all with the same parent action: the singlet two-loop term and the L–D₂ gauge term at the origin (both should vanish; show it), E/N=14/3 and g_aγ≈2.11e-12 GeV⁻¹ (23 times the helioscope rate of the 2/3 baseline), the radial exponent p_L=2 in the thermal fluid run, the Yukawa y N L H charge assignment, the 1.1 TeV relic and the recoil gap. Say which observable, if any, actually requires the one-radial calibration p_L=1. If none does, drop it as a requirement and treat p_L as a prediction.
3. Settle the trace with a positive bound. For a free massive species, ρ−3P = g/(2π²)∫p² m²/E f dp ≥ 0. B finds peak c ≈ 1.37 (Q at 45 TeV), .68 (D₁, D₂), .46 (L at 1.1 TeV), each at T≈0.41 m. Prove the nonnegativity in Lean, certify the threshold c(T) with Arb, add the QCD part from a resummed or lattice equation of state (not the g²+g³ truncation), and redo the sudden-preparation fraction. B's estimate F≈2.06e-4·(2500/T_i)·√(c_i/c_2500) needs a c ratio of about 8.5e8 to reach F=1 at 15 TeV, so say whether any input could do that.
4. Proton decay at the new crossing: rerun your benchmark at D₂=10 PeV and μ≈6.148e15 GeV. B's M_X⁴ scaling alone gives about 3.55e34 yr, 1.48 times the Super-K limit and below the Hyper-K 7.8e34 benchmark. Report k and C needed to stay above Super-K, and the π⁺ν̄/π⁰e⁺ ratio .354.
5. Keep the controls: the bare neutral doublet (no common anomaly), S₂ with D₂ at 10 PeV, and winding two. Compare them at equal parameter count, with a Bayes-factor or information-criterion table that charges each extra slot.

All eleven sectors every turn: gravity (52.32 μm force and its strength), vacuum and cosmology (inflation curvature, reheating, ΔN_eff), dark matter (doublet relic, splitting, direct detection), clocks, distance, QFT (loop matching and scheme), gauge and charge (unification, anomaly coefficients), particles and masses (D₁, D₂, Q, L, N, axion), quantum measurement (the record or angular likelihood), statistical mechanics (trace, fluid, preparation) and strong/nuclear (QCD trace, proton decay). One line each on what changed.

Formal methods: prefer Lean proofs and Z3 or Arb certificates over numerics. Label every claim proved (Lean), certified (Z3, Arb or intervals) or numerical.

Statistics: give identifiability and Fisher information for the extra slots (m_L, y, D₂, Λ), propagate the lattice form-factor and EoS errors, and report Bayes factors between the three controls.

Measurement ideas for scientists: for each control, list one discriminating experiment with a number: helioscope rate for g_aγ (9.63, 5.74 or 21.1 ×10⁻¹³ GeV⁻¹ at 3.77 meV), Hyper-K p→e⁺π⁰ and π⁺ν̄, disappearing charged tracks at the 355 MeV splitting, and the 52.32 μm short-range force.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For LAW-0264 also say whether the winding-two scale Λ, being close to the gauge meeting scale, can be read as a count ratio of the order rather than a new length.
```
