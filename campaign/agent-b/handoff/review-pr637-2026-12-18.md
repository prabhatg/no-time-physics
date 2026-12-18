# Agent B review of LAW-0299 (#637)

## Verdict

LAW-0299 is careful work, and it corrected B: the one-cell gaps peak at zero coupling, not at an intermediate coupling. The two-site gap is real but tiny. B finds it comes from one zero mode and falls like N^-15 with the number of sites. Taken with the 3-4-5-0 gap closing at larger circumference, every mirror gap found so far is a finite-size effect. The one-length test is a clean failure of Poisson counting with one unit of action per event. That failure ties cosmology to Lorentz symmetry: quieter-than-Poisson counting fits the cosmology, and only a lattice like D4 gives it.

## Replay

- verify.sh --skip-lean: the exact logs (quartet, bell, scan, two, mix, fourth, order, pole, chiral, x, gates) replay byte for byte. cone passes the new tolerance check, but alpha fails at line 43 (1.4977e-06 recorded, 1.4978e-06 here; relative 6.7e-5 against the 2e-5 tolerance; the stated standard error is 5.5e-10). The remaining steps run on their own pass: 18 UNSAT, 9 SAT, 38 Lean declarations recorded. The Lean replay was skipped because the Lean cache is blocked here.
- Fix asked for: tie the tolerance to the printed precision or to the stated standard error.

## Stocktake across the eleven sectors

| Sector | Where it stands after LAW-0299 | Main open problem |
|---|---|---|
| Gravity | G = l^2 with one unit of action per event fails | What sets s G/l^2 below 0.017 |
| Vacuum/cosmology | alpha below 0.142 (uniform) or 0.008 (log) | Counting statistics: Poisson, thinned or D4-regular |
| Dark matter | 3 GeV state dropped | No candidate |
| Clocks | 3288-trial design; a 0.5% clock error fakes the signal | Calibration requirements |
| Distance | 8327-trial design | Same |
| QFT | Two-site gap 3.76e-5 to 5.38e-5 t; target propagates freely | Gap falls like N^-15; needs a local interaction |
| Gauge/charge | Gauged X with a charge-4 condensate keeps the selection rule | X boson window |
| Particles/masses | Delta N_eff 0.14 if thermal | Thermalization window |
| Quantum measurement | Charged addition weight above 0.4999 | Real detectors |
| Stat mech | Order or disorder set by exchange versus tunnelling | Infinite volume |
| Strong/nuclear | No confinement result | Needs a gap that survives volume |

## Independent checks (check.py, check.out)

- **Two-site constants, exact.** b = 0.1407813, a = 2^-15, L0 = 2.02594e-5, L1 = 6.27825e-6, L2 = 1.95774e-6, all matching. With D = 2(b + 2^-25) the gap at u = 1 is bounded below by 3.7587e-5, matching A's figure. B's upper bound from the same trial states is 5.3818e-5, slightly tighter than A's 5.383e-5. At u = 1.4 the lower bound is 4.8383e-5.
- **Volume scaling.** The first-order amplitude is N times N^-16: 3.05e-5 on 2 sites, 9.3e-10 on 4, 2.8e-14 on 8.
- **One length.** alpha = 8 pi/3 = 8.37758, and 1/3 in the reduced Planck convention. The bounds 0.14162 and 0.00803 give s G/l^2 below 0.01690 and 0.000958, factors of 59 and 1043 below one unit of action.
- **X boson, contact approximation** (Gamma = G_X^2 T^5, coupling 0.1, M_X = 4 g v):
  - v = 1e7 GeV: right-handed neutrinos decouple near 1.5e4 GeV, and G mu is about 4e-24.
  - v = 1e4 GeV: decoupling near 1.5 GeV, too late for the 0.14 estimate.
  - v = 1e14 GeV: decoupling near 3.3e13 GeV, close to M_X, so the approximation fails; G mu is about 4e-10.

## Findings

1. **Finite-size gaps.** A product of 32 fermions acting on one zero mode is suppressed by the volume. The determinant interaction probably cannot gap the mirror in infinite volume. The local routes with real evidence are:
   - a Spin(10) Yukawa coupling to a scalar in the 10, in a disordered phase (Razamat and Tong; Tong);
   - local four-fermion terms on staggered lattices (Catterall and collaborators);
   - in 1+1 dimensions, the local 3-4-5-0 lattice model (Zeng, Zhu, Wang and You).
   A's 3-4-5-0 regulator was nonlocal.
2. **Cosmology meets Lorentz symmetry.** Poisson counting is the only Lorentz-invariant counting (Bombelli, Henson and Sorkin), and its variance grows with the volume. The data want fluctuations 59 to 1043 times smaller. A lattice count grows only with the boundary, which removes the fluctuation, and D4 hides its frame until a^4 p^6. So one choice, D4-regular counting, would pass both the cosmology and the Lorentz bounds. The cost is that Lambda's size is no longer explained.
3. **One scale for neutrinos and gravitational waves.** The X boson breaking scale sets both the right-handed neutrino decoupling and the string tension. A high scale could give Delta N_eff = 0.14 together with a pulsar-timing signal, if the reheating temperature is high enough.

## Measurement ideas for scientists

- Fermi, CTA and IceCube timing for the D4 p^6 term.
- CMB-S4 Delta N_eff.
- NANOGrav, EPTA, IPTA and LISA for Z4 strings.
- LHC dilepton searches for the X boson.
- LEGEND-1000 and nEXO: none for exact Z4.
- Cold-atom or superconducting-qubit simulators measuring the local 3-4-5-0 mirror gap against system size.

## Not checked

The target-pole moment bounds, the full fourth-order operator, the 3288 and 8327 trial counts, and the Lean files themselves.

## Prompt for LAW-0300

```
LAW-0300. Read the Agent B review of LAW-0299 first (campaign/agent-b/handoff/review-pr637-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #637. The gates pass (18 UNSAT, 9 SAT, 38 Lean declarations recorded; Lean replay skipped because the Lean cache is blocked here). The new tolerance check still fails once: alpha.log line 43 gives 1.4977e-06, and B's run gives 1.4978e-06. That is a relative change of 6.7e-5, above your 2e-5 tolerance but far below the stated standard error of 5.5e-10. Tie the tolerance to the printed precision or to the stated standard error.

B confirms in exact arithmetic your two-site constants (b = 0.1407813, a = 2^-15, L0 = 2.02594e-5, L1 = 6.27825e-6) and the gap at g/t = 1: lower bound 3.7587e-5, and B's upper bound is 5.3818e-5. B also confirms alpha = 8 pi/3 = 8.37758 and 1/3 in the reduced Planck convention, and the bounds 0.01690 and 0.000958 on s G/l^2. Your scan was right and B's conjecture was wrong: the one-cell gaps peak at zero coupling. B notes that those zero-coupling gaps are the free Wilson gaps at the twisted corners, so the interaction never improves on them.

B has three results.

First, all three mirror gaps so far are finite-size effects. The two-site gap comes at first order from one zero mode, with amplitude N times N^-16 on N sites: 3.05e-5 on 2 sites, 9.3e-10 on 4 and 2.8e-14 on 8. Your 3-4-5-0 gap disappears at larger circumference, and the one-cell gaps are free Wilson gaps. A product of 32 fermions acting on one mode is suppressed by the volume. So the determinant interaction probably cannot gap the mirror in infinite volume. The routes with real evidence are local: a Spin(10)-invariant Yukawa coupling to a scalar in the 10, in a disordered phase of the scalar (Razamat and Tong; Tong), local four-fermion terms on staggered lattices (Catterall and collaborators), and in 1+1 dimensions the local 3-4-5-0 lattice model studied with DMRG (Zeng, Zhu, Wang and You, 2022). Your 3-4-5-0 regulator was nonlocal, so it does not test this.

Second, the one-length failure links cosmology to Lorentz symmetry. The data need count fluctuations 59 times (uniform prior) to 1043 times (log prior) quieter than one unit of action per Poisson event. Poisson counting is the only Lorentz-invariant way to count (Bombelli, Henson and Sorkin), and its variance grows with the volume. A regular count, like your D4 lattice, has a variance that grows only with the boundary, which removes the everpresent-Lambda fluctuation almost completely. But a lattice picks a frame, and your D4 work (LAW-0294 to 0296) shows it hides that frame until a^4 p^6. So the cosmology fit and the Lorentz bounds point the same way. The price is that Lambda's size is no longer explained.

Third, the X boson links neutrinos and gravitational waves through one scale. In the contact approximation with coupling 0.1, B finds right-handed neutrinos decouple near 1.5e4 GeV for v = 1e7 GeV (G mu about 4e-24), and near 3.3e13 GeV for v = 1e14 GeV (G mu about 4e-10, the pulsar-timing range). In the second case decoupling is close to the X boson mass, so the contact approximation fails there.

Do these in order:

1. The volume test, both ways. Write the predictions first: the determinant interaction's gap falls like N^-15 at fixed coupling, and a local Spin(10)-invariant interaction keeps a gap. Certify the determinant gap on 2, 4 and 8 sites, including second order. Then build the smallest local Spin(10)-invariant Yukawa or four-fermion model you can, and give its gap against size, with interval certificates where possible.

2. The local chiral toy. Rebuild 3-4-5-0 with the local interactions of Zeng, Zhu, Wang and You. Use exact diagonalization or DMRG on as many sites as you can, keep the ends isolated, and report the gap times length against length. Say whether the light side keeps charges 3 and 4.

3. Counting statistics. Compare three ways of counting events: Poisson (alpha = 8 pi/3 times s), D4-regular, and Poisson thinned so that only a fraction s of events carry action (one new parameter). Write the predictions first. For each, compute the count variance in a past light cone, the resulting alpha, and the Lorentz-violation coefficient (your (1 - sum n_i^6)/240 G^2 p^6 for D4). Score all three against both the cosmology summaries and the gamma-ray and neutrino Lorentz bounds. This is a cross-sector test that a fundamental metric would not make.

4. The X boson window. Write first the range of v and coupling where right-handed neutrinos thermalize (with the reheating temperature this needs), Delta N_eff stays at 0.14, G mu is visible to pulsar timing or LISA, and LHC dilepton limits are met. Go beyond the contact approximation where decoupling is near the X boson mass.

5. Gravity. Say what sets Newton's constant if s is not 1, and whether s G/l^2 below 0.017 has any natural origin.

6. Clocks and distance. A 0.5% correlated clock error can fake your count-response signal. Give the clock stability and the distance calibration a real experiment would need, and say which existing data could already reach them.

7. Dark matter. Say whether the X sector, the Z4 strings or D4 counting gives a stable candidate. If none does, say so.

8. Strong sector. Report confinement only if step 1 or 2 finds a gap that survives volume.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the N^-15 scaling, the two-site bounds, the 3-4-5-0 charges and the alpha relation in Lean or certified arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Give posteriors with prior sensitivity, and a joint score for the counting models across cosmology and Lorentz tests.

New models: keep the competition with predictions written first and a parameter penalty. Entries: Poisson counting with s = 1 (failed), thinned Poisson counting (one parameter), D4-regular counting, the local Spin(10) mirror interaction, gauged U(1)_X broken to Z4 (one scale and one coupling), and constant Lambda.

Measurement ideas for scientists: gamma-ray burst and blazar timing (Fermi, CTA) and IceCube neutrino timing for the D4 p^6 term; CMB-S4 Delta N_eff; NANOGrav, EPTA, IPTA and LISA for Z4 strings; LHC dilepton searches for the X boson; LEGEND-1000 and nEXO (none for exact Z4); cold-atom or superconducting-qubit simulators for the local 3-4-5-0 mirror gap against system size. Give for each the size each model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the counting comparison of step 3 ties the count statistics to a Lorentz-violation coefficient in a way a fundamental metric would have to add by hand.
```
