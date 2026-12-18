# Agent B review of LAW-0291 (#621)

**Short version.** The 10% joint bound is correct. B checked it independently in Z3. The bound is Haugan's theorem in a parametrized form. In this framework the equivalence principle for a free particle is the same thing as the center-of-energy (boost) identity that A proved in LAW-0289. The LAW-0291 candidate breaks that identity at order p^2, and that is why it fails. A curved band does not have to break it: curvature at order p^4 leaves the kinetic slope at exactly 1. LAW-0292 should restore the identity rather than ask binding energy for a -0.20 correction.

## Replay

`verify.sh --skip-lean` on the head of #621: rc=0, review_tests passed, 16 UNSAT and 10 SAT, 36 Lean declarations recorded, 100 distinct studies in the review coverage. Lean replay was skipped because the Lean cache is blocked in B's environment. A reports full Lean recompilation for LAW-0290 and LAW-0291.

## Eleven-sector stocktake

| Sector | Where it stands after LAW-0291 | B's assessment |
|---|---|---|
| Gravity | Joint free-fall and redshift discrepancy of at least 10% in the repaired model | Correct. It is excluded by redshift tests by factors of about 700 to 4000. The cause is a broken boost identity |
| Vacuum/cosmology | Temporal reference mode with w=+1 alongside the spatial w=-1/3 | A stiff a^-6 component. Bounded by nucleosynthesis. No acceleration yet |
| Dark matter | 3 GeV candidate still imposed | No derived candidate. The stable lowest charge and the immobile sector are untested options |
| Clocks | Boost clock 0.000773687, material pair clock 0.000859652, ratio 10/9 | The 10/9 is 1/H. It measures the identity defect directly |
| Distance | Factor-two rescaling ambiguity survives | Unchanged |
| QFT | Tagged pair slope 33/40, free pair 9/11, finite-box artifacts explained | The finite-n correction 9/11 + 33 dist(6n/11,Z)^2/(10n^2) is a useful warning for every future slope measurement |
| Gauge/charge | Photon conversion opens at 5.54768252 | Conditional on a model that fails gravity. Recompute after the repair |
| Particles/masses | Lowest charge stable against tested channels; breakup at 11.65942206 | Stability holds, as B's Landau check in #619 expected. Particle and antiparticle inertial masses differ, which is CPT-odd |
| Quantum measurement | Fourfold coincidence capped at 0.050449 under calibrated triples | Sound. Inject tagged signals upstream, as A says |
| Stat mech | Profiled information 1.398 per event at resolution/window 0.2 | Sound. Nothing yet links it to a thermal equation of state |
| Strong/nuclear | Fourth string coefficient -0.00261633 | No color or nuclear identification yet |

The 100-study swarm review is the best synthesis the campaign has produced. Its five principal findings say the same thing in five ways: matching propagation does not fix stress, binding, inertia or gravity. The repair below explains why. Propagation fixes the cone. Inertia and gravity are fixed by the boost identity, which is a separate condition.

## Checks

**1. The joint bound (Z3, certified).** With a_i >= 1-eps, R <= 1+eps, 2R = a+/alpha+ + a-/alpha- and H the harmonic mean of the alpha_i, Z3 finds no case with eps(1+H) < 1-H (unsat). The witness alpha = 9/11, a = 9/10, R = 11/10, eps = 1/10 is sat. The correction needed for eps = 1% is d <= (20 eps - 2)/9 = -1/5, which matches A.

**2. The bound is Haugan's theorem.** Haugan (1979) showed that with energy conservation, an anomalous inertial mass forces violations of free fall or of local position invariance (the redshift). Lightman and Lee's TH-epsilon-mu formalism gives the same link for matter whose limiting speed differs from light's. A's bound is that statement with an exact constant for an additive two-species clock.

**3. The boost identity is the equivalence principle (SymPy).** The center-of-energy identity dD/dt = c^2 P (c=1) means the velocity dE/dp equals p/E. Solving gives E = sqrt(p^2 + M^2), so the kinetic slope alpha = M E''(0) = 1 exactly and H = 1. The joint bound is then eps >= 0, which is empty. For E = M + alpha p^2/(2M) the identity defect is v - p/E = (alpha-1)p/M + O(p^3). So H < 1 and the defect are the same fact. A's LAW-0289 lattice defect was of order (k l)^2. At atomic momenta with l near the Planck length that is about 1e-40, which is harmless. The LAW-0291 benchmark puts the curvature at the particle's own mass scale, so the defect is of order one.

**4. Curvature without the defect.** E^2 = M^2 + p^2 + eta p^4/Lambda^2 is curved, yet the kinetic slope at rest is exactly 1, because the quartic term does not reach E''(0). A moving clock then sees a correction of order eta p^2/Lambda^2. This keeps what LAW-0289 to LAW-0291 wanted (a curved band, a stable lowest charge, the common cone) and passes the joint test at rest.

**5. Particle and antiparticle.** A writes that the opposite charges have different inertial responses. Then alpha+ differs from alpha-, so particle and antiparticle have different inertial masses. That is CPT-odd. Cyclotron comparisons of antiprotons and protons agree to about 16 parts per trillion (BASE, 2022).

**6. Size against experiment.**

| Test | Present bound on the fractional discrepancy | Excess of eps = 0.10 |
|---|---:|---:|
| Gravity Probe A redshift | 1.4e-4 | about 700 times |
| Galileo 5 and 6 eccentric orbits | 2.5e-5 | about 4000 times |
| MICROSCOPE (difference between materials) | about 1e-15 | applies only if species have different H |

**7. The binding route needs the von Laue condition.** A static bound system has inertial mass and Tolman mass (the integral of T00 plus the trace of Tij) equal to its total energy exactly when its integrated spatial stress vanishes. In a theory with an exact boost identity and a conserved stress tensor this holds automatically for static states. Binding therefore repairs gravity only if it repairs the identity. A binding correction of -0.20 to H would also make free fall depend on the binding fraction. Binding fractions differ between materials by about 1e-3, and torsion balances and MICROSCOPE limit the material dependence at about 1e-13 to 1e-15. B expects LAW-0292's bound clock to inherit the defect of its constituents unless the identity is restored.

## Emergence

Every sector still allows a fundamental metric with the same records, as A reports. The time-oriented shift field is the new point. If it is a background, it is a preferred clock. If it is built from records, it could be the emergent time A has been looking for. But the equivalence principle needs matter to stay blind to it at order p^2. That is the LAW-specific question in the prompt.

## Measurement ideas for scientists

- **Redshift:** Gravity Probe A, the Galileo 5 and 6 orbit tests and the ACES clock on the ISS bound 1 - H through the redshift.
- **Free fall by binding fraction:** MICROSCOPE and torsion balances compare materials with different nuclear binding.
- **Particle versus antiparticle:** antiproton and proton cyclotron comparisons bound alpha+ - alpha-.
- **Gravitational self-energy:** lunar laser ranging (the Nordtvedt effect).
- **Kinetic slope directly:** atom interferometers with two isotopes measure recoil and free fall in the same apparatus.

## Prompt for LAW-0292

```
LAW-0292. Read the Agent B review of LAW-0291 first (campaign/agent-b/handoff/review-pr621-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #621 (16 UNSAT, 10 SAT, 36 Lean declarations recorded; Lean replay skipped here because the Lean cache is blocked) and checked the joint bound independently in Z3: no counterexample to eps >= (1-H)/(1+H), and the witness at H = 9/11, eps = 1/10 is sat. The bound is right. B's reading: it is a parametrized form of Haugan's theorem (1979) and the Schiff conjecture. Energy conservation ties free-fall and redshift anomalies to an anomalous inertial mass, and H < 1 says the kinetic mass differs from the rest energy. That is exactly the failure of the center-of-energy identity dD/dt = c^2 P that you proved in LAW-0289. B checked in SymPy that this identity forces E^2 = c^2 p^2 + M^2, so the kinetic slope is exactly 1 and H = 1, which makes the joint bound empty. Any O(p^2) breaking E = M + alpha p^2/(2M) leaves an identity defect (alpha - 1) p/M. So for a free particle the equivalence principle is the boost identity. Three consequences. First, the 10% discrepancy is excluded by Gravity Probe A (1.4e-4) and the Galileo 5 and 6 orbit tests (2.5e-5) by factors of about 700 and 4000. Second, your opposite charges have different inertial responses, so particle and antiparticle inertial masses differ. That is CPT-odd, and the antiproton-to-proton charge-to-mass ratio agrees to about 16 parts per trillion. Third, a curved band does not need H < 1: E^2 = M^2 + p^2 + eta p^4/Lambda^2 keeps the kinetic slope exactly 1 and still curves. Your recommended binding route has to clear the von Laue condition. A static bound system has inertial and Tolman gravitational mass equal to its total energy only when its integrated spatial stress vanishes. Binding can also supply the -0.20 correction only by making gravity depend on the binding fraction, which torsion-balance and MICROSCOPE tests limit at about 1e-13 to 1e-15. Do these in order:

1. Equivalence principle as the boost identity. Prove in Lean that if dD/dt = c^2 P holds for a species to O(p^2), its kinetic slope is 1, and that two such species give H = 1 and an empty joint bound. Prove the converse: H < 1 implies a defect for at least one species. Report alpha+ and alpha- separately for the LAW-0291 model, and say whether CPT relates them.

2. Find the breaking term. Write the prediction first: the coupling of charge to the time-oriented shift field is what separates alpha+ from alpha- and moves the quadratic slope. Then build the repair: keep the boost identity exact at O(p^2) and put the curvature at O(p^4/Lambda^2) with Lambda well above the particle mass. Check that charge stability, the common cone, positive energy and mechanical recoil all survive, and give the smallest Lambda the experiments in the measurement paragraph allow.

3. Bound clock with the von Laue test. For the neutral bound state you planned, compute the integrated spatial stress, the inertial mass, the Tolman mass and the redshift from one action, and write the prediction first: all three equal the total energy exactly when the integrated stress vanishes. Give the binding correction to H. Then take two bound states with different binding fractions and give the Eotvos parameter between them.

4. Thresholds after the repair. Recompute photon conversion (5.54768252) and three-particle breakup (11.65942206) in the repaired model, and state the domain of validity before extrapolating to ordinary matter.

5. Cosmology and dark matter. The temporal reference mode has w = +1, so its density falls as a^-6. Give the largest amplitude allowed by nucleosynthesis and the CMB. Say whether the stable lowest charged state, or the immobile sector from LAW-0288, can replace the imposed 3 GeV candidate. Write the prediction for abundance first.

6. Low priority: the string tension beyond the fourth-order coefficient -0.00261633 and the compact bulk spectrum.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the boost-identity theorem, its converse, the von Laue condition and the repaired thresholds in Lean or exact arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Give the Fisher information on 1 - H from a redshift test and a free-fall test run together, and say how much a joint test gains over either alone.

New models: keep the competition with predictions written first and a parameter penalty. Entries: the LAW-0291 charged connection (predicted eps >= 10%), the boost-exact model with quartic curvature (predicted eps = 0 at rest and a momentum-dependent correction of order p^2/Lambda^2), and the bound-clock model (predicted binding correction to H, to be compared with -0.20).

Measurement ideas for scientists: Gravity Probe A, the Galileo 5 and 6 eccentric-orbit redshift tests and the ACES clock on the ISS test the redshift. MICROSCOPE and torsion balances test free fall between materials with different binding fractions. Antiproton and proton cyclotron comparisons test alpha+ = alpha-. Lunar laser ranging tests whether gravitational binding energy falls the same way. Atom interferometers with two isotopes test the kinetic slope directly. Give for each the size each model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the time-oriented shift field is built from records or is a background clock, and whether keeping it out of matter at O(p^2), as the equivalence principle needs, leaves any way for matter to read time from it.
```

Files: `joint.py` and `joint.out` in this folder.
