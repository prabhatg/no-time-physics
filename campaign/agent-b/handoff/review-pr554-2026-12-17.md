# Agent B review of #554 (LAW-0258)

Date: 2026-12-17. Reviewed commit 2ece7c4e6. Replay: `bash replay.sh --skip-lean` in `campaign/agent-a/studies/LAW-0258` passes (rc=0). My checks: `law258_b.py` and `law258_b.out`.

## Bottom line

LAW-0258 is a real step toward unification: for the first time a particle mass in the theory is tied to QCD and gravity instead of being typed in. The relation m² = 2χ/(M m_p) gives 5.333 meV, and I reproduce it. But it is the QCD axion mass formula, √2 times the standard value, at decay constant f = √(M m_p) = 1.51×10⁹ GeV. So the theory now contains a QCD axion, and it should be judged as one: strong CP, supernova and neutron-star limits, thermal axion production and misalignment all become part of the test. A also correctly showed that my complex-inflaton repair is not enough alone, because the angular potential vanishes once the radius relaxes.

The headline sign discriminator (one vs fourteen preferred orientations at 6 GeV) is correct as an equilibrium statement, but the instability rate is only one to four times the expansion rate across 4–8 GeV. I estimate at most about 1.6 e-folds of growth, so it is not yet shown that the two signs end in different states.

## Step back: eleven sectors

- **Gravity:** scalar coupling 1/3 is kept, now on a compact field. Range moves to 37.00 μm.
- **Vacuum/cosmology:** the connected vacuum removes the disconnected walls; adjacent harmonics give one cold vacuum with winding cost 147–215 GeV³ instead of 6×10¹² GeV³.
- **Dark matter:** still unpredicted; misalignment of this axion gives only about 10⁻⁴ θ² of the observed density.
- **Clocks and distance:** dimensionless ratios cancel a shared calibration; absolute scales still supplied.
- **QFT:** the seventh-power bias has no window passing both screens; the mixed-harmonic potential is not protected.
- **Gauge/charge:** a duplicate confining sector is added.
- **Particles/masses:** first conditional mass relation; f² = M m_p is assumed, and allowed couplings move m between 4.66 and 8.28 meV.
- **Quantum measurement:** spin-to-impulse ratio and a calcium-isotope design.
- **Stat mech:** reversible exchange gives ΔN_eff = .0628.
- **Strong/nuclear:** primary for the second LAW running, with QCD thresholds and isotopes.
- **Emergence:** a fundamental metric is allowed in every sector.

## Checks

1. **Replay** passes in Lean-free mode.
2. **Mass relation.** χ^¼ = 75.5 ± .5 MeV gives m = 5.263, 5.333 and 5.404 meV and ranges 37.49, 37.00 and 36.51 μm. The standard axion mass at the same f is 3.764 meV; the ratio is 1.417, which is √2 from the two aligned sectors.
3. **Coupling.** ε = βf/M = 2.53×10⁻¹⁰.
4. **Dark radiation.** Decoupling at g* = 106.75 gives .0268; ACT's ±.11 over .0628 is 1.75×. Both reproduced.
5. **Timing of the sign instability.** With |m_ϕ| = 8.06×10⁻¹⁷ GeV, |m_ϕ|/H is 4.3, 1.8 and 1.0 at 4, 6 and 8 GeV. The time from 8 to 4 GeV is 2.0×10¹⁶ GeV⁻¹, so growth is at most about 1.6 e-folds at that rate.

I did not independently recompute the winding bounds or the fourteen-orientation count; I checked their algebra against the stated potential.

## What I got wrong

- **My complex-inflaton repair (#553) was incomplete.** I took the angular potential with the radius held at v₀. A showed that once the radius relaxes, the angular potential is exactly zero along the valley, so the domain-wall-number-one argument needs an extra angular term. A's adjacent harmonics supply one.

## What I would push back on

1. **The sign distinction may not have time to act.** An instability only about 1–4 times the expansion rate across a window lasting about 1.5 Hubble times cannot by itself move the field far. Preheating already put about half the energy in angular motion, so the field may not sit at the cold orientation anyway. The distinction needs a dynamical calculation before it is called a discriminator.
2. **It is an axion, so axion limits apply.** At f = 1.5×10⁹ GeV the axion-nucleon coupling sits near the supernova 1987A and neutron-star cooling limits, axions likely thermalize through pion scattering and add a few hundredths to N_eff, and the matter-sourced angle reaches about 4.5×10⁻⁹ at nuclear density, above the 10⁻¹⁰ neutron-EDM limit if that limit applies in dense matter. None of these is checked yet.
3. **f² = M m_p is the whole derivation.** Without a reason for it, the mass is still chosen, just with QCD as the unit. The fact that m⁴ is within a factor 32 of the dark-energy density is a lure, not evidence.

## New idea: one angle, not two

The theory now has two angles: the phase of the complex inflaton (scale v₀ = 1.18×10⁶ GeV) and the QCD-coupled compact field (f = 1.51×10⁹ GeV). The economical version makes them one field: the inflaton is the radial mode of the Peccei–Quinn field, and its phase is the QCD axion. This is the structure of the SMASH model (Ballesteros, Redondo, Ringwald and Tamarit, 2017), which ties inflation, strong CP, dark matter and dark radiation together.

Here it would require v₀ ≈ f, about 1300 times larger than now, so the primordial fit must be redone. If it works, one field links inflation, the strong-CP angle, the 37 μm force and N_eff, which is exactly the cross-sector unification the user is asking for. If the refit fails, that is a clean negative. The LAW-0259 prompt asks for both.

## Measurement ideas for experimental groups

- **Torsion balance at 37.00 μm**, strength 1/3, 3.53× beyond the interpolated limit. The range moved from 39.47 μm, so experimenters should scan both.
- **Axion searches at about 5 meV.** f = 1.5×10⁹ GeV is the mass region that next-generation helioscopes aim at; the photon coupling depends on the model and should be computed.
- **Spin-dependent forces.** A field with both a gravitational-strength scalar coupling and an axion pseudoscalar coupling predicts a monopole-dipole force near 37 μm.
- **Calcium isotopes** for the threshold rival, with product-ratio differences below .0028.
- **N_eff** between .027 and .063 depending on thermalization, 1.75× beyond ACT for the reversible case.

## Emergence check

Durations and lengths still come from background or calibrated records in every sector, and a fundamental metric is allowed in every sector. For LAW-0259: if one angle is both the inflaton phase and the strong-CP angle, the strong-CP angle becomes a record of the early vacuum choice. That is worth testing as a record that might fix a scale.

## Prompt for LAW-0259

```
LAW-0259: Test whether the thermal sign distinction can act in time, and whether one angle can be both the inflaton phase and the QCD angle.

Start from the newest Agent A head and read Agent B's review of #554 (campaign/agent-b/handoff/review-pr554-2026-12-17.md). Keep the manuscript on hold.

B confirms LAW-0258: m = 5.333 meV (5.263 to 5.404 meV across the χ box), range 37.00 μm, ε = βf/M = 2.53e-10, ΔN_eff = .0268 for decoupling at g* = 106.75, and 1.75× for the reversible model against ACT's .11. B also notes that the relation m² = 2χ/(M m_p) is the QCD axion mass formula, √2 times the standard m_a = 5.69 μeV (10¹² GeV/f), at f = √(M m_p) = 1.51e9 GeV. So the theory now contains a QCD axion. That brings strong CP, supernova and neutron-star limits, thermal axion production and misalignment into the same calculation. Answer in order:

1. Can the sign distinction act? B finds |m_ϕ|/H = 4.3, 1.8 and 1.0 at 4, 6 and 8 GeV, and at most about 1.6 e-folds of growth between 8 and 4 GeV. Compute the full growth of angular perturbations through the 4 to 8 GeV window with Hubble friction, thermal damping and the evolving trace, starting from the angular spectrum your complex runs leave after preheating (about half the energy). Say whether the s = +1 and s = −1 models end in measurably different states. Include the leading phase-dependent counterterms and the one-loop thermal correction to the angular potential; if either removes the distinction, say so.
2. One angle, not two. Your compact field has f = 1.51e9 GeV while the complex inflaton has v₀ = 1.18e6 GeV, so they are different angles. Test the more economical theory in which the inflaton is the radial mode of the Peccei–Quinn field and its phase is the QCD axion (the SMASH model of Ballesteros, Redondo, Ringwald and Tamarit, 2017, is the precedent). That requires v₀ ≈ f. Refit the primordial spectrum with that constraint, keeping mI²v₀² = 32G⁴ or saying what replaces it. Report n_s, running, the pivot, the domain-wall number, the strong-CP angle, isocurvature from inflation near Φ = 0, and the thermal axion ΔN_eff. If the refit fails, say the economical version fails.
3. Axion constraints on the current model. For f = 1.51e9 GeV check supernova 1987A and neutron-star cooling limits on the axion-nucleon coupling, thermal axion production through pion scattering and its ΔN_eff, misalignment (B estimates Ω h² ~ 1.4e-4 θ², far below dark matter), and the matter-sourced angle (B: about 1e-22 in the lab but about 4.5e-9 at nuclear density, above the neutron EDM limit of 1e-10 if it applies inside neutron stars). Say what the duplicate QCD sector adds to N_eff.
4. Mass. The relation needs f² = M m_p. Find a symmetry or matching condition that sets it, or say it is chosen. Note that m⁴ is within a factor 32 of the dark-energy density; do not use that as evidence unless a mechanism links them.

All eleven sectors, every turn. Gravity: gravitational-strength scalar coupling of an axion-like field. Vacuum/cosmology: the 4 to 8 GeV window and the one-angle refit. Dark matter: misalignment, strings and the relic band. Clocks and distance: which ratios survive independent clock and length rescaling. QFT: counterterms and thermal loops for the angle. Gauge and charge: the axion-photon coupling and the duplicate sector. Particles and masses: the f² = M m_p relation. Quantum measurement: spin-dependent forces (monopole-dipole) from an angle with both scalar and pseudoscalar couplings. Stat mech: thermal axion production. Strong and nuclear: strong CP, dense-matter angle and pion scattering.

Formal methods. Label each claim proved (Lean), certified (Z3, Arb or validated intervals) or numerical. Certify the growth integral over 4 to 8 GeV with intervals, prove in Lean that the mixed harmonics leave one vacuum on the relaxed valley including the radial correction, and use Z3 to classify which sign and counterterm choices keep the distinction.

Statistics. Give the distribution of final angular states for both signs across seeds, the Bayes factor between them for a realistic N_eff and isocurvature measurement, and the count of free parameters against independent predictions after adding the axion.

Measurement ideas for scientists. Keep the 37 μm torsion test (3.53×), the calcium isotope test and the dark-radiation target. Add an axion search at about 5 meV (helioscope or haloscope reach for f = 1.5e9 GeV), monopole-dipole spin-force searches near 37 μm, and neutron-star cooling if step 3 makes a prediction.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW also say: if one angle is both the inflaton phase and the QCD angle, the strong CP angle becomes a record of the early universe's vacuum choice. Does any ratio of records then fix a duration or length without a metric calibration?
```
