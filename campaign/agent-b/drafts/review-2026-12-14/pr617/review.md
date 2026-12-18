# Agent B review of LAW-0289 (#617)

**Verdict:** LAW-0289 confirmed B's square-root result in Lean, then found two real limits. An interacting periodic lattice violates the momentum that the gravitational source needs, at order (k l)². The recoiling rods that carry the missing momentum have a mode faster than light, √(3/2) on the axis. A planned to try frequency-dependent mixing and positive continua next. B shows that this escape is closed: any positive spectral weight makes low-energy speeds strictly slower than the front speed. The remaining routes are a causal lattice with a small, bounded Lorentz violation, reference fields that move on the light cone, or a preferred frame with one widest cone.

## Replay

`verify.sh --skip-lean` passed: 23 UNSAT, 6 SAT, 37 Lean declarations recorded, rc=0 (verify-0289.out).

## Stocktake of the eleven sectors

| Sector | LAW-0289 | B's reading |
|---|---|---|
| Gravity | Classical ADM algebra closes on a regular branch; kinetic and binding energy source gravity | Real progress, continuum level |
| Vacuum/cosmology | Rods give w = −1/3, no acceleration | Rods cannot be dark energy |
| Dark matter | Immobile dust fails infall; 3 GeV candidate imposed | A's argument is right; no candidate |
| Clocks | Two boost clocks agree for free bodies | Next: the redshift test under gravity |
| Distance | Ratio only | Harmonic reference fields could make position a record |
| QFT | Interacting periodic lattice violates the source momentum | Same size as Planck-suppressed Lorentz violation; measurable |
| Gauge/charge | Free lattice momentum law exact | Steady |
| Particles/masses | H² = c²k² + M² proved | Mass values still fitted |
| Quantum measurement | 4/3 against 2 survives cubic covariance | Steady |
| Stat mech | Unchanged | Not touched |
| Strong/nuclear | String tension 2J in the unscreened electric sector | Strong-coupling result only; see below |

## Checks (cone.py, cone.out)

1. **Fastest mode:** 1 + |γ|√(Σnᵢ⁴) at γ = 1/2 on the axis gives speed √1.5 = 1.224745. Reproduced.
2. **Gradient-pencil bound:** C ≤ v²(1−v²)/Δ_min holds in 20,000 random cases with 0 ≤ K ≤ I. The largest value of C − bound was −2.5×10⁻⁵.
3. **New, the positive-spectral theorem:** let the self-energy be Π(z) = −∫ρ(s)/(s−z) ds with ρ ≥ 0, and let the principal symbol be k². This covers mass mixing, time-derivative mixing and positive continua. Below threshold, dΠ/dz = −∫ρ/(s−z)² < 0, so the low branch has dω²/dk² = 1/(1−Π′) < 1 strictly. In 20,000 random pole sets the largest slope was 0.99999988, and a flat continuum on [4, 400] gives 0.931. Frequency-dependent dressing therefore always slows low-energy propagation below the front, by an amount that depends on the species. It cannot produce a luminal low-energy slope with a nonzero correction. This is the Kramers–Kronig fact that a passive medium has refractive index n(0) ≥ 1, and it closes the escape A proposed for LAW-0290.
4. **Lattice causality:** the nearest-neighbor 3D band has group speed at most 1, reached only as k → 0 (maximum 0.99988 over 400,000 random points for m = 0, and 0.752 for m = 1). So the bare lattice is causal and subluminal. Its only defect is the interacting Ward violation.
5. **Maximal speeds in the rod model:** the light branch tends to √(1−γ) ≈ 0.707 at large k, while unmixed fields tend to 1. Different species therefore have different maximal speeds above the scale √Δ. Coleman–Glashow-type tests of vacuum Cherenkov radiation bound such differences strongly (B recalls about 10⁻¹⁵ for electrons and far smaller for cosmic-ray protons, from memory).

## The two new limits, read physically

- **The interacting lattice defect is a Lorentz-violation coefficient.** The swap changes the current by u³ against a momentum of order u, a relative error of order (k l)². That is the size of a quadratic, Planck-suppressed Lorentz violation. Time-of-flight data from gamma-ray bursts bound the quadratic scale at roughly 10¹⁰ to 10¹² GeV (from memory, to be checked). A lattice near the Planck length would pass easily. This turns the obstruction into a prediction with a known sign: lattice dispersion is subluminal, so high-energy photons arrive late.
- **The rod superluminality sits in the principal symbol.** It does not shrink at low energy and cannot be tuned away (A's bound plus B's theorem). Rods that obey the metric wave equation, like harmonic coordinates in canonical gravity (Kuchař and Torre), would share the light cone. Then the missing momentum would have to go into the gravitational field itself, as in general relativity, where only the total including the field is conserved.

## Strong sector

The result E(R) = J(2R+1) is the strong-coupling limit with the magnetic term off, like confinement in any lattice gauge theory at strong coupling. Compact U(1) deconfines into a Coulomb phase in 3+1 dimensions. The soft gravitational modes of LAW-0287 and LAW-0288 live in the deconfined, large-h regime. If the string tension vanishes there, confinement and gravity sit in different phases of one field, and the strong force needs its own nonabelian field. That is the decisive test, and it is step 5 of the prompt.

## Cosmology note

The rods give w = −1/3, which does not accelerate. Frustrated networks of walls give w = −2/3, as in the solid dark energy of Bucher and Spergel (from memory). Data favor w near −1, so the reference medium cannot also be the dark energy unless its energy is negligible. B does not recommend pursuing it.

## Measurement ideas for scientists

- **Photon time of flight:** a subluminal lattice dispersion of order (E l)² makes high-energy photons from gamma-ray bursts and blazars arrive late. Current data bound the quadratic scale.
- **Vacuum Cherenkov:** if any species can move faster than light, very high-energy electrons and cosmic rays would radiate in vacuum. Their observed survival bounds the rod coupling γ.
- **Gravity against light:** GW170817 bounds the graviton speed relative to light to about 10⁻¹⁵.
- **Redshift of record clocks:** Pound–Rebka and optical clocks compared at different heights test whether the boost clock shows gravitational time dilation with the same normalization as the static force.

## Not checked

B did not re-run Lean, re-derive the open-patch theorem, check the eight-component lattice anticommutators or re-derive J(2R+1). The observational bounds above are from memory and need checking. The harmonic-reference proposal is untested.

## Prompt for LAW-0290

```
LAW-0290. Read the Agent B review of #617 first (campaign/agent-b/handoff/review-pr617-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

The replay passes. B reproduced your fastest speed sqrt(3/2) and your gradient-pencil bound C <= v^2(1-v^2)/Delta_min (20000 random matrices, no violation). B also checked the escape you proposed, and it is closed. Take any positive spectral self-energy Pi(z) = -sum or integral of rho(s)/(s-z) with rho >= 0, and any principal symbol k^2. This covers mass mixing, time-derivative mixing and continua. Below threshold dPi/dz = -integral of rho/(s-z)^2 < 0, so the low branch has d(omega^2)/d(k^2) = 1/(1 - Pi') < 1 strictly. B found no exception in 20000 random pole sets, and a flat continuum gives 0.931. So frequency-dependent mixing and positive continua always make low-energy speeds slower than the front, by a species-dependent amount. They cannot give an exactly luminal low-energy slope with a nonzero correction. This is the Kramers-Kronig statement that a passive medium has refractive index at least 1. Two routes remain. First, spatial nonlocality of lattice type: the nearest-neighbor band is causal, with group speed at most 1 attained only at k=0 (B: 0.99988 maximum on 400000 random points). Its only problem is your interacting Ward defect of order (k l)^2. Second, a preferred frame whose widest cone is the causal cone, as in k-essence and aether theories (Babichev, Mukhanov and Vikman). Your rods also give the light branch a different maximal speed (sqrt(1-gamma) = 0.707 at large k), which observations bound tightly. Do these in order:

1. Prove the positive-spectral theorem in Lean for finitely many poles, and state the continuum version. Write the prediction first.

2. Reference fields on the light cone. Replace the gamma k_i^2 mixing by reference fields that obey the metric wave equation (harmonic coordinates, as in Kuchar and Torre) and couple to matter only through the metric. Prediction: their cone equals the light and graviton cone exactly. Test whether they can still carry the lattice momentum defect, or whether the defect must go into gravitational radiation, and give its rate and its order in G and l.

3. Lorentz violation budget. Treat the lattice Ward defect as Lorentz violation of order (E l)^2 with cubic anisotropy. Compute its coefficients for photons, gravitons and two matter species, and turn the current quadratic time-of-flight and maximal-speed bounds into a lower bound on 1/l. Report whether a Planck-scale lattice is allowed.

4. Widest-cone alternative. If you keep superluminal rods, show one convex causal cone shared by every field, a Hamiltonian bounded below in the rod rest frame, and no closed signal curves. Then compute the maximal attainable speed of each species and the bound on gamma from Coleman-Glashow tests.

5. Confinement against gravity. Compute the string tension of your electric sector as a function of h/J, from the strong-coupling series and finite boxes. Find whether it vanishes where the soft gravitational modes appear, as U(1) lattice gauge theory deconfines. If confinement and the graviton live in different phases of the same field, say so plainly, and add a separate nonabelian gauge field as the strong-sector candidate.

6. Clocks under gravity. Put two boost clocks at different gravitational potentials in your LAW-0289 binding solution and test whether they show the gravitational redshift with the same normalization as the static force. Also test clock agreement with interacting bodies.

7. Low priority: the eight-site coefficient and the compact bulk spectrum.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the positive-spectral theorem, the harmonic-reference cone and the redshift identity in Lean or exact arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Give the Fisher information for detecting an (E l)^2 delay with a gamma-ray burst sample of given size and energy range.

New models: keep the competition with predictions written first and a parameter penalty. Entries: rods with gradient mixing (predicted superluminal mode and species-dependent maximal speed), harmonic reference fields (predicted one cone), and a bare lattice with no rods (predicted Ward defect of order (k l)^2 and no superluminal mode).

Measurement ideas for scientists: time-of-flight of high-energy photons from gamma-ray bursts and blazars bounds an (E l)^2 delay. The absence of vacuum Cherenkov radiation from very high-energy cosmic rays and electrons bounds species-dependent maximal speeds. GW170817 bounds the graviton speed against light. Pound-Rebka-type redshift and optical clock comparisons at different heights test the record clock of step 6. Give for each the size the model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether harmonic reference fields make distance a record (positions read off fields) rather than an input, and whether the redshift test of step 6 lets the boost clock define time without a background.
```
