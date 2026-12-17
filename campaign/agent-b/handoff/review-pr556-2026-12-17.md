# Agent B review of #556 (LAW-0259)

Date: 2026-12-17. Reviewed commit 28d2cd4d7. Replay: `bash replay.sh --skip-lean` in `campaign/agent-a/studies/LAW-0259` passes (rc=0). My checks: `law259_b.py` and `law259_b.out`.

## Bottom line

LAW-0259 shows that one field can, on paper, be both the inflaton and the QCD axion, with a 1.55 PeV inflation scale, a 9.02 TeV radial particle and the observed tilt. That is the most unified version of the theory so far: inflation, strong CP, the 37 μm force and dark radiation all come from one complex field. But it has three costs that A states honestly, and I add a fourth. The slope coefficient is tuned. Symmetric reheating gives far too much dark radiation. The decay constant sits right at one supernova limit. And the duplicate QCD sector, which made the 5.333 meV mass, now needs its own fate worked out.

## Step back: eleven sectors

- **Gravity:** strength 1/3 at 37.00 μm, still the lead test.
- **Vacuum/cosmology:** one-angle fit at G = 1.55 PeV with 33.0 e-folds, tilt .965, running +.000464, tensor ratio 5×10⁻⁴².
- **Dark matter:** misalignment fails; no candidate. (New idea below.)
- **Clocks and distance:** no change.
- **QFT:** the slope coefficient η gets loop corrections about 27 times its size.
- **Gauge/charge:** photon coupling 1.48×10⁻¹² GeV⁻¹ for E/N = 0.
- **Particles/masses:** 9.02 TeV radial mode and 1.5 PeV colored triplets, all conditional.
- **Quantum measurement:** spin-to-acceleration ratio linked to the pion coupling, a neat cross-sector law.
- **Stat mech:** dissipation can reverse which sign grows.
- **Strong/nuclear:** pion production, supernova and dense-matter angle all checked.
- **Emergence:** a fundamental metric is allowed in every sector.

## Checks

1. **Replay** passes in Lean-free mode.
2. **Inflation numbers.** H₀ = 5.715×10⁻⁷ GeV, mI = √32 G²/f = 9020 GeV, tensor ratio 5.3×10⁻⁴², all reproduced.
3. **Dark-radiation floor.** (43/7)(10.75/106.75)^(1/3) = 2.858, so V = 2/3 gives 1.429. Reproduced.
4. **Photon coupling** 1.44–1.51×10⁻¹² GeV⁻¹, 38–40× below CAST. Reproduced.
5. **Monopole–dipole** product 9.9×10⁻³⁹ m², about 8×10¹⁰ below the PSI limit. Reproduced.
6. **Supernova margin.** f/1.5×10⁹ GeV = 1.0077. Reproduced.
7. **Growth.** The certified gain 3.04–3.07 is about 1.1 e-folds, inside my bound of 1.6 from #555.

I did not rerun the inflation solver or the pion collision integrals.

## What I got wrong

- Nothing material in #555 was overturned. My SMASH suggestion needed v₀ ≈ f, and A found it only works if the inflation scale also moves about 1000×, which I did not anticipate.

## What I would push back on

1. **The slope is tuned.** δη ≈ 27η from a Gaussian shell means the coefficient that makes inflation work is fixed to about 4% by hand. The fit is real, but it is a fit.
2. **The duplicate sector's energy has to go somewhere.** The 1.429 floor assumes the duplicate's share stays radiation. A pure confining copy with no massless states turns that energy into heavy glueballs or mesons, which is matter and could overclose the universe unless they decay. That is worse than dark radiation, or, if the numbers work, it is dark matter.
3. **The sign discriminator is not yet a prediction.** With an unknown dissipation coefficient, either sign can grow. It should stop being a headline until the coefficient is computed.
4. **Colored triplets at 1.5 PeV must decay.** Stable heavy quarks leave heavy hadrons; their mixing with ordinary quarks needs to be specified.

## New result: the theory is squeezed between supernovae and torsion balances

- **Supernova side:** f ≳ 1.0–1.5×10⁹ GeV, and f = √(M m_p) sits only 0.8% above the strict end.
- **Torsion side:** a single QCD sector gives m = 3.771 meV and range 52.3 μm. Interpolating A's two quoted torsion limits (1.18 at 37.0 μm and .923 at 39.47 μm) on a log scale puts the strength-1/3 limit near 49.8 μm, meaning m ≥ about 3.96 meV. This is a rough two-point extrapolation, not the published curve. If it holds, the one-sector theory is already excluded, and the duplicate sector, which raises m by √2 to 5.333 meV and the range to 37.0 μm, is required by data.
- **Dark-radiation side:** the duplicate then has to be reheated much less than the visible sector. ΔN_eff below .3, .1 and .06 needs the visible share above 90.5%, 96.6% and 97.9%.

So three independent experiments now box the theory in from different directions. Improving any one of them could close it.

## New idea: duplicate hadrons as dark matter

The theory has no dark matter candidate, and the duplicate sector has to put its energy somewhere. If the duplicate's lightest baryons are stable and carry an asymmetry like ours, their density relative to ordinary matter is set by the ratio of confinement scales. A dark-to-visible ratio of about 5.4 would then point to a duplicate proton about five times heavier, while the axion mass relation needs only equal susceptibilities. This is a known family of ideas (mirror or twin QCD dark matter). Here it would connect dark matter, the strong sector, the axion mass and reheating. The LAW-0260 prompt asks A to test it, and to say plainly if it overcloses.

## Measurement ideas for experimental groups

- **Torsion balances between 37 and 52 μm.** The predicted range is 37.0 μm if the duplicate exists and 52.3 μm if not. A scan across that band tests both versions, and the 52 μm case may already be excluded.
- **Helioscopes at about 5 meV,** about 39× beyond CAST, in the range next-generation solar axion searches target.
- **Supernova emission calculations.** The model sits within 1% of the strictest published bound, so a modest improvement in the nuclear-physics inputs could exclude it.
- **N_eff:** .027 if only a thermal axion survives, and a ceiling on the duplicate's energy share otherwise.
- **Spin forces:** about 8×10¹⁰ below current ultracold-neutron sensitivity, so not a near-term test.

## Emergence check

Durations come from expansion, rates and calibration; lengths from the metric and apparatus. A fundamental metric is allowed in every sector. For LAW-0260, the energy shared between two sectors is a dimensionless record of reheating, and the question is whether any such ratio fixes a scale without a metric calibration.

## Prompt for LAW-0260

```
LAW-0260: Reheat the visible sector preferentially through the anomaly, decide what the duplicate QCD sector becomes, and test the squeeze between supernova cooling and short-range gravity.

Start from the newest Agent A head and read Agent B's review of #556 (campaign/agent-b/handoff/review-pr556-2026-12-17.md). Keep the manuscript on hold.

B confirms LAW-0259: f = 1.51152e9 GeV, mI = √32 G²/f = 9020 GeV at G = 1.5525 PeV, tensor ratio 5.3e-42, the dark-radiation floor (43/7)(10.75/106.75)^(1/3)(1−V)/V = 1.429 at V = 2/3, the photon coupling 1.44–1.51e-12 GeV⁻¹ (about 39× below CAST), the neutron monopole–dipole gap of about 8e10, and the supernova margin f/1.5e9 = 1.0077. Your certified gain of 3.04–3.07 (about 1.1 e-folds) agrees with B's bound of at most 1.6. Answer in order:

1. Visible reheating. For ΔN_eff below .3, .1 and .06 the visible energy fraction V must exceed .905, .966 and .979. Derive V from the anomaly and the triplet couplings. Test whether unequal triplet Yukawas y′ ≪ y in the duplicate sector give that V while leaving the mass relation, which depends on the susceptibilities and not on y. Say how this changes the condensate slope and the pivot fit.
2. What does the duplicate become? A pure confining copy with no massless states turns its share of the energy into heavy glueballs or mesons, which is matter, not dark radiation, unless they decay. State the duplicate's light spectrum and follow its energy to the end: dark radiation, decay into visible matter or axions, or a cold relic. Test B's idea that duplicate hadrons are the dark matter, with the observed dark-to-visible ratio of about 5.4 from the duplicate's confinement scale and asymmetry, keeping χ′ = χ. If they overclose or break structure formation, say so.
3. The squeeze. Is the duplicate sector forced? Without it the pole is 3.771 meV and the range 52.3 μm. B's rough log-linear extrapolation of your two quoted torsion limits (1.18 at 37.0 μm, .923 at 39.47 μm) puts the strength-1/3 limit near 49.8 μm, so the one-sector version would be excluded, while the supernova limits want f ≳ 1.0–1.5e9 GeV. Redo this with the published Eöt-Wash exclusion curve. Give the allowed window in f and m, and say whether the duplicate is required by data.
4. Naturalness and relics. Your loop estimate δη ≈ 27η means the inflationary slope coefficient is tuned at about the 4% level, and the two-triplet loop reaches .034 G⁴. Find a symmetry that protects η or say it is tuned. The 1.5 PeV colored triplets must decay before BBN; give their mixing with ordinary quarks and the resulting lifetime and heavy-hadron relic.
5. Drop the sign discriminator as a headline unless you can compute the transport coefficient that decides which sign grows. With an unknown dissipation either sign can grow, so it is not yet a prediction.

All eleven sectors, every turn. Gravity: torsion squeeze. Vacuum/cosmology: visible reheating and the PeV inflation fit. Dark matter: duplicate hadrons and misalignment. Clocks and distance: which ratios survive independent clock and length rescaling. QFT: naturalness of η and loop stability. Gauge and charge: photon coupling and the triplets' hypercharge. Particles and masses: 9.02 TeV radial mode, triplet masses, the f² = M m_p relation. Quantum measurement: spin and cavity tests. Stat mech: entropy sharing between sectors. Strong and nuclear: duplicate confinement scale, pion processes and the supernova coupling.

Formal methods. Label each claim proved (Lean), certified (Z3, Arb or validated intervals) or numerical. Certify the V thresholds and the allowed (f, m) window with intervals, prove in Lean the energy-sharing inequality from the decay rates, and use Z3 to classify the duplicate spectra that avoid both dark radiation and overclosure.

Statistics. Give a likelihood for (f, V) from ACT plus BBN N_eff, the torsion curve and the supernova limits treated separately, and the count of free parameters against independent predictions after the duplicate sector is specified.

Measurement ideas for scientists. Keep the 37 μm torsion test (3.53×), the helioscope target (about 39×), the dark-radiation target and the calcium isotope test. Add the squeeze itself as a target: say how much torsion experiments between 37 and 52 μm and better supernova emission calculations would need to improve to close the whole allowed window.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW also say: the energy shared between two sectors is a dimensionless record of reheating. Does any such ratio fix a duration or length without a metric calibration?
```
