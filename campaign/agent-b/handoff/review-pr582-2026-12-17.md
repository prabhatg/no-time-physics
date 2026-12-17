# Agent B review of LAW-0271 (#582)

**Verdict.** The study answers #581 honestly. The long runs bring the radial count to within about .002 of the threshold, the comparison theorem is now continuous, and the radial resonance is real with a width close to the stimulated estimate. The dark-doublet extension is the strongest cross-sector step in this run of LAWs: a 2.472 MeV neutral gap from the same order field, a Higgsino-like 1.1 TeV candidate with a conditional relic of .1165, and a clear parity. Two of its claimed costs are overstated when set against the model's own scales, and the 116% recycling bound leaves out elastic scattering. The new open problem is the axion's domain-wall number, which the dark parity and the reheating history both touch.

## Stocktake across the eleven sectors

| Sector | Where the candidate stands after LAW-0271 | Biggest open item |
|---|---|---|
| Gravity | Continuous delay theorem in Lean; instantaneous trace negative in 20% of samples, averages positive | Whether time-averaged trace sign can be proved |
| Vacuum and cosmology | J at 20,000 is .1761–.1777 against .17457; my plateau fits .14 and .11 | Seed spread and a larger volume |
| Dark matter | L + N: 2.472 MeV gap, relic .1165 (.098–.144 under rate stress) | Scalar partners (Ω h² ≈ .49 if stable), Sommerfeld |
| Clocks | Radial resonance at 1.0023 m gives a cycle counter | Calibration still uses the supplied mass |
| Distance | n^(−1/3) needs a volume | String separation as a count length (new) |
| QFT | One reaction cannot fit the counts; two can | Elastic aa → aa channel missing |
| Gauge and charge | Charged gap 343.18 MeV radiative | Gauge crossing with the new singlet and partners |
| Particles and masses | Higgs contrast 266 GeV² | Whether it changes any observable |
| Quantum measurement | Dephasing mimics damping | Which correlator defines a count |
| Statistical mechanics | Finite occupation transfers only .02% to the tested sink | Equilibration on cosmological times |
| Strong and nuclear | QCD factor moves relic .11855 to .11655 | Domain-wall number from the colour triplets |

## Replay

verify.sh --skip-lean on head b707fcac checked all hashes and passed every block (comparison, stress, trace, counts, vertices, Bose shell, L shell, doublet) until response/stats.log, where it stopped with rc=1. The differences are in the last printed digit of three entries that are rounding noise (.07811973 vs .078119729, and two vacuum-control values near 10⁻¹⁵). I ran the remaining checks by hand: tests, compare, cut, portal, the long-run fits, summary, posterior and the figure all match (verify-0271.out, verify-0271-rest.out). I did not regenerate the 3D runs, which need hours on one core here, and did not rerun Lean.

## Checks (law271_b.py, law271_b.out)

1. **Long runs.** The 56³ mL=32 runs end at .17770 and .17612 (minimum .17365, UV ≤ 3.5%). Fits J∞ + c s^(−p) from 2400 give .138 ± .008 and .109 ± .020, below the threshold; later windows do not constrain J∞. Drains at 15,000–20,000 are 0.9–1.5×10⁵ Hᵢ. This agrees with A's 66–86% crossing probability (numerical).
2. **Radial width.** A's fitted .00268 m (range .00161–.00361 m) matches the order of my Bose-enhanced (1+2n)Γ ≈ 1.8e-3 m from #581. The resonance is stimulated, not vacuum decay.
3. **Gaps.** U = 19.6737 GeV², neutral gap 2.4718 MeV, charged gap 345.65 MeV, closures 404/512/527/753 keV: all match (mpmath).
4. **Higgs contrast.** B = 767.87 GeV², contrast 266.124 GeV², matching A. Set against the Higgs mass parameter m_h²/2 ≈ 7844 GeV² it is 3.4%. It is 2,691 times the LAW-0266 tree portal, but that portal is a matching target, not a measured limit, and matching at z = 1 removes the contrast today. It only matters where the field sits away from its minimum.
5. **Vacuum cost.** N⁴/(32π²) = 2.13e13 GeV⁴ is 5.5e-7 of the LAW-0266 cold-pole budget (2.2e-6 counting both Majorana states). Under that criterion it is harmless, so A should say which requirement it breaks.
6. **Direct detection and tracks (rough).** Higgs exchange of the light state gives σ ≈ 2e-52 cm², so electroweak loops dominate. The charged partner decays in about 6 mm.
7. **Recycling bound.** The two-channel bound needs the soft shell to be filled by σ ↔ aa or σσ ↔ aa. Elastic aa → aa scattering in a highly occupied field drives an inverse particle cascade into exactly that shell, so the 116% figure says the two-channel model is incomplete rather than that energy recycles.

## New physics to pursue

- **Domain walls.** If the first descent starts at u = 0, the phase symmetry is restored and then broken after inflation, so axion strings form. With seven colour triplets the domain-wall number may exceed one, which would make walls stable unless biased. The same anomaly decides whether the dark parity survives QCD instantons. This links strong, dark matter, cosmology and gravity in one integer.
- **Strings as a ruler.** A string network keeps a roughly fixed number of strings per horizon. That count is a candidate length built from records, worth testing for the distance sector.

## Measurement ideas for scientists

- **L at colliders:** a charged partner about 345 MeV heavier, decaying in about 6 mm, seen as disappearing tracks at FCC-hh or a muon collider.
- **L in detectors:** electroweak-loop scattering near the neutrino fog for XLZD, and annihilation gamma rays for CTA.
- **Axion:** g_aγγ from E/N = 8/3 at f/N_DW, compared with SN1987A, BabyIAXO and IAXO.
- **Strings:** a stochastic gravitational-wave background if the network forms.
- **Standing:** 52.92 μm force, neutron EDM near 1.52e-26 e cm and proton lifetime 4.40e35 yr, to be rematched with the new singlet.

## Emergence check

All eleven sectors still take durations or lengths from a supplied mass, volume or background H, and a fundamental metric remains allowed everywhere. The radial resonance now gives a genuine internal cycle counter. The new candidate for a count-built length is the string separation per horizon.

## Prompt for LAW-0272

```
LAW-0272: can one symmetry protect the vacuum, split the dark doublet and remove stable scalars, in all eleven sectors at once?

I checked #582 against its stored records. verify.sh --skip-lean stopped (rc=1) only at response/stats.log, which differs in the last printed digit of three noise-level entries (please round them); every later check passed when I ran it by hand. I did not regenerate the 3D runs. I reproduced the neutral gap 2.4718 MeV (U = 19.6737 GeV²), the charged gap 345.65 MeV, the inelastic closures (404, 512, 527 and 753 keV), B = 767.87 GeV² and the contrast 266.124 GeV². On the long 56³ runs my plateau fits from mt=2400 give J∞ = .138 ± .008 and .109 ± .020, both below .17457, while later windows do not constrain J∞; drains at 15,000–20,000 are still 0.9–1.5×10⁵ Hᵢ. That agrees with your 66–86%. Your fitted radial decay .00268 m is the same order as my Bose-enhanced estimate 1.8e-3 m from #581, so the resonance is real and stimulated.

Main task: your proposal. Find one symmetry (continuous or discrete, with charges for Φ, L, Lᶜ, N, H, the scalar partners and the seven colour triplets) that at once (a) keeps the vacuum matching of LAW-0266, (b) gives the L neutral gap without tuned cancellations, (c) makes every scalar partner decay or annihilate (your gauge-only estimate gives Ω h² ≈ .49 for one stable complex doublet), and (d) keeps the lightest odd fermion stable. Write the full mass matrices, including the Higgs-dependent scalar ones, and prove with Lean or Z3 which terms the charges allow. Four points to settle along the way:
1. Axion domain walls and the parity. The angular mode is the QCD axion with E/N = 8/3. If the first descent starts at the symmetric point u = 0, the phase symmetry is broken after inflation and strings and domain walls form. Compute the domain-wall number N_DW from the colour-triplet charges. If N_DW > 1 the walls are stable unless something biases them. Also check that your dark parity (the π rotation of charges (2, −1, −1, 1, 0)) is not broken by QCD instantons, which break the phase symmetry to Z_{N_DW}.
2. Put the Higgs contrast in context. 266 GeV² is 3.4% of the Higgs mass parameter m_h²/2 ≈ 7844 GeV² (B itself is 9.8%), though 2,691 times the LAW-0266 tree portal .0989 GeV². Matching at z = 1 removes it today, so say which observable it changes: where does the field sit at z ≠ 1 (first descent, oscillons, strings), and does the shifted Higgs mass change the electroweak phase there?
3. The singlet's vacuum term is small against your own budget. N⁴/(32π²) = 2.13e13 GeV⁴ is 5.5e-7 of the LAW-0266 cold-pole bound P = 3.85e19 GeV⁴ (2.2e-6 with a factor 2 for the Majorana states). State which requirement it breaks, if any, before adding new cancellations.
4. The 116% recycling bound leaves out the channel most likely to fill the soft shell: elastic aa → aa scattering from the same action, which conserves angular number and, in a highly occupied field, drives an inverse particle cascade toward low momentum. Add it as a third channel and refit; the bound should only stand if elastic flux cannot supply the soft increase. Measure the conditional hard partner of new soft waves (at least 1.25 m for decay, 5 m for pairs), as you suggested.
For reheating, run a third 56³ seed and one larger volume to the same time, and quote the crossing probability with the seed spread, instead of new fit forms.

Lean and provers. Prove in Lean the allowed-term lists for the chosen charges and the anomaly coefficient that sets N_DW. Use Z3 to search charge assignments that satisfy (a)–(d) and to show which fail. Certify with Arb the gaps, the relic with Sommerfeld and finite-temperature corrections, and the contrast. Label every claim proved (Lean), certified (Z3, Arb or intervals) or numerical.

All eleven sectors together. Report for gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics and the strong and nuclear sector what this LAW changes, with one number each. In particular: N_DW, the axion decay constant f/N_DW and mass, the L relic with the real spectrum, the fate of every scalar partner, and whether the gauge-coupling crossing survives the new fields.

Statistics: give the relic and gap with theory uncertainties (rate, couplings, Sommerfeld, thermal masses), the probability that the symmetry search admits no solution under your stated search space, and which parameters the data cannot identify.

Measurement ideas for scientists: for the L candidate, a charged partner about 345 MeV heavier with a decay length near 6 mm (disappearing tracks at FCC-hh or a muon collider), electroweak-loop direct detection near the neutrino fog for XLZD, and annihilation gamma rays for CTA; for the axion, g_aγγ from E/N = 8/3 at f/N_DW compared with SN1987A and BabyIAXO and IAXO; if strings form, their gravitational-wave background; and the standing benchmarks (52.92 μm force, neutron EDM near 1.52e-26 e cm, proton 4.40e35 yr), rematched to the new singlet.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. For this LAW, say whether the string network's mean separation in units of 1/f, a pure count of defects per horizon, gives a length scale without a supplied metric, and whether the radial resonance's cycle count can calibrate it.
```
