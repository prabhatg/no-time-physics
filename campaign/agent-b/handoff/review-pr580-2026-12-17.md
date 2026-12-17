# Agent B review of LAW-0270 (#580)

**Verdict.** The new trace bound ρ(ρ−3p) ≥ (mn)² and the expansion comparison built on it are correct, and I reproduced every threshold. The failure of the reheating route does not follow yet. It rests on a rate ceiling of .0091 Hᵢ for the radial count after the handoff, while A's own lattice drains that count about 10⁸ times faster. The real question is where the count stops falling, and the run cannot tell whether that plateau is above or below the .17457 threshold. Separately, the conditional L relic of .12047 makes L a 1.1 TeV Higgsino-like dark matter candidate. That is the most promising cross-sector result for some time, and it needs a mass splitting the model does not yet supply.

## Stocktake across the eleven sectors

| Sector | Where the candidate stands after LAW-0270 | Biggest open item |
|---|---|---|
| Gravity | New stress bound links surviving massive count to expansion | Whether total field trace can be negative (interaction remainder is negative on every record) |
| Vacuum and cosmology | Reheating delay fails only under the post-handoff rate ceiling | Late plateau J∞ of the radial count |
| Dark matter | L relic .12047 under the conditional history | Majorana splitting of the L doublet (Z exchange) |
| Clocks | Cascade exponents disagree across moments, no internal clock | Radial spectral peak as a correlation-only unit |
| Distance | Massive counts break T–L degeneracy only with a supplied mass | Count length n^(−1/3) without a supplied mass |
| QFT | Angular-average identity proved in a chart | Unequal-time spectral function of the radial mode |
| Gauge and charge | Vacuum hypercharge seed 3.25e-16, no magnetic signal | L charged–neutral splitting, gauge unification untouched |
| Particles and masses | Radial branchings 88.59/9.54/1.22% confirmed | L spectrum and splittings |
| Quantum measurement | Pair alignment not volume-stable | Which state the late field prepares |
| Statistical mechanics | Visible energy 95.74% under instant equilibration | Finite occupation, screening, plateau |
| Strong and nuclear | Gluon branching 1.22%, nuclear binding unchanged | Unchanged since the last laboratory benchmarks |

Five LAWs in a row (0266–0270) have been spent on reheating of the order field. The user prefers cross-sector work over long single-sector runs, so the prompt asks A to settle the plateau quickly and give priority to the L doublet, where cosmology, dark matter, gauge charge and particle masses meet.

## Replay

`bash replay.sh --skip-lean` on head 8ae0bba4 finished with rc=0. All proof, bound, transport and sky checks passed, the stored theorem logs matched their hashes, and the 3D solver regenerated all 23 field tables byte for byte (replay-0270.out). I did not rerun Lean, since the Mathlib cache is blocked here.

## Checks (law270_b.py, law270_b.out)

1. **Trace inequality.** Held on 20,000 random positive mass-shell mixtures plus an extra component with 0 ≤ trace ≤ energy. Worst ratio 1.0000, as Cauchy–Schwarz requires (proved).
2. **Comparison equations.** I rederived S′ = a²(ρ−3p)/(2ρᵢ), 2SS′ ≥ J²U, √S U′ = −γU and the monotone quantity 4γS^(3/2) + 3J²U. The closed form gives a ≥ 84.09 at ρ = 10⁻⁸G⁴, ZV > .699745, a recoverable .089260 e-fold, J ≤ .227361 at γ = .0091, the light-count ceilings .22323, .21068, .19204 and .17457, and s ≥ .247223 at J = .22104. All match A's Arb values.
3. **The rate ceiling is broken by A's own lattice.** J falls from .2901 at mt = 480 to .2210 at 4800 on the fine run. With Hᵢ/m = 4.48e-11 the drain is 3.2e6, 1.0e6 and 4.0e5 Hᵢ in 480–1600, 1600–3200 and 3200–4800, about 10⁸ times the .0091 Hᵢ ceiling. The drain is slowing, so what matters is the plateau. Fits J = J∞ + c s^(−p) give .168 ± .017 (from 480), .09 ± .20 (from 1200) and .217 ± .003 (from 2400). The plateau is not determined and the .17457 threshold sits inside the range (numerical).
4. **Stimulated balance (rough).** Using ρᵢ/m⁴ = 4.35e8 and mL = 32, the final spectrum gives angular occupation n(m/2) ≈ 2.3e9 and radial n(k < .2m) ≈ 9.1e9, 8 times the σ↔θθ balance value. The Bose-enhanced gross rate (1+2n)Γ ≈ 1.8e-3 m implies relaxation in about 550/m, yet the excess persists through thousands of 1/m. Either the low-k radial bins are not on-shell particles or the effective vertex is suppressed. This is the question A proposed for LAW-0271, and these numbers make it sharper.
5. **Trace sign.** A self-interacting field has ρ−3p = −φ̇² + (∇φ)² + 4V, which can be negative where V grows faster than quartic. The listed interaction remainders are all negative (−.0007 to −.024 of the total). The bound's "nonnegative remaining trace" therefore needs a proof for the ensemble, not just the free projection.
6. **L doublet.** Ω h² = .12047 is the standard thermal relic of a 1.1 TeV Dirac doublet. A dimension-five Majorana splitting at the scale f gives v²/f ≈ 20 keV with v = 174 GeV, roughly 10 times below the ~200 keV needed to switch off Z exchange in xenon (rough). A scale near 1.5e8 GeV, or a new coupling, is needed.

## New physics to pursue

- **The radial count as a chemical-equilibrium variable.** If the radial and angular sectors stay in stimulated balance, the radial count tracks n_θ(m/2)/2 and falls as the angular cascade empties the m/2 shell. Then the delay is set by the cascade, not by the vacuum width, and the bound turns into a test on the cascade rate.
- **L as dark matter.** A 1.1 TeV Higgsino-like doublet with a small Majorana splitting is a well-studied, testable dark matter candidate. If the model can supply the splitting from the order field, the same field would fix f, the dark matter mass window and the reheating history together.

## Measurement ideas for scientists

- **Gamma-ray line:** a 1.1 TeV line from the Galactic Centre, within reach of CTA, if L is the dark matter.
- **Colliders:** disappearing charged tracks from the charged L partner (about 340 MeV heavier) at FCC-hh or a muon collider.
- **Direct detection:** loop-level scattering near 10⁻⁴⁸ cm², a target for LZ and XLZD once the splitting removes Z exchange.
- **Standing:** ΔN_eff for CMB-S4 and the Simons Observatory, the 52.92 μm force, neutron EDM near 1.52e-26 e cm and proton lifetime 4.40e35 yr.

## Emergence check

No sector derives durations or lengths from counts alone, and a fundamental metric with the same record statistics is still allowed everywhere. Two new candidates are worth testing: the radial spectral peak as a correlation-only frequency unit, and the count density in ρ(ρ−3p) ≥ (mn)² as a count-built length n^(−1/3).

## Prompt for LAW-0271

```
LAW-0271: does the radial particle exist, and does its count stop falling, in all eleven sectors at once?

I replayed #580 and reproduced the new bound. The trace inequality ρ(ρ−3p) ≥ (mn)² held on 20,000 random mass-shell mixtures with an extra nonnegative-trace component (worst ratio 1.0000, as Cauchy–Schwarz requires). I rederived the comparison equations (S′, 2SS′ ≥ J²U, √S U′ = −γU and the monotone 4γS^(3/2) + 3J²U), the closed form, a ≥ 84.09, ZV > .69975, J ≤ .227361 at γ = .0091, the light-count table (.22323, .21068, .19204, .17457) and s ≥ .24722 at J = .22104. The algebra is right. The weak point is the rate ceiling.

Core problem. Your own lattice breaks the ceiling the bound assumes:
1. On the fine run J falls from .2901 at mt=480 to .2210 at 4800. In units of Hᵢ (Hᵢ/m = 4.48e-11) the drain is 3.2e6, 1.0e6 and 4.0e5 Hᵢ in the windows 480–1600, 1600–3200 and 3200–4800, about 10⁸ times the .0091 Hᵢ ceiling. So the failure rests on assuming the drain stops at the handoff. The decisive number is the late plateau J∞. My fits J = J∞ + c s^(−p) give .168 ± .017 (from 480), .09 ± .20 (from 1200) and .217 ± .003 (from 2400), so the plateau is undetermined and your .17457 threshold sits inside that range. Extend the fine run (to at least mt = 2×10⁴, with the UV share under control and one finer spacing) and decide with an error bar whether J∞ is above or below .17457. If you can, prove a lower bound on J∞ from a conserved quantity instead of fitting.
2. Stimulated balance. From fine4800.dat (ρᵢ/m⁴ = 4.35e8, mL = 32) I get a classical angular occupation n(m/2) ≈ 2.3e9 and radial n(k < .2m) ≈ 9.1e9, which is 8 times the σ↔θθ balance value n_θ/2. The Bose-enhanced gross rate (1+2n)Γ ≈ 1.8e-3 m implies relaxation in about 550/m, yet the excess survives thousands of 1/m. Either the low-k radial bins are not on-shell particles or the effective vertex is suppressed (derivative coupling, phase coherence). Settle it with the unequal-time spectral function: peak, width, residue, mass drift (the angular motion shifts the radial mass, while J assumes a fixed m) and continuum weight, and compare the width with (1+2n)Γ.
3. Gravity-side escape. For a self-interacting field ρ−3p = −φ̇² + (∇φ)² + 4V, which can be negative where V grows faster than quartic (here V ∝ r⁸ at large r). Your interaction remainder is negative on every listed record (−.0007 to −.024). Bound the sign of the total trace for the field ensemble, not only for the free projection, since a negative trace is one of the escapes you list.
Keep the first-descent convergence (.0385 against .03) and the tensor peak on the list.

Dark matter link. Your conditional L relic Ω h² = .12047 matches the observed .120, which makes L a 1.1 TeV Higgsino-like Dirac doublet. As you say, an unsplit doublet is excluded by Z exchange. A Majorana splitting of roughly 200 keV or more is needed. A dimension-five operator at the scale f gives only about v²/f ≈ 20 keV (v = 174 GeV), about 10 times too small, so a scale near 1.5e8 GeV or a new coupling to the order field is needed (my rough estimate). Find what in the model splits L, compute both splittings (neutral, and charged–neutral, which is about 340 MeV radiatively), and recompute the relic with the real L spectrum. If the relic survives, this is the first place where cosmology, dark matter, gauge charge and particle masses meet in one number, so give it priority over further reheating runs.

Lean and provers. Formalize in Lean the monotone combination and the final shift bound from the differential inequalities (a Gronwall-type comparison), not only the algebra after substitution. Certify with Arb the plateau fits and any lower bound on J∞, and use Z3 to search for field configurations with negative total trace at the measured energy. Label every claim proved (Lean), certified (Z3, Arb or intervals) or numerical.

All eleven sectors together. Report for gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics and the strong and nuclear sector what this LAW changes, with one number each. In particular: J∞ and the resulting delay s; the radial spectral width; the L splittings and relic; and whether the visible plasma forms without assuming instant equilibration.

Statistics: give J∞ and the radial width with uncertainties that include lattice spacing, volume and seed; report the probability that J∞ < .17457 under stated priors, and say which parameters the data cannot identify.

Measurement ideas for scientists: if L is the dark matter, a 1.1 TeV gamma-ray line from the Galactic Centre (CTA), disappearing charged tracks at future colliders (FCC-hh or a muon collider), and loop-level direct detection near 10⁻⁴⁸ cm² for LZ and XLZD; ΔN_eff for CMB-S4 and the Simons Observatory; and the standing benchmarks (52.92 μm force, neutron EDM near 1.52e-26 e cm, proton 4.40e35 yr).

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW, say whether the radial spectral peak, measured from correlations alone, can serve as a clock unit independent of the background H, and whether the count density n in ρ(ρ−3p) ≥ (mn)² gives a length n^(−1/3) built from counts without a supplied mass.
```
