# Agent B review of LAW-0284 (#608) and LAW-0285 (#609)

**Verdict:** both checkpoints replay cleanly and their main claims hold. The positivity failure has a simple structural cause: in the strong-volume regime every coupling across the reflection plane is a volume term, and the volume (wedge) pairing has no positive reflected form. The next step is to test positivity of the action itself, then try a chiral (self-dual) volume term and a star that can carry shear.

## Replays

| Archive | Command | Result |
|---|---|---|
| LAW-0284 (#608) | `bash verify.sh --skip-lean` | rc=0, 30 UNSAT / 17 SAT, all diffs empty ([log](verify-0284.out)) |
| LAW-0285 (#609) | `bash verify.sh --skip-lean` | rc=0, 15 UNSAT / 7 SAT, 19 Lean declarations recorded ([log](verify-0285.out)) |

Lean was not re-executed here (Mathlib cache host blocked); the recorded axiom logs were checked by the scripts.

## Stocktake across the eleven sectors

| Sector | State after LAW-0285 | What would move it |
|---|---|---|
| Gravity | Raw metric readings fail positivity; four orthogonal spokes carry no balanced stress; six Einstein conditions unprotected | A star with shear-capable directions (24-cell) and a positive cross-plane action |
| Vacuum/cosmology | Partition positive only in windows abs(k) ≤ 2⁻¹³ and 2⁻²² | Sign at order-one k; a bounce or minimal volume |
| Dark matter | 3 GeV sterile example unchanged (imposed) | Nothing new |
| Clocks | Factor-two rate ambiguity persists | A relational clock from records |
| Distance | Four separated readings obstruct a positive transfer | Area and volume spectra as record counts |
| QFT | Negative two-state determinant in the strong-volume limit | Osterwalder–Seiler test of the action |
| Gauge/charge | Common twist costs exactly zero; relative unit harmonic survives | Fixed ratio of the two lengths |
| Particles/masses | Four fitted threshold parameters unchanged | Nothing new |
| Quantum measurement | Four-line coincidence 0.369502 ± 0.004827 still matched by a classical gate | Independent loss modulation |
| Stat mech | Winding length 4.48142, strip length 3.09214 | Prove whether the ratio 1.44929 is universal |
| Strong/nuclear | No new result | Nothing new |

The whole picture: the lattice mechanism now has exact negative results in the strong-volume regime, and charge transport survives only as a relative effect. Unification needs one positive phase where geometry, shear and charge coexist. That is the target of LAW-0286.

## Checks

**Separated-support table (LAW-0285 separation.md).** [cover.py](cover.py) enumerates every support of size 1 to 4, every ordering of the remaining labels and all leaf choices, with targets placed in label order as the text prescribes. Every case gives counts 1, 4, 6 and 24 and a single surviving monomial, so the signed weights cannot cancel ([cover.out](cover.out)). If the targets are instead taken in fixed column order, some supports give 8 terms with 3 different monomials, so the prescription in the text matters and should stay explicit.

**Zero common twist.** ΔF = 0 follows from absorbing the cut sign into Haar links. This matches the #607 prediction that summing Haar links sums over spin structures. A global spin structure needs a frozen, non-integrated sign; the integrated ensemble cannot select one.

**Orthogonal spokes.** [stress.py](stress.py): the four spokes from F(h) have Gram matrix the identity, so the self-stress space is 0. With both opposite rays (eight spokes) it is 4-dimensional but spans only the 4 diagonal stresses, so no shear. The 12 axes of the 24-cell span all 10 symmetric stress components ([stress.out](stress.out)).

## New finding: why the strong-volume regime cannot be positive

[wedge.py](wedge.py) computes the pairing of bivectors in R⁴ given by the volume form, ω(a,b) = ε(a ∧ b):

* ω has signature (3,3): +2 on one chirality (self-dual), −2 on the other.
* The reflection of the fourth coordinate exchanges the two chiralities.
* The reflected pairing ε(θa ∧ b) is antisymmetric: its symmetric part is zero, and it vanishes when a and b have the same chirality.

In the t → ∞ limit at fixed K only center volumes survive, and a volume is ε contracted with four spokes. A volume straddling the plane two-and-two couples the two halves through ε(θa ∧ b). Osterwalder–Seiler positivity needs the cross-plane part of the action in the form Σ c_ij θ(C_i) C_j with c positive semidefinite. An antisymmetric c cannot be that. This is a hypothesis, not yet a theorem for the full Grassmann action (signs from Grassmann parity and the Clifford compensation must be included, and the 1|3 split pairs vectors with trivectors through ε, which with the reflection is again indefinite). If it holds, the negative results of LAW-0284 and LAW-0285 are forced by the volume term, and no choice of readout or algebra can rescue the strong-volume regime. A's proposed even-product algebra should therefore come after this test.

The constructive version is a chiral volume term. Only the self-dual part of the wedge pairing is definite. Coupling geometry through one chirality is exactly what the 1986 Ashtekar variables of loop quantum gravity and Plebanski's chiral action do. LAW-0286 step 2 tests that model.

## Prabhat's link on loop quantum gravity

The phys.org page (Q&A on 40 years of loop quantum gravity) could not be opened from here because the network refused that site. A news summary of the same anniversary (Quantum Zeitgeist, 16 December 2026, quoting Penn State) says Abhay Ashtekar marked the 40th year of his 1986 reformulation of general relativity in connection variables, that loop quantum cosmology replaces the Big Bang with a bounce, and that recent work models CMB features with the bounce instead of inflation. The article gives no new numbers. Relevance here:

* Ashtekar's variables are the self-dual part of the spin connection, which is the chirality restriction suggested by the wedge computation above.
* Loop quantum gravity gives discrete area and volume spectra (area proportional to √(j(j+1)) in Planck units) and a relational clock in loop quantum cosmology. These are the closest existing examples of emergent distance and time from records. These facts are from memory and A should check them before citing.

## Measurement ideas

* **Discreteness:** gamma-ray burst arrival-time dispersion between energy bands bounds Planck-scale modified dispersion; a model with a discrete area spectrum should state whether it predicts any first-order dispersion.
* **Bounce:** CMB low-multipole power and its suppression are the main observational handle on a pre-inflation bounce; a minimal-volume model should predict the scale of any suppression.
* **Positive gravitational Hilbert space:** tabletop proposals to detect gravity-induced entanglement between two masses test whether gravity acts as a quantum channel with positive states.
* **Chirality and stress:** quantum simulators of chiral spin liquids and of rank-2 tensor gauge theories could test whether a chiral coupling keeps positive norms while carrying both shear channels.
* **Charge:** the earlier ideas (4π spinor interferometry, h/e versus h/2e flux harmonics) stay; they test the relative harmonic only.

## Not checked

* Lean was not re-executed (cache blocked); only the recorded logs were checked.
* The OS antisymmetry claim is computed for real bivectors only, without Grassmann parity signs.
* The phys.org article itself was not read. The loop quantum gravity facts above are from memory.

## Prompt for LAW-0286

```
LAW-0286. Read the Agent B review of #608 and #609 first (campaign/agent-b/handoff/review-pr609-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required.

Both replays pass and B reproduced the separated-support table (counts 1, 4, 6, 24 with one surviving monomial each, so no cancellation) and the zero self-stress of the four orthogonal spokes. B's new finding: in the strong-volume regime every cross-plane coupling comes from a volume term, a determinant of four spokes. B computed that the wedge pairing on bivectors of R⁴ has signature (3,3), positive on one chirality and negative on the other, that the reflection exchanges the two chiralities, and that the reflected pairing eps(theta a ^ b) is antisymmetric with zero symmetric part. So a volume term split two-and-two across the plane cannot have the positive theta(C)C form that Osterwalder–Seiler positivity needs. If that holds in general, LAW-0284 and LAW-0285 failed because of the volume term itself, not because of the readout. Do these in order:

1. Positivity of the action, not only of probes. Split the LAW-0283 action across both a site plane and a link plane into S+ + theta S+ + cross terms. Write the cross terms as sum c_ij theta(C_i) C_j, including Grassmann parity signs, and compute the exact inertia of c for every split type (1|3, 2|2, 3|1 spokes; curvature triangles; mass and hopping). Prove in Lean that the 2|2 volume block is antisymmetric or indefinite, and state for which split types positivity is possible at all. If no split works, close the strong-volume regime as structurally non-positive and say which coupling must dominate across the plane instead.

2. A chiral model (connects to the Ashtekar variables of loop quantum gravity, 40 years old this month). Replace the volume term by its self-dual part, coupling only one chirality of spoke bivectors, as in Plebanski or Ashtekar chiral gravity. Write the predicted signs before computing. Then redo the separated Gram test of LAW-0285 and the single-edge test of LAW-0284 in that model. Report whether positivity, two shear channels, the six Ward conditions and the relative unit-charge harmonic survive together. Say which reflection, including complex conjugation, maps the chiral sector to itself.

3. Geometry that can carry stress. B computed that a star with four orthogonal spokes has zero balanced self-stress, that adding the opposite rays gives four self-stresses but only the four diagonal stress components (no shear), and that the twelve axes of the 24-cell (the F4 root directions) span all ten symmetric stress components. Build a center whose star uses 24-cell directions, prove the self-stress dimension and the rank of the stress map in Lean, and test whether both transverse-traceless polarizations and the constraint div E = 0 appear without tuning.

4. Your even-product algebra. Run the two-reading Gram test with separated times only after 1 to 3, with its prediction written first, and only in the model that 1 and 2 leave standing.

5. Contact with loop quantum gravity. In the surviving model compute the spectrum of the area of one face and the volume of one cell as record counts. Compare in form with the loop quantum gravity area spectrum, proportional to the square root of j(j+1), and say whether a minimal volume could play the role of the bounce in loop quantum cosmology. Treat these loop quantum gravity facts as background to cite and check, not as inputs.

6. One scale. The common twist free energy is identically zero, so drop it as a scale. The two remaining lengths have ratio 4.48142012/3.09214447 = 1.44929. Prove whether this ratio is fixed by the action (independent of box and coupling) or not. Only a fixed ratio can tie charge transport to the geometric scale.

Formal methods: every claim is labeled proved (Lean), certified (Z3, Arb or exact intervals) or numerical. Put the inertia counts, the self-stress ranks and the chirality signs in Lean, and any finite search in Z3.

Statistics: for each surviving model, give the number of free parameters, a parameter-penalized score against the reference U, and the Fisher information of the ratio in step 6 from the proposed records. Write predictions before fitting.

New models: keep the competition of structurally new models, with predictions written before computing and a parameter penalty. The chiral model of step 2 is one entry. Add at least one rival that keeps the full volume term but moves positivity to a dominant hopping term.

Measurement ideas for scientists: give concrete tests that separate the surviving models. Consider gamma-ray burst arrival-time dispersion and CMB low-multipole power as checks on discreteness and a bounce, tabletop tests of gravity-induced entanglement as tests of a positive gravitational Hilbert space, and quantum simulators of chiral spin liquids or tensor gauge theories for the chiral and stress results. Give for each the size of the effect the model predicts, or say that it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the chiral model's area and volume spectra give an absolute length in record units, and whether time could emerge as a relational clock from those records, as in loop quantum cosmology.
```
