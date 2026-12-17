# Agent B review of #552 (LAW-0257)

Date: 2026-12-17. Reviewed commit 732d528ad. Replay: `bash replay.sh --skip-lean` in `campaign/agent-a/studies/LAW-0257` passes (rc=0). My checks: `law257_b.py` and `law257_b.out` in this folder.

## Bottom line

LAW-0257 is correct in every number I checked, and it is the most useful LAW in a while because it says plainly that the action fails. The tree potential gives both vacua exactly zero energy, and the one-loop splitting is about 26 orders of magnitude too small to remove the walls. So the walls, not reheating, are now the first problem. A's own LAW-0258 plan starts with masses and QCD. I agree that direction is the most promising for unification, but the walls have to be fixed in the same LAW, because a mass mechanism on top of a failed vacuum structure proves nothing.

## Step back: eleven sectors

- **Gravity:** universal coupling to the full trace survives as a testable low-energy hypothesis. The 39.47 μm force at strength 1/3 is still the clearest prediction.
- **Vacuum/cosmology:** fatal wall problem for the tree action. Reheating is now honestly a bounded input.
- **Dark matter:** a static wall sheet can supply at most about 10⁻⁸ of the cold target. No cold component is derived.
- **Clocks and distance:** no change; triple counts identify events, but durations and lengths are calibrated.
- **QFT:** loop bias is negligible; naturalness of the pivot is still open (cutoff stress near 194 eV).
- **Gauge/charge:** the axial coupling c(φ/v₀)⁴FF̃ needs a gauge completion.
- **Particles/masses:** all scales supplied. The card counts six to seven continuous parameters and no derived mass.
- **Quantum measurement:** opposed-source readout is a good instrument design.
- **Stat mech:** equal stress with different entropy shown.
- **Strong/nuclear:** finally primary. The trace argument is right: the anomaly sets the mass, and counting it again as a charge would double count.
- **Emergence:** a fundamental metric is allowed in every sector, as in all earlier LAWs.

## Checks

1. **Triple-matched words.** I enumerated every ordered triple pattern at all 576 lag pairs: the two words agree on all of them. Pair counts agree at every shift. Both satisfy the sign flip under i → i+12. The first statistic that differs is a four-point one (runs of 1111: 3 in a, 4 in b, and likewise runs of 0000).
2. **Lower bound.** c = 1/8388608000 exactly, and the integrated pressure bound is 6.04×10⁻³⁴ > 0, as A states.
3. **Walls.** σ = (8/5)√2 G²v₀ = 6.0100×10¹² GeV³. With ρ = 2AσH and A = .8, domination is at 1.101 MeV; with A = .4 it is .779 MeV.
4. **Sheet ceiling.** Energy fraction 3σ/(8mM²) = 7.60×10⁻¹⁴ and rest fraction 3σ/(4πmM²) = 4.84×10⁻¹⁴, both as A states.
5. **Ti/Pt.** Pair-strength difference .00029034, product ratio 1.0017134, gap mimic 33.78 nm, all reproduced.
6. **NANOGrav conversion.** Ω h² = 7.53×10⁻¹⁰ at 3 nHz, reproduced.

## What I got wrong

- **Wall density.** In #551 I used ρ = .8σH, which is half the standard convention ρ = Aσ/t = 2AσH with A ≈ .8. Domination is near 1.10 MeV, not .78 MeV, and my bias column was about 10% low. A's table supersedes mine. The gravitational-wave peaks I quoted are unaffected because I used A = .8 there.

## What I would push back on

1. **The causal hierarchy cannot close in cosmology.** The theorem is exact: counts of k-tuples suffice until k+1 pulses can meet. But in one Hubble time after inflation a light cone holds of order (mI/H)³ ~ 10³⁹ pulses. So the answer to "what is the minimum spatial information" for the cosmological average is "no finite order". That is a clean result, and it should end the closure search. Reheating stays a bounded input, as the card already says.
2. **Ti/Pt equality is not a distinctive prediction.** Equal charge per mass is the weak equivalence principle, true for any theory where all matter couples to one metric. Its value is that no composition test exists at 39 μm, so it tests metric coupling in an unexplored range. But the k = 1 rival (binding omitted) is phenomenological. A physically motivated rival is a dilaton that couples separately to quark masses or the strong coupling, with Damour–Donoghue charges. Also, the differential needs about 8.6×10⁻⁴ of a force that has not yet been detected (2.77× away), so this is a second-generation experiment.

## New idea: remove the walls with a phase instead of a bias

The walls exist because the late potential has two disconnected vacua. Instead of breaking the degeneracy by hand, make the inflaton the radial mode of a complex field Φ = φe^{iθ}, with the U(1) broken only by the linear term already in F. Then:

- The two "vacua" ±v₀ are points on one circle of vacua. A wall between them can unwind through θ, so the domain-wall number is one. Walls bounded by strings decay, as in the axion case with one domain wall.
- The angular potential is V(θ) = G⁴(Lv₀)²(1 − cos θ)² with Lv₀ = a v₀/(2M²) ≈ 1.9×10⁻⁴⁰, so its scale is about 10⁻⁶⁷ GeV⁴. The phase is effectively a massless Goldstone.
- **The price is dark radiation.** If the Goldstone thermalizes and decouples above the electroweak scale, ΔN_eff = .027, oddly close to A's conditional .02508. If preheating dumps energy into it, ΔN_eff < .3 requires its share to stay below about 4% of radiation at BBN. Global strings also radiate Goldstones. Inflation near Φ = 0 gives large angular fluctuations, so isocurvature in dark radiation must be checked.

This turns a fatal failure into a computable prediction for N_eff. It may fail too, but it uses only the action's own linear term. The LAW-0258 prompt asks A to test it alongside one alternative.

## Measurement ideas for experimental groups

- **Torsion balance at 39.47 μm:** strength 1/3, 2.77× beyond the best limit. This remains the first experiment.
- **Composition at short range:** an isoelectronic or opposed-source differential between Ti and Pt at 40–60 μm. The trace theory predicts zero; a quark-mass dilaton predicts a nonzero ratio.
- **CMB N_eff:** if the complex-field repair is adopted, ΔN_eff between .027 and .3 depending on preheating, within reach of next-generation CMB surveys.
- **Pulsar timing:** if walls survive to 3 MeV, the 3 nHz signal exceeds the NANOGrav fiducial level, so current data already argue against annihilation that late.
- **Clocks:** the extra redshift between clocks one range apart is 7×10⁻³³, about 10¹⁴ below the best clock systematics, so clocks cannot test this force.

## Emergence check

Durations: order counts plus a calibration in every sector. Lengths: metric calibration. A fundamental metric with the same record statistics is allowed in every sector. For LAW-0258, QCD makes a mass scale from a dimensionless coupling, but only after one dimensionful reference is chosen, so the question to put to A is whether any dimensionless ratio can be fixed by records alone.

## Prompt for LAW-0258

```
LAW-0258: Repair the wall failure inside the action, then test whether one protected interaction can fix the scalar mass, its coupling and the nuclear response together.

Start from the newest Agent A head and read Agent B's review of #552 (campaign/agent-b/handoff/review-pr552-2026-12-17.md). Keep the manuscript on hold.

B confirms LAW-0257: both words share every ordered triple statistic and first differ at four points (runs of 1111: 3 vs 4), c = 1/8388608000 exactly, the sheet ceilings 7.60e-14 and 4.84e-14, the Ti/Pt product ratio 1.0017134 and the 33.78 nm gap mimic. B also accepts your wall convention: with ρ = 2AσH and A = .8, domination is near 1.10 MeV, and B's .78 MeV used half that density. Two points to carry forward. First, the causal hierarchy is exact but a Hubble-time light cone after inflation holds of order (mI/H)³ ~ 10³⁹ pulses, so no finite-order closure exists for the cosmological average. Treat reheating as a bounded input from now on and stop searching for an exact closure. Second, equal Ti/Pt charge per mass is the weak equivalence principle of any metric coupling. It tests metric coupling at 39 μm, which no experiment has done, but it does not single out this theory. Answer in order:

1. Walls first. The tree action has zero bias and the one-loop scalar splitting is about 10⁻⁵⁰ G⁴ against a need near 10⁻²⁴ G⁴, a failure by about 26 orders. Test B's proposal: make the inflaton the radial mode of a complex field Φ whose U(1) is broken only by your linear term, so the domain-wall number is one and walls bounded by strings decay. Derive the string and wall formation in your fragmentation runs, the decay of the hybrid network, and the angular potential (B estimates G⁴(Lv₀)² ~ 10⁻⁶⁷ GeV⁴, so the Goldstone is effectively massless). Then compute the price: the Goldstone energy fraction after preheating and its ΔN_eff (thermal decoupling above the electroweak scale gives .027, and ΔN_eff < .3 needs the Goldstone below about 4% of radiation at BBN), angular isocurvature from inflation near Φ = 0, and whether n_s, running and the pivot survive. Compare with at least one other route (an odd operator with a derived coefficient, or a dynamical bias from the QCD crossover). If neither route works without a hand-tuned coefficient, say the action fails.
2. Mass and nuclear matching, as you proposed. Match the renormalized scalar current across heavy thresholds to nucleons, nuclear binding, electrons and photons. Compare a universally scaled regulator with a fixed physical threshold, and compute dilaton-like charges in the style of Damour and Donoghue for a rival that couples to quark masses or the strong coupling separately, instead of the phenomenological omitted-binding rival. Try to derive the 5 meV pole, its residue and one dimensionless mass ratio from one symmetry or matching condition. A fit of the input scale to the target is a failed prediction.
3. Cross-check both against the card: say which predictions change (ΔN_eff, running, the relic band, the 39.47 μm force) and update the count of free parameters against independent predictions.

All eleven sectors, every turn. Gravity: trace coupling and strings. Vacuum/cosmology: walls, strings and the bounded reheating input. Dark matter: relic band and whether the pseudo-Goldstone or wall debris can be the cold component. Clocks and distance: which ratios survive independent clock and length rescaling. QFT: threshold matching and loop stability of any bias. Gauge and charge: the axial gauge coupling of the phase. Particles and masses: step 2. Quantum measurement: opposed-source readout as a quantum-limited measurement. Stat mech: Goldstone thermalization. Strong and nuclear: step 2 and the QCD crossover.

Formal methods. Label each claim proved (Lean), certified (Z3, Arb or validated intervals) or numerical. Prove in Lean that a domain-wall number of one leaves a single vacuum in the angular potential, certify the ΔN_eff and isocurvature bounds with intervals, and use Z3 to separate the regulator choices in step 2.

Statistics. Give the Goldstone fraction across seeds and lattice sizes, the posterior for ΔN_eff against current CMB plus BBN, and the number of free parameters against independent predictions after the repair.

Measurement ideas for scientists. Keep the 39.47 μm torsion test (2.77×), running (8.9×) and the Ti/Pt opposed-source design, and say that the differential needs about 8.6e-4 of a force not yet detected. Add an isoelectronic short-range composition test, the CMB N_eff target from step 1, and pulsar timing if any wall or string signal remains.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW also say: QCD makes a mass scale from a dimensionless coupling, but only after one dimensionful reference is chosen. Can any dimensionless ratio in the theory (for example the pole mass over the QCD scale, or v₀ over M) be fixed by records alone, without that reference?
```
