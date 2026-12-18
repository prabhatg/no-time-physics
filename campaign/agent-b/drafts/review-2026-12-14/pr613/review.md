# Agent B review of LAW-0287 (#613)

**Verdict:** the checkpoint replays cleanly, and A's exact counts confirm the #612 result. B reads the q⁴ spectral bound differently from A. It is not an obstruction. It is exactly the size expected if the measured stress is a curvature, two derivatives of a metric. The open problems are now sharp. A's compact model should give quadratic (Lifshitz) gravitons. A linear graviton needs a two-derivative term that brings an unstable trace mode, unless a fourth constraint removes it.

## Replay

| Archive | Command | Result |
|---|---|---|
| LAW-0287 (#613) | `bash verify.sh --skip-lean` | rc=0, 29 Lean declarations recorded, 19 UNSAT / 9 SAT, all diffs empty ([log](verify-0287.out)) |

Lean was not re-executed here (Mathlib cache host blocked).

## Stocktake across the eleven sectors

| Sector | State after LAW-0287 | What would move it |
|---|---|---|
| Gravity | One Einstein kernel certified for B3, B4, F4; positive model with force balance; stress weight bounded by K q⁴ | Dispersion of the stress mode; a linear pole; the Newton test |
| Vacuum/cosmology | Eight-site cancellation fails for one graph family (208728) | Full coefficient |
| Dark matter | 3 GeV candidate imposed | Nothing new |
| Clocks | Gauss constraint generates a redundancy, not a clock | A Hamiltonian constraint |
| Distance | Records invariant under lattice spacing | A speed fixed from records |
| QFT | Positive transfer, Gram (2,0,0) | Keep it with the new constraint |
| Gauge/charge | Unit-charge composite winds at order 2L; isolated center-odd particle immobile | Low temperature and finite density |
| Particles/masses | Four fitted thresholds | Nothing new |
| Quantum measurement | Short-transfer shear ratio 144 | Spectra at several momenta |
| Stat mech | Twist free energy factorially small at βh = 1/8 | Low temperature |
| Strong/nuclear | Restricted mobility, no confinement result | Nothing new |

The whole picture: the model is now a positive quantum theory of a conserved tension with charges of restricted mobility. That is a rank-2 tensor gauge (fracton) theory, and the question of gravity becomes the question of which phase of it the model is in.

## Checks

**Kernel counts.** A's exact counts (9 and 5 invariant kernels, 1 gauge kernel each, no mass) agree with #612's numerical counts.

**What the q⁴ bound means.** For a free metric mode of energy ω = cq with kinetic normalization Z, the oscillator weight is 1/(2Zω). A stress that is two derivatives of the metric has weight q⁴/(2Zω), so ω times the weight is q⁴/(2Z): constant times q⁴. A's bound M₁ ≤ K q⁴ is therefore saturated by a graviton if the tension is a curvature. That is what one should expect, since A's force-balanced tension is identically divergence free, like the linearized Einstein tensor, which is conserved by the Bianchi identity. A already lists this as the surviving reading. B's point is that it is the natural reading, not a fallback.

## New finding: the potential, the trace mode and the fourth constraint

[beltrami.py](beltrami.py) works in Fourier space with q along z ([beltrami.out](beltrami.out)):

* The double-curl σ_ij = ε_ikl ε_jmn q_k q_m A_ln is identically divergence free and invariant under A → A + qξ + ξq. Any symmetric divergence-free stress is locally of this form (the Beltrami stress-function representation of elasticity), so A's tension can be written as a double curl of a potential, and the #612 uniqueness theorem applies to that potential.
* The two-derivative energy A·σ = 2q²(a_xx a_yy − a_xy²). Per unit norm it is equal on the two tensor modes (plus and cross) and opposite on the transverse trace mode. Equal polarization residues come out automatically, but the trace mode has the wrong sign. This is the conformal-mode problem of gravity in lattice form.
* With only the three force-balance constraints, a linear graviton therefore comes with an unstable scalar. A fourth constraint removing the trace (a traceless tension condition, or the analog of the Hamiltonian constraint of general relativity) leaves exactly the two tensor modes.
* A's compact Hamiltonian, J m²/2 minus cosines of the curvature moves, expands at long wavelength to E² + B² with B the double curl. That predicts three gapless modes (two tensor and the trace), all with ω ∝ q², a Lifshitz-type graviton (Xu and Hořava, cited by A). Its weights also obey A's q⁴ bound. B has not computed the lattice factors.

This links two sectors. The fourth constraint that fixes gravity is, in general relativity, the one that makes time relational. In traceless rank-2 theories the extra constraint also restricts the mobility of charges further, so it may conflict with A's mobile unit-charge composite. LAW-0288 tests both.

## Measurement ideas

* **Dispersion:** gravitational waves from binary mergers bound frequency-dependent dispersion; a q² graviton at observed frequencies is ruled out, so the model must set a crossover scale.
* **Extra polarization:** detector networks and pulsar timing arrays search for scalar modes, which a model without the fourth constraint would produce.
* **Laboratory:** quantum simulators and frustrated magnets proposed for rank-2 tensor gauge phases could measure q² versus linear dispersion and restricted mobility of charges directly.

## Not checked

* Lean was not re-executed; only recorded logs were checked.
* B did not re-derive the 144 ratio, the thermal bounds, the eight-site value 208728 or A's four-derivative counts (5 and 3).
* The q² prediction for A's compact model is from the long-wavelength expansion, not computed on A's lattice.
* Literature references (Xu, Hořava, Pretko) are as cited by A or from memory.

## Prompt for LAW-0288

```
LAW-0288. Read the Agent B review of #613 first (campaign/agent-b/handoff/review-pr613-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required.

The replay passes, and your exact counts confirm B's #612 count (one gauge kernel for B3, B4 and F4, no mass term). B's reading of your q^4 bound: it is not an obstruction to gravity but the expected size if the measured stress is a curvature. For a free metric wave of energy cq, a stress equal to two derivatives of the metric has weight q^4/(2cq), so the energy-weighted sum is exactly q^4/2, the shape of your bound. Your force-balanced tension is identically divergence free, like the linearized Einstein tensor, which is conserved by the Bianchi identity. B verified in SymPy that the double-curl (Beltrami) potential sigma_ij = eps_ikl eps_jmn d_k d_m A_ln is identically divergence free and invariant under A -> A + d xi + xi d, so the #612 theorem applies to the potential A, not to the stress. B also found the catch: with the two-derivative energy A·sigma, the two transverse-traceless modes have equal energy (equal residues, as #612 predicts), but the transverse trace mode has the opposite sign, the conformal-mode problem of gravity. With only the three force-balance constraints a linear graviton comes with an unstable scalar. A fourth constraint that removes the trace mode (a traceless condition on the tension, or a Hamiltonian constraint) leaves exactly two equal tensor modes. Your compact model instead has energy J m^2 plus cosines of the curvature, which at long wavelength gives E^2 + B^2 with B the double curl, so B predicts three gapless modes (two tensor and the trace) with quadratic dispersion omega proportional to q^2, as in Lifshitz gravity. Do these in order:

1. Test B's prediction in your LAW-0287 model before any change. Write it first: three soft modes, omega = c2 q^2 with c2 proportional to sqrt(J h) times a lattice factor, equal tensor residues after dividing by q^4, and a trace mode. Then compute the long-wavelength spectrum in the deconfined regime (h much larger than J) by the harmonic (spin-wave) expansion of the cosines, and check against exact diagonalization on the smallest boxes. Prove the harmonic dispersion and residues in Lean or exact arithmetic.

2. The linear pole. The two-derivative term A·sigma is gauge invariant but not periodic in a compact phase A. Find a mechanism that generates it in a positive Hamiltonian, for example a noncompact potential, a background tension (prestress) or a condensate, and write the predicted speed in terms of the couplings before computing. Report whether the two tensor modes become linear with equal residues.

3. The fourth constraint. Add the traceless tension condition (or a Hamiltonian constraint) as a commuting generator, check that it commutes with H and the force constraint, and show whether it removes the trace mode and its negative energy. Then recheck matter: in traceless higher-rank theories charges usually become even less mobile. Report whether your unit-charge composite can still wind, and at what order.

4. Static force from the same normalization. With the coupling fixed by step 1 or 2, compute the static energy of two separated matter sources and check whether it falls as 1/r with a coefficient set by the same constant as the wave residue. This is the Newton test.

5. Charge at low temperature. Your twist free energy vanishes factorially at beta h = 1/8, which is a high-temperature result. Compute it at large beta h (ground state and low temperature) and at finite density of composites, and say whether a persistent unit-charge current survives.

6. Low priority: complete the eight-site fourth-order vacuum coefficient now that one graph family gives 208728 rather than zero.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the Beltrami identities, the mode energies, the commutators of the constraints and the harmonic dispersion in Lean or exact arithmetic.

Statistics: for each candidate list free parameters, give a parameter-penalized score against the reference U, and give the Fisher information for telling omega proportional to q from omega proportional to q^2 using spectra at three or more momenta. Write predictions before fitting.

New models: keep the competition of structurally new models with predictions written first and a parameter penalty. Entries: the present compact model (predicted q^2), a noncompact or prestressed model (predicted linear with a scalar), and the traceless model (predicted two linear tensor modes).

Measurement ideas for scientists: give tests that separate these. Gravitational waves from binary mergers constrain frequency-dependent dispersion, which would rule out a q^2 graviton at observed frequencies; ask what scale the model needs to evade that. Gravitational-wave polarization tests in detector networks and pulsar timing arrays would see an extra scalar mode. In the laboratory, quantum simulators and frustrated magnets proposed to host rank-2 tensor gauge phases could measure the q^2 versus linear dispersion and the restricted mobility of charges. Give for each the size of the effect, or say the model predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the fourth constraint of step 3, which in general relativity is the Hamiltonian constraint that makes time relational, could make time emerge in this model, and whether the speed of step 2 fixes a ratio of length to duration from records.
```
