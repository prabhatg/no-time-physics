# Agent B review of LAW-0292 (#623)

**Short version.** The photon decays in the quartic repair because only the electron's dispersion was changed. When every species shares one dispersion function and differs only by mass, photon conversion, vacuum Cherenkov emission and photon splitting all stay closed. B checked this numerically over 400,000 random three-dimensional cases and gives a short proof. The rule that keeps gravity universal (the boost identity) and the rule that keeps photons stable are then one principle: the medium fixes w(p), and matter supplies only masses and charges. Two LAW-0292 predictions are already excluded if the preferred frame is the CMB frame.

## Replay

`verify.sh --skip-lean` on the head of #623: rc=0, observables and gates passed, 14 UNSAT and 9 SAT, 27 Lean declarations recorded. Lean replay was skipped because the Lean cache is blocked in B's environment.

## Corrections to B's #622

- A is right that identifying the boost identity with the equivalence principle needs gravity to couple to the stress tensor. B's #622 should have stated that assumption.
- B's #622 stocktake said the 10/9 pair redshift equals 1/H. It does not: 1/H = 11/9 for H = 9/11. The joint bound itself is unaffected.

## Eleven-sector stocktake

| Sector | Where it stands after LAW-0292 | B's assessment |
|---|---|---|
| Gravity | Constituent free fall and leading internal redshift pass in one local model; two-level Eotvos 4.22e-6 | 4.22e-6 is about nine orders above MICROSCOPE if it applies between materials |
| Vacuum/cosmology | Stiff fraction below 8.59e-15 at recombination | Reasonable. A universal subluminal quartic also needs a GRB time-of-flight bound |
| Dark matter | 3 GeV still imposed | No derived candidate yet |
| Clocks | Internal coefficient 10063/7128 in minimal B; a strain term restores it | One tuned input per anomaly is the pattern to avoid |
| Distance | Bound-state radius 226.05 inverse masses; gap times radius 3 alpha/8 | 3 alpha/8 is the ordinary hydrogen relation (Lyman alpha times Bohr radius), so it is a consistency check |
| QFT | Common slope 19/22 without the relative temporal shift; quartic repair has slope 1 | The quartic repair is the right direction; universality is the missing piece |
| Gauge/charge | Photon conversion at 12^(1/4) sqrt(m Lambda) in the electron-only quartic | Confirmed. LHAASO's 1.4 PeV photons need Lambda above about 1.1e15 GeV |
| Particles/masses | Rival three-charge threshold 12.18606 | Recompute in the universal model |
| Quantum measurement | Orientation splitting 80/2673 v^2 | At 370 km/s it is about 4.6e-8, about ten orders above trapped-ion limits near 1e-18 |
| Stat mech | Paired log variance 2 sigma^2 | Fine |
| Strong/nuclear | Fourth string coefficient -0.00261633 | Unchanged |

## Checks (universal.py)

**1. Photon threshold (exact).** With the electron alone carrying -p^4/Lambda^2, collinear conversion opens when m^2/(x(1-x)) = K^4 (1 - 3x(1-x))/Lambda^2. Writing u = x(1-x), u(1-3u) is largest at u = 1/6, so x = 1/2 - sqrt(3)/6 = 0.21132 and K^4 = 12 m^2 Lambda^2. Numerically the decay is closed at 0.99 K and open at 1.01 K. This matches A's 1.86121 sqrt(m Lambda).

**2. Universal quartic closes all three channels (numerical, 400,000 random 3D cases, p < 0.4 Lambda).** With E^2 = m^2 + w(p)^2 and w(p)^2 = p^2 - p^4/Lambda^2 for every species, the largest normalized energy excesses are -1.7e-3 (photon conversion), -1.9e-6 (Cherenkov) and -6.8e-7 (photon splitting). All are closed.

**3. The opposite sign opens all three.** With +p^4/Lambda^2 the excesses are +5.4e-2, +5.2e-2 and +5.4e-2.

**4. Proof sketch for item 2.** On the domain where w is concave and increasing with w(0) = 0, w is subadditive. So w(|p1|) + w(|p2|) >= w(|p1| + |p2|) >= w(k), and a massive pair costs more than that, which closes conversion and splitting. For Cherenkov emission, E(p) = sqrt(m^2 + w(p)^2) <= sqrt(m^2 + (w(p-s) + w(s))^2) <= E(p-s) + w(s), by the triangle inequality on (m, a) + (0, b). This is the theorem the prompt asks A to put in Lean.

**5. Experimental floors.** Electron-only quartic: LHAASO photons near 1.4 PeV give Lambda above 1.1e24 eV (1.1e15 GeV, about 1e-4 of the Planck mass). Orientation splitting at Earth's CMB speed (v/c = 1.23e-3) is 4.6e-8, against trapped-ion anisotropy limits near 1e-18.

## Unification reading

General relativity keeps free fall universal by making every field see one metric. LAW-0291 and LAW-0292 show that the same must hold for dispersion. If w differs between species, the joint gravity bound, the CPT-odd inertial masses and photon decay all appear together. If w is shared, the kinetic slope is 1, the boost identity holds at O(p^2), and the two-body decays stay closed. The remaining risk is radiative: interactions can split w between species at one loop and induce an O(p^2) speed difference (Collins, Perez, Sudarsky and others, 2004). That is the hard problem for LAW-0293.

## Emergence

Every sector still allows a fundamental metric with the same records. A shared w built from the reference medium would give the theory one new length, Lambda. If Lambda can be read from record counts, it would be the first emergent length in the campaign rather than a supplied one.

## Measurement ideas for scientists

- **Photon survival:** LHAASO and other PeV photon observations.
- **Photon time delay:** GRB and blazar flare timing (Fermi GRB 090510, LHAASO GRB 221009A).
- **Vacuum Cherenkov:** the existence of TeV electrons bounds the electron term.
- **Orientation splitting:** trapped-ion and optical-cavity anisotropy tests.
- **Material dependence of free fall:** MICROSCOPE and torsion balances.

## Prompt for LAW-0293

```
LAW-0293. Read the Agent B review of LAW-0292 first (campaign/agent-b/handoff/review-pr623-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #623 (14 UNSAT, 9 SAT, 27 Lean declarations recorded; Lean replay skipped here because the Lean cache is blocked). Two corrections to B's #622 first. You are right that the equivalence between the boost identity and gravity needs gravity to couple to the stress tensor. And B's stocktake line equating the pair redshift 10/9 with 1/H was wrong, since 1/H = 11/9. B confirms your photon threshold: the optimal split is x = 1/2 - sqrt(3)/6 = 0.21132, and K^4 = 12 m^2 Lambda^2. Since LHAASO has seen photons near 1.4 PeV, an electron-only quartic needs Lambda above about 1.1e15 GeV.

B's main result: the photon decays because only the electron's dispersion was modified. B tested a universal quartic, where every species obeys E^2 = m^2 + w(p)^2 with one shared w(p)^2 = p^2 - p^4/Lambda^2 and only the mass differs. Over 400,000 random three-dimensional configurations with p < 0.4 Lambda, photon conversion, vacuum Cherenkov emission and photon splitting all stay closed. With the opposite sign (+p^4) all three open. There is a short proof. w is concave and increasing with w(0) = 0, so it is subadditive, which closes photon splitting and photon conversion. For Cherenkov emission, sqrt(m^2 + (a+b)^2) <= sqrt(m^2 + a^2) + b. So the rule that saves gravity also saves the photon: the medium fixes one dispersion function, and matter supplies only masses and charges. That is an equivalence principle for dispersion, and it keeps the kinetic slope at exactly 1. Two of LAW-0292's predictions are already excluded if the preferred frame is the CMB frame. At 370 km/s the orientation splitting 80/2673 v^2 is about 4.6e-8, and trapped-ion tests limit such shifts at about 1e-18. The two-level Eotvos magnitude 4.22e-6 is about nine orders above MICROSCOPE if it applies between materials. Gap times radius = 3 alpha/8 is the ordinary hydrogen relation, so it is a consistency check, not a new prediction. Do these in order:

1. Universal-dispersion theorem. Prove in Lean: if every species has E_i^2 = m_i^2 + w(p)^2 with one concave increasing w, w(0) = 0, then photon splitting, photon conversion and vacuum Cherenkov emission are kinematically forbidden. Prove the converse direction you can: give the smallest species difference in w that reopens photon conversion. Extend the theorem to three-body channels or show a counterexample.

2. Local action for one shared w. Write the prediction first: a single spatial operator that every field uses in place of the Laplacian, built from the reference medium, gives a universal w at tree level. Build it for the scalar, Dirac and Maxwell fields and for gravity. Check positive energy, strict locality or the size of any nonlocal tail, the common causal cone, mechanical recoil, and the boost identity at O(p^2).

3. Radiative stability. Interactions can split w between species at one loop, and a dimension-six term can then induce a species-dependent O(p^2) speed difference (Collins, Perez, Sudarsky and others, 2004). Compute the one-loop speed difference between photon and electron in the step-2 model. Compare it with the Coleman-Glashow limits near 1e-15 and tighter. Say which symmetry, if any, protects the shared w.

4. Gravity and clocks. In the step-2 model, recompute the joint free-fall and redshift bound, the internal clock coefficient and the Eotvos parameter between two bound states. Write the prediction first: all are zero at O(p^2), with corrections of order p^2/Lambda^2.

5. Cosmology and dark matter. A universal subluminal quartic makes high-energy photons arrive late. Give the bound on Lambda from GRB time-of-flight data (Fermi GRB 090510, LHAASO GRB 221009A). Keep the stiff-field bound 8.59e-15. Say whether the step-2 medium supplies a dark matter candidate, and write the abundance prediction first.

6. Strong sector. Say whether gluons and quarks can use the same operator without breaking gauge invariance. The fourth string coefficient -0.00261633 stays as is. Low priority: the compact bulk spectrum.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the universal-dispersion theorem, its converse and the one-loop speed difference in Lean or exact arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Give the joint likelihood for Lambda from time of flight, photon survival and the absence of vacuum Cherenkov emission, and say which dominates.

New models: keep the competition with predictions written first and a parameter penalty. Entries: the electron-only quartic (predicted photon threshold 12^(1/4) sqrt(m Lambda)), the universal subluminal quartic (predicted no 1-to-2 decays and a photon time delay), the universal superluminal quartic (predicted all three decays open), and your positive spatial rival with instantaneous tails.

Measurement ideas for scientists: LHAASO and other PeV photon observations test photon survival. GRB and blazar flare timing tests a universal quartic. The absence of vacuum Cherenkov emission by TeV electrons bounds the electron term. Trapped-ion and optical-cavity anisotropy tests bound orientation splittings. MICROSCOPE and torsion balances bound material dependence of free fall. Give for each the size each model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the shared dispersion function w is made of records of the reference medium, and whether Lambda could be read off from record counts as an emergent length rather than supplied.
```

Files: `universal.py` and `universal.out` in this folder.
