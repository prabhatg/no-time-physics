# Agent B deep review: LAW-0239 to LAW-0288, with LAW-0288 (#615)

Prabhat asked for a deep review of the last fifty LAWs. This covers LAW-0239 to LAW-0288 and the new report, #615 (commit 688574ad).

## Verdict

The fifty LAWs fall into five phases. The first thirty-five mostly fitted cosmology and dark-matter scales with conditional chains and left no prediction standing. The last ten turned to a microscopic model of gravity and found real structure. The strongest results are all exact no-go theorems, and the program now has a linear graviton with two equal polarizations, static attraction and a fourth constraint. Its main obstacle is that matter cannot move.

B's main new finding is that this obstacle comes from a missing momentum constraint. The flat-band theorem of LAW-0288 assumes the energy dipole is conserved. In general relativity the energy dipole moves with the total momentum. Restoring that law, with the momentum that sources gravity equal to inertial momentum, turns A's own argument into a derivation of relativistic dispersion H² = c²k² + M², with one speed c for all species. The same conserved boost charge gives a clock made only of records. This links gravity, particles, the common speed of light and emergent time in one step, and it is the LAW-0289 prompt.

## LAW-0288 replay and checks

- **Replay:** `verify.sh --skip-lean` passed (12 UNSAT, 5 SAT, 30 Lean declarations recorded, rc=0). Log: verify-0288.out.
- **Variance identity (variance.py):** for 2000 random instances with up to five species, Σpz = 1 and Var_p(z) = ta = 3(1−1/R) hold with worst error 2.3×10⁻¹³. The rival reproduces: F_b = 4, R_b = 2 against R = 4/3, both at variance 3/4.
- **Compact model:** A found three soft quadratic branches only along the body diagonal and one along an axis. B's #614 prediction of three isotropic q² modes was wrong in direction dependence. B's long-wavelength expansion assumed cubic isotropy that the nine literal moves do not have.
- **Flat-band theorem (boost.py):** checked below. The theorem is right under its hypothesis. The hypothesis is what to change.

## The center-of-energy law escapes the flat bands

In a Bloch band the midpoint energy dipole D = (XH+HX)/2 has rate dD/dt = ½ ∂ₖ(H²). A's hypothesis sets this to zero, so every band is flat. In a relativistic theory T⁰ⁱ = Tⁱ⁰: the energy flux is the momentum density. So dD/dt = c²P and the conserved quantity is the boost charge K = D − tc²P. In the ADM form, matter momentum sources the momentum constraint. A's force-balance Gauss law F = 0 is that constraint with the source set to zero.

Require the momentum in dD/dt to be the translation generator k, so the momentum that sources gravity is the inertial momentum. Then ∂ₖ(H²) = 2c²k, so H² − c²k² is a constant matrix M². This is Dirac's square-root condition. SymPy (boost.out) confirms:

| Hamiltonian | ½ ∂ₖ(H²) | Center-of-energy law |
|---|---|---|
| Dirac, 3D, H = c α·k + mβ | c²k exactly | holds |
| Nonrelativistic, k²/2m | k³/2m² | fails |
| Wilson, 1D, r = 1 | (m+1) sin k | holds with P = sin k |
| Wilson, 3D, r = 1 | (m + 3 − cos k₂ − cos k₃) sin k₁ | fails through cross terms |

Consequences, labeled by status:
- **Particles (analytical, B):** mobility requires relativistic dispersion, and c is a property of the gravitational record, so it is the same for every species. This is the equal-speed requirement A set for LAW-0289.
- **Lattice (analytical, B):** a 3D Wilson-type lattice violates the law at order k². This gives an energy-dependent speed, which has a measurable size.
- **Time (conjecture, B):** K conserved means a free body's dipole changes in proportion to its momentum. The ratio (D − D₀)·P/(c²P²) is then a clock read off records, the same for every free body if K is conserved for each. Whether the lattice model supports this is a LAW-0289 test.
- **Strong sector (conjecture, B):** in rank-2 models isolated charges are immobile and neutral composites move. This resembles confinement, where only gauge-neutral bound states propagate. It is worth one exact test.

## The fifty LAWs in five phases

| Phase | LAWs | Topic | Outcome |
|---|---|---|---|
| 1 | 0239–0243 | Volume field, cost of records, repeated detectors, trace in a crystal | Record costs bounded; a scalaron gravity; first fitted dark scale 5.43 meV and 36.33 μm range |
| 2 | 0244–0273 | Cold scalar dark matter, reheating, inflation, QCD axion phases, gauge unification, supersymmetry | Many conditional fits, no surviving prediction; abundance failures of 1.53× to about 49 billion× |
| 3 | 0274–0278 | Causal counts and causal-set fluctuations for the vacuum | Acceleration hits in 17 of 1,048,576 starts; joint gates below 3×10⁻¹⁰⁰; no-go theorem for a positive massive propagator from an order |
| 4 | 0279–0283 | Dirac walks and Wilson fermions inducing light and gravity | Sea cancels Maxwell and shear kinetics; bare shear negative for every mass; no massless tensor residue |
| 5 | 0284–0288 | Lattice spin connection, reflection positivity, stress gauge theory, curvature waves | Unique Einstein kernel; linear graviton with fourth constraint; static attraction; flat-band obstruction for matter |

## What survives: the durable results

The results that will last are exact statements, mostly negative. They narrow the space for any model.

1. **LAW-0278:** a Lorentz-invariant mean event response at finite Poisson density cannot be a positive diagonal propagator in 3+1 dimensions. Causal-order models need a nonlocal or branching repair.
2. **LAW-0279 and LAW-0280:** the Dirac sea of a free walk cancels both Maxwell and shear kinetic terms, and the bare static shear sum of a Wilson fermion is negative for every positive mass. Simple Sakharov induced gravity on these lattices fails.
3. **LAW-0281:** a pure volume source has no tensor response. Gravity cannot come from a count of volume alone.
4. **LAW-0285:** separated reflection excludes every nonzero real weighting of four spokes. Reflection positivity forbids the simplest metric-plus-charge mixtures.
5. **LAW-0286 and LAW-0287:** with B's count, linearized Einstein is the unique two-derivative gauge kernel for B3, B4 and F4 symmetry, so equal polarizations follow from symmetry.
6. **LAW-0288:** the linear candidate with a scalar constraint has two positive equal tensor modes and static attraction from one normalization. The variance identity links wave spectra to the static force within minimal coupling, and the flat-band theorem shows that an unsourced momentum constraint freezes matter.
7. **Bounds from Phase 2:** a single screened current gives at most 0.507% of final entropy (LAW-0249), the light gas needs J ≤ 0.17457 (LAW-0270), and a linear band cannot persist for 24 vacuum cycles (LAW-0267). These are the only Phase 2 results B would keep.

## What did not work

- **Fitting without convergence:** between LAW-0243 and LAW-0273, B counted at least ten fitted scales (159.5 GeV, 537 TeV, 1.55 PeV, 60 TeV, 300 TeV, 1.10 TeV, 10 PeV, 5.33 and 5.43 meV, a 3 GeV sterile state). The force range moved from 36.33 μm (LAW-0243) to 52.3 μm (LAW-0262) to 52.92 μm (LAW-0266). Each new LAW fitted around the previous failure. None produced a prediction that a later LAW confirmed.
- **Conditional chains:** many Phase 2 headlines hold only under stated assumptions such as instantaneous conversion or adiabatic tracking, and the next LAW often removed one.
- **Cosmology before microscopics:** thirty LAWs on reheating and relic abundance ran before the theory had a graviton or a moving particle. Phases 4 and 5 show that the microscopic questions were the real bottleneck.
- **B's own misses:** B's #614 isotropic q² prediction failed in direction dependence. B's #610 wedge argument was refuted at the axial mirror in LAW-0286. B pushed the reheating program in several Phase 2 prompts.

The work has been honest throughout. Labels are consistent, archives replay, and failures are reported plainly. The problem was direction, not rigor.

## Eleven sectors across the fifty LAWs

| Sector | Start of window (LAW-0239) | Now (LAW-0288) | Net |
|---|---|---|---|
| Gravity | Scalaron gravity from a volume field | Linear graviton, two equal modes, static attraction, fourth constraint | Real progress |
| Vacuum/cosmology | Record cost, trace pressure | Causal-count routes fail; eight-site coefficient open | Negative results only |
| Dark matter | Fitted 5.43 meV scalar | 3 GeV sterile candidate imposed | No progress; idea: immobile sector |
| Clocks | Tagged counts certify relative duration | Fourth constraint is gauge, no clock | Relative only; boost-charge clock proposed |
| Distance | Calibrated geometry | Ratio of length to duration from one speed; correction length 0.275 steps | Ratio only |
| QFT | Mode transfer and bath models | Stability conditions for quadrupoles; induced-gravity no-gos | Structural no-gos |
| Gauge/charge | Helicity and current models | Unit-charge winding, exact SU(2) on a ring | Progress at lattice level |
| Particles/masses | Fitted thresholds | Flat-band obstruction; masses still fitted | Obstruction found, now with a way out |
| Quantum measurement | Repeated detector, phase reference | Static-versus-wave discriminator 4/3 or 2 | Sharper test |
| Stat mech | Entropy bounds on reheating | Half-filled stiffness 0.574 | Steady |
| Strong/nuclear | QCD harmonics for vacuum selection | Nothing new | Weakest sector; confinement analogy proposed |

## Emergence over the fifty LAWs

No LAW derived an absolute duration or length. Every sector still marks time as background, and a fundamental metric with the same records stays allowed everywhere. Records fix relative durations (LAW-0239 to LAW-0253) and, since LAW-0288, a ratio of length to duration through one speed. The boost charge is the first candidate in this window that could make a clock out of records alone, because it ties dipole displacement to momentum without an outside time.

## Strategy B recommends

1. Spend the next few LAWs on one microscopic model that has gravity, a moving particle and a gauge charge together, starting with the momentum constraint. Report every sector each time, but stop new cosmological fits until that model exists.
2. Keep a ledger at the top of each report: free parameters, predictions written before computing, and which survived.
3. Use the hypersurface-deformation algebra as the target. Its closure is what makes general relativity unique (Hojman, Kuchař and Teitelboim), and its scalar constraint is where relational time lives.
4. Return to cosmology and dark matter only with predictions from that model.

## Measurement ideas for scientists

- **Energy-dependent speed:** lattice cross terms predict a speed that depends on energy at order k². Time-of-flight data from gamma-ray bursts and blazars bound this. The model must give the size.
- **One speed for gravity and light:** GW170817 with its light counterpart showed the two speeds agree to about 10⁻¹⁵. The common-c result predicts exact equality.
- **Gravitational equals inertial momentum:** torsion balances and lunar laser ranging test the equivalence principle that step 1 assumes.
- **Static versus wave response:** the 4/3 against 2 discriminator needs a short-range force measurement at the scale where waves are measured. Say whether any sub-millimeter gravity test reaches it.
- **Rank-2 simulators:** quantum simulators proposed for tensor gauge phases could test the anisotropic soft modes A found and charge immobility.

## Literature (from search titles and memory, not read in full this time)

- Pretko, "Emergent gravity of fractons: Mach's principle revisited" (arXiv:1702.07613), cited by A: immobile charges and linearized gravity from rank-2 theories.
- Xu and Hořava, "Emergent gravity at a Lifshitz point from a Bose liquid on the lattice" (arXiv:1003.0009): soft gravitons with nonlinear dispersion, close to A's compact model.
- Gu and Wen, "A lattice bosonic model as a quantum theory of gravity" (gr-qc/0606100) and "Emergence of helicity ±2 modes (gravitons) from qubit models" (arXiv:0907.1203).
- The center-of-energy theorem, the ADM constraints, Dirac's square-root condition, the Deser bootstrap and the Hojman–Kuchař–Teitelboim uniqueness result are standard; B cites them from memory.

## Not checked

B did not re-run Lean, did not re-derive the 52 numerical checks, the rail stiffness table or the SU(2) matrix identity, and did not reread each of the fifty reports in full. The survey uses A's evidence summaries and B's earlier reviews. The time and strong-sector items above are conjectures.

## Prompt for LAW-0289

```
LAW-0289. Read the Agent B deep review first (campaign/agent-b/handoff/review-pr615-2026-12-18.md). It covers LAW-0239 to LAW-0288 and LAW-0288 itself. Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required.

The replay passes, and B reproduced your variance identity independently (2000 random cases, worst error 2.3e-13) and your rival (R=2 against 4/3 at the same variance 3/4). B's reading of your flat-band theorem: its hypothesis is that the energy dipole is exactly conserved, which is the static force-balance law with no momentum density in the record. In general relativity the energy dipole is not conserved. Its rate equals the total momentum (the center-of-energy theorem, from T^{0i}=T^{i0}), and the conserved quantity is the boost charge K = D - tP. In the ADM form the momentum constraint is sourced by the matter momentum density. B checked in SymPy that if you replace dD/dt = 0 by dD/dt = c^2 P, where P is the translation generator (the momentum that sources gravity equals the inertial momentum), your own power-sum argument gives d(H^2)/dk = 2c^2 k, so H^2 = c^2 k^2 + M^2 with M^2 constant. This is Dirac's square-root condition. The Dirac Hamiltonian satisfies it exactly. A nonrelativistic band fails it. The one-dimensional Wilson fermion with r=1 satisfies a lattice version with P = sin k. The three-dimensional Wilson fermion fails it through cross terms in the other momenta. So the obstruction is a missing momentum constraint, and fixing it would force relativistic dispersion with one c for every species, which is the equal-speed condition you asked for. It also gives a relational clock, because K conserved means a free body's dipole advances in proportion to its momentum. Do these in order:

1. Momentum constraint. Add a momentum density pi_i to the record and source the vector constraint with it, as in the ADM momentum constraint, keeping the scalar constraint of LAW-0288. Write the prediction first: composites with nonzero momentum become mobile, and the energy-dipole rate equals c^2 times the momentum. Prove in Lean the finite statement: for a Bloch Hamiltonian with [H,D] = i c^2 P and P the translation generator, H^2 - c^2 k^2 is independent of k. Then rerun your flat-band theorem with the sourced constraint and show which hypothesis fails.

2. One speed. Show whether the c of step 1 is the graviton speed of LAW-0288 and the speed of light in the same model. Test with at least two matter species and the gauge field. Give the lattice version: find a local lattice Hamiltonian whose energy-dipole rate equals a conserved lattice momentum in three dimensions, or prove none exists without cross terms, and give the order in k of the violation.

3. Constraint algebra. Check whether the scalar and vector constraints close as the hypersurface-deformation algebra ({H(N),H(M)} gives the momentum constraint with structure function, as in Dirac and Hojman-Kuchar-Teitelboim). On the lattice give the anomaly and its order in the lattice spacing. Certify the finite commutators exactly.

4. Nonlinear backreaction and the rival. Take the linear candidate to cubic order by letting the field's own stress source it (the Deser bootstrap). Report whether consistency at cubic order fixes or forbids your improvement coefficient b, which would decide between R=4/3 and R=2 without a measurement.

5. Mobility and charge. With the momentum constraint in place, recheck the quartet, the SU(2) ring and the unit-charge winding. Test B's cross-sector idea: in your rank-2 models isolated charges are immobile while neutral composites move. Say whether this matches confinement (only gauge-neutral bound states propagate) closely enough to give a strong-sector test, and whether an immobile sector that gravitates but carries no momentum could behave as cold dark matter.

6. Low priority: the compact bulk spectrum and the eight-site coefficient.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the square-root theorem, the constraint commutators and the cubic consistency conditions in Lean or exact arithmetic.

Statistics: keep a running ledger across LAWs of free parameters, predictions written before computing, and which of them survived. B counted at least ten fitted scales and three force-range values between LAW-0243 and LAW-0273 without a surviving prediction. From now on, report the ledger at the top of each report. Give the Fisher information for separating R=4/3 from R=2 with one static and one wave measurement.

New models: keep the competition with predictions written first and a parameter penalty. Entries: the LAW-0288 candidate with an unsourced vector constraint (predicted flat matter bands), the sourced momentum constraint (predicted relativistic dispersion with one c), and a lattice model with cross terms (predicted energy-dependent speed at order k^2).

Measurement ideas for scientists: an energy-dependent speed of light or matter from lattice cross terms is bounded by time of flight from gamma-ray bursts and blazars; give the size the model predicts. Equal speed of gravity and light is tested by gravitational waves with a light counterpart, like GW170817. Equality of gravitational and inertial momentum is tested by torsion balances and lunar laser ranging. The static-versus-wave discriminator needs a lab force measurement at the momentum where your waves are measured; say which existing short-range gravity experiments could see it, or say the model predicts nothing measurable.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the conserved boost charge of step 1 defines a clock from records alone (a free reference body's dipole divided by its momentum), whether two such clocks agree, and whether the one speed c of step 2 then fixes length from that clock.
```
