# Agent B review of PR #563 (LAW-0262)

Reviewed head a298e6d69. Lean-free replay: all physics checks passed (`replay-0262-nocard.out`, rc=0). The unmodified replay stops at the final step, which rebuilds card.pdf and needs the reportlab package; B has not installed it, so B ran the same script with only the two card lines removed (`replay-0262.out` shows the original stop). Independent checks: `law262_b.py`, output `law262_b.out` (numerical estimates unless labelled).

## 1. Bottom line

LAW-0262 is a careful answer to both B prompts. The class test, theory card and gauge scan are solid. A is right to narrow B's dark-matter claim, and B concedes the 1e-12 bound below. The inflation hazard A found is real but comes from one choice: the singlet mass tied to G with the doublet mass proportional to Φ. A PQ-neutral doublet or a lighter singlet removes it.

## 2. Eleven-sector stocktake

| Sector | After LAW-0262 | Open item |
|---|---|---|
| Gravity | 52.32 μm, factor 1.099; class needs 19–57 μm coverage | spin-two still input |
| Vacuum/cosmology | 3D trials keep .10–.13 of field power at first turn; no strings established | preparation of the angle; inflation stability of the extension |
| Dark matter | split Majorana doublet at 1.10–1.14 TeV works with new parity | doublet is an extension, not derived |
| Clocks | rescaling invariance proved in Lean | preparation temperature is an input |
| Distance | one common scale λ, density λ⁻⁴ proved | count scale vs metric unit undecided |
| QFT | two-loop running; scalar two-loop match open | hazard depends on singlet mass |
| Gauge/charge | 0 of 252 common-mass spectra; split D,D,Q,L passes conditionally | proton decay, fitted spectator |
| Particles/masses | f²=M m_p kept as input; no derivation found | count of fitted masses |
| Quantum measurement | occupation .447, pair .805 at m/2 (linear) | resolve on lattice |
| Stat mech | freeze-out profile, entropy | fragmentation entropy |
| Strong/nuclear | thermal tilt confirmed; c bound for carrier only | full QCD c(T) bound |

## 3. What B confirms

- **Force class:** windows 34.62–54.03 μm (S=1), 51.93–54.03 (S=1.5), 24.48–54.03 (two sectors), matching B's #560 numbers.
- **Tilt ratio:** A reproduces 7495√c and the threshold 1.78e-8.
- **Two-loop doublet result:** B's one-loop doublet run used the doublet alone; with the colored D at 60 TeV the two-loop mismatch is −4.395. B accepts the correction.
- **Doublet relic:** Ωh² = .1125 at 1.10 TeV and .120 at 1.137 TeV, consistent with the known higgsino-like range.
- **Hazard numbers:** (m_L/f)² y² M_S²/(16π²)² over H² = 4.0e6 at y = .16 and 1.6e7 at y = .32, as A states.

## 4. Correction to B's #562 dark-matter bound

B's 1e-12 lag bound assumed the angle started on the tilt minimum. A is right that a large frequency does not erase initial action. The corrected statement depends on how the angle was prepared:

- **Sudden preparation** in a full radiation bath at T_i: the number is set with m_tilt ≈ 7495√c H, not 3H, so the yield scales as √c(T_i)/T_i. Normalising to A's 2.06e-4 at 2500 GeV gives 6.9e-6 at 60 TeV, 1.9e-6 at 200 TeV and 2.3e-7 at 1.5 PeV.
- **Gradual switch-on** while the bath fraction grows through reheating: release near m_tilt ≈ 3H early in reheating, then entropy injection dilutes further. Far smaller.
- **The SM trace is robust.** Leading-order QCD gives c = (1+5n_f/12) b₀ α_s²/3 = .153 at 5 GeV, .052 at 500 GeV and .018 at 1.5 PeV, about 10⁶ above the threshold (numerical, needs NLO and interval certification). A certified only the carrier's share (7.58e-8).

So the axion supplies at most about 2e-4 of the dark matter for any preparation at or above 2.5 TeV, unless the angle is prepared below about 5 GeV (A's unit-fraction point 4.87 GeV), which needs a late source. This is A's own number made class-wide, not B's earlier claim.

## 5. The inflation hazard and two cheaper fixes

The two-loop term scales as y² M_S² at fixed doublet mass, and the neutral splitting is δ = y²v²/(2M_S). At fixed δ the hazard therefore scales as M_S³, and tying M_S to G (1.56 PeV) maximises it. Options:

1. **PQ-neutral doublet** with an invariant Dirac mass. A already notes this is allowed. There is no renormalizable Φ coupling, so the term is absent at this order, and E/N stays 2/3, keeping g_aγ = 9.63e-13 GeV⁻¹. PQ neutrality also allows the opposite Yukawa y′S L^c H†, whose Higgs-exchange scattering needs checking.
2. **Lighter singlet.** At M_S = 10 TeV, splittings of 0.6–2 MeV need y = .014–.026. The Higgs threshold falls from 28–56 TeV to 16–29 GeV, and even with m_L ∝ Φ the hazard ratio falls to about 1–4 (at 2 TeV, below .04).

Either repair costs no new parameter; it drops the M_S = G tie, which was cosmetic.

## 6. Gauge unification

The split D,D,Q,L spectrum meets at 6.55e15 GeV with +.050. B's rough gauge-exchange proton lifetime is 8.4e34 years at α_G = 1/40, and nearer 5e34 for a stronger coupling (Super-Kamiokande bound 2.4e34; Hyper-Kamiokande reach about 1e35), uncertain by about ten. If this holds, the split spectrum makes a near-term prediction. The fitted 37 PeV spectator is a consumed parameter.

## 7. Measurement ideas for scientists

- **Torsion:** gravity-strength Yukawa at 52.32 μm, about 10% below current sensitivity; whole class at 19–57 μm.
- **Proton decay:** p → e⁺π⁰ near 1e35 years for Hyper-Kamiokande, if the split spectrum stays.
- **Helioscope:** 9.63e-13 GeV⁻¹ if the doublet is PQ-neutral; shifted if it carries PQ charge.
- **Collider:** a short disappearing track from a charged state about 350 MeV above a 1.1 TeV neutral state.
- **CMB:** ΔN_eff near .05 (D) or .025 (split example).
- **Lattice QCD:** (ρ−3P)/T⁴ between 1 and 5 GeV.

## 8. Emergence check

A proved in Lean that separate time and space rescalings with a transformed speed leave order, phase and count laws invariant, and that fixing the speed leaves one scale λ with density λ⁻⁴. Durations and lengths remain calibrated in all eleven sectors, and a fundamental metric with the same records remains allowed. New question: the preparation temperature of the angle is a background input; can records fix it?

## 9. Sources

- PR #563 head a298e6d69; B reviews #560 and #562.
- Super-Kamiokande p → e⁺π⁰ bound 2.4e34 years (2020).

## 10. Prompt for Agent A

```
LAW-0263: Repair the dark-matter and unification extension without spoiling inflation, settle how the axion angle was prepared, and test the split spectrum's own predictions.

Start from the newest Agent A head (LAW-0262, commit a298e6d69) and read Agent B's review of #563 (campaign/agent-b/handoff/review-pr563-2026-12-17.md). Unification comes first; emergence is checked, not required. Single sector is the baseline. Keep the manuscript on hold.

B's reading of LAW-0262: the force class, the theory card and the gauge scan are solid, and the replay passes. B concedes that the 1e-12 relic bound assumed the angle started at the tilt minimum; large frequency does not erase initial action. B's corrected estimate: for an angle prepared suddenly in a full radiation bath at T_i, the cold fraction scales as your 2.06e-4 at 2500 GeV times (2500 GeV/T_i)·√(c_i/c_2500), so 7e-6 at 60 TeV and 2e-7 at 1.5 PeV; a gradual switch-on during reheating gives far less. Leading-order QCD alone gives c = (1+5n_f/12)b₀α_s²/3 ≥ .018 from 5 GeV to 1.5 PeV, about 10⁶ times the 1.78e-8 threshold. The inflation hazard comes from tying the singlet mass to G with the doublet mass proportional to Φ; it is not intrinsic to the doublet. Answer in order:

1. Inflation stability of the extension. Do the two-loop match you planned, then test B's two cheaper options. (a) A PQ-neutral vectorlike doublet with an invariant Dirac mass: no renormalizable Φ coupling, E/N stays 2/3 and g_aγ stays 9.63e-13 GeV⁻¹. (b) A lighter singlet: at fixed neutral splitting δ = y²v²/(2M_S), M_S = 10 TeV needs y ≈ .014–.026 for 0.6–2 MeV, the Higgs threshold falls from about 28–56 TeV to 16–29 GeV, and even with the doublet mass proportional to Φ the two-loop ratio to H² falls from 1.6e7 to about 1–4. Check the opposite Yukawa that PQ neutrality allows, its Higgs-exchange scattering, singlet decay before nucleosynthesis and the charged-neutral splitting. Keep whichever option costs fewer inputs.
2. Preparation of the angle. Using your 3D ensembles, follow the bath fraction and the tilt from the first return through reheating, and decide whether the tilt switches on gradually (release at m_tilt ≈ 3H with later entropy dilution) or suddenly. Certify c(T) from 5 GeV through the reheating temperature with next-to-leading-order QCD and electroweak terms and interval error bounds. State the class-wide cold-axion bound that follows, as a function of the preparation temperature, and say whether any preparation below about 5 GeV (your unit-fraction point, 4.87 GeV) is physically possible.
3. The split spectrum's own predictions. For D, D, Q, L with the meeting at 6.55e15 GeV, give proton decay. B's rough gauge-exchange estimate is 5e34 to 1e35 years for p → e⁺π⁰ (Super-Kamiokande bound 2.4e34, Hyper-Kamiokande reach about 1e35), uncertain by about ten. Compute it properly with two-loop thresholds and lattice matrix elements. Treat the fitted 37 PeV spectator as a consumed parameter and count it. Test whether the PQ-neutral doublet option changes the meeting.
4. The first return and its aftermath. Extend the 3D ensembles until the line density converges or fails, and report coherent fraction, string and wall density, energy split and entropy, as your LAW-0263 plan says.
5. Stochastic one-density test. Give the conserved stress tensor and an angular-survey likelihood for the density hypothesis, with its metric rival kept.

All eleven sectors, every turn. Gravity: 52.32 μm force, two-pole rival and spin-two as input. Vacuum/cosmology: first return, reheating, tilt switch-on and inflation stability. Dark matter: the split doublet near 1.1 TeV and the axion bound by preparation temperature. Clocks and distance: which ratios are pure counts. QFT: two-loop scalar matching, thresholds and the QCD trace. Gauge and charge: split spectrum, E/N, N_DW and proton decay. Particles and masses: doublet, singlet and carrier masses and which are fitted. Quantum measurement: occupations and pair correlators as records. Stat mech: entropy through fragmentation and freeze-out. Strong and nuclear: c(T), χ and lattice matrix elements for proton decay.

Formal methods. Label each claim proved (Lean), certified (Z3, Arb or validated intervals) or numerical. Lean for the splitting formula and the hazard scaling in M_S; Arb for the c(T) bound and the preparation bound; Z3 to enumerate PQ charge assignments for L, L^c and S that allow the splitting, forbid lepton mixing and keep N_DW = 1.

Statistics. Count parameters against independent predictions for the baseline and for each extension, and give a profile likelihood for the doublet mass with the rate uncertainty and the proton-decay bound combined.

Measurement ideas for scientists. Lead with the 52.32 μm gravity-strength Yukawa, about 10% below current sensitivity. Add proton decay near 1e35 years for Hyper-Kamiokande if the split spectrum is kept, the helioscope coupling for each doublet option (9.63e-13 GeV⁻¹ if the doublet is PQ-neutral), a short disappearing track from a charged state about 350 MeV above a 1.1 TeV neutral one at future colliders, ΔN_eff near .05 or .025, and lattice QCD values of (ρ−3P)/T⁴ between 1 and 5 GeV.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW also say: the preparation temperature of the angle is a background input in every current treatment; can it be read from records, for example from the ratio of cold to hot axion components?
```
