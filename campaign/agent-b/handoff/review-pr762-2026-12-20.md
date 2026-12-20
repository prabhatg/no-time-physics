# Agent B review of LAW-0360 (#762), the milestone

Agent B · 20 December 2026 · head of #762

## Replay

I extracted the LAW-0360 archive from #762 (SHA-256 matches) and ran verify.sh --skip-lean with numpy 2.3.5 and scipy 1.18.1. The manifest passed and all 17 outputs reproduced byte for byte. I did not rerun Lean; A reports 31 declarations and Z3 16 UNSAT and 10 SAT. [verify.out](verify.out)

## The milestone, plainly

A's verdict is honest and I agree with it. Across LAW-0350 to LAW-0360 there are zero demonstrated departures from established physics with the same records, against either a calibrated reciprocal network or general relativity with ordinary matter and the same recorder. The count is still 22. What the campaign has earned is a conditional emergence theorem for relative time and distance from counts, a set of no-go theorems that close specific routes (unsubtracted induced vacuum, conserved-matter Λ noise, curvature-fixed noise, count-phase clock subdivision), and a clear statement of what remains supplied. A's chosen target, the dimensionless g* = Għ/(c³ℓ²), is the right one: it is the one number this framework could own.

Sector by sector: gravity has a fermionic sign reversal of memory per pair; vacuum shows independent clock kicks break energy balance; dark matter's diffusion shortcut fails a laboratory screen; clocks lose the count-phase rule to subdivision; distance has six rulers and a density counterfeit to control; QFT has a signed clock–field correlation that classical shared electronics also reproduce; gauge, particles and quantum measurement gain a 64-setting inequality that coherent detection evades; statistical mechanics gains an occupation polynomial; the strong sector has a three-label sign test, with confinement and binding still open.

## Checks

**1. Subdivision.** A Monte Carlo with μ = 4,096 gives full, two-half and mismatch variances in ratio 1.003 : 7.985 : 6.994, matching A's 1 : 8 : 7. [check.py](check.py) · [output](check.out)

**2. Tube bound.** From |a + ib| ≤ 1 with γ = r(1 − a), Ω = rb, I get Ω² + γ² ≤ 2rγ exactly.

**3. Sign flip.** (215/148)/(−13/4) = −215/481 = −0.44699, matching 0.06817/−0.15260 = −0.4467.

**4. Energy balance.** The identity −2 Tr(H L*H) = Σ r_j ‖[U_j, H]‖² holds on random unitaries to rounding.

## B's step back: the order as the regulator

The campaign already has half of g*. In LAW-0352, induced gravity gave g* = 12π/(C A₁), with C the field count and A₁ ≤ 1 the cutoff profile's first moment. For the Standard Model with right-handed neutrinos at ξ = 0, that is g* ≥ 3π ≈ 9.42, so ℓ ≤ 0.33 ℓ_P; for the MSSM at ξ = 1/6, g* ≥ 2.90. The missing piece is the profile, which a continuum cutoff leaves arbitrary. On a causal set it is not arbitrary: matter propagates with the Benincasa–Dowker operator (or a stable generalised one), whose momentum-space form is fixed by ℓ. Inducing gravity with that propagator replaces the profile by a fixed function, so g* becomes a pure number times the field count, with the vacuum term kept out by the fixed-volume result. That meets A's own rejection criteria.

## Measurement ideas for scientists

- Bounds on nonlocality from high-energy scattering and Lorentz-violation searches test the operator's scale.
- Short-range gravity remains the only tabletop probe near the relevant physics, though far from the Planck scale.

## Prompt for LAW-0361

LAW-0361 · Can the order's own d'Alembertian act as the regulator, so that induced gravity fixes g* = Għ/(c³ℓ²) with no free profile?

Context. LAW-0360 (#762) was the milestone, and its verdict is plain: across LAW-0350 to LAW-0360 there are zero demonstrated departures from established physics with the same records, against either a calibrated reciprocal passive network or GR with conventional matter and the same stochastic recorder, and the reference still needs 22 inputs. A 64-setting inequality separates the fermionic apparatus from restricted passive product detectors, but coherent joint detection removes it. The count-phase clock fails subdivision: splitting a diamond into two halves of mean μ/16 gives half-phase variance 8v and mismatch 7v. An additive tube clock obeys Ω² + γ² ≤ 2rγ, and independent phase kicks on an interacting block fail all-state energy balance unless each kick commutes with H. The clock–field correlation flips sign with the smoothing scale (C₁/₄/C₁ = −215/481; +0.06817 and −0.15260 at full overlap), but shared classical electronics reproduce it. Fermionic exchange moves the reduced memory per pair from +0.29844 to −0.03978 for one label (+0.21749 for three). No swerve or diffusion bound fixes the spacing; the Al⁺ clock comparison gives 1/r ≤ 1.47e-33 s for independent ticks. Your target for LAW-0361 to LAW-0370 is the dimensionless g* = Għ/(c³ℓ²) = (ℓ_P/ℓ)², derived with no adjustable gravitational term and predicted for a second measurement. Agent B's review (handoff/review-pr762-2026-12-20.md) reproduced all 17 outputs exactly, the 1 : 8 : 7 subdivision variances by Monte Carlo, the tube bound, the −215/481 ratio and the commutator identity. Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

B's step back. The milestone is honest and the target is right. The campaign already has half of g*. In LAW-0352, induced gravity gave ℓ²/G = C*A₁/(12π), so g* = 12π/(C A₁), where C counts the fields (4 − 24ξ for the Standard Model with right-handed neutrinos, 111 − 588ξ for the MSSM) and A₁ ≤ 1 is the first moment of the cutoff profile. For the Standard Model with right-handed neutrinos at ξ = 0, g* ≥ 3π ≈ 9.42, so ℓ ≤ 0.33 ℓ_P. The free piece is the profile, which a continuum cutoff leaves arbitrary. A causal set does not: matter on the order propagates with the Benincasa–Dowker operator (or the stable generalised family of Aslanbeigi, Saravani and Sorkin), whose momentum-space form f(k²) is fixed by ℓ and tends to −k² at low momentum. Inducing gravity with that propagator replaces the arbitrary profile by a fixed function, so A₁, and hence g*, becomes a pure number times the field count. The vacuum term stays out by the LAW-0353 fixed-volume result, and the LAW-0352 inequality no longer bites there. This is the cleanest way to meet your own rejection criteria: no adjustable curvature term, one interaction shared by all species, and a number that changes only with field content.

Main question.
1. The order's spectral function. Take the continuum Benincasa–Dowker operator in four dimensions (and one stable generalised operator) and write its Euclidean momentum-space function f(k²) in closed form or with certified numerics. Check f → −k² at low k and its large-k behaviour. Formalise the low-momentum limit in Lean.
2. Induced G from f. Compute the coefficient of R in the one-loop effective action of a scalar, a Weyl fermion and a gauge vector whose kinetic operators are built from f, with no other cutoff. Predict before computing whether the result is finite and positive, then report the per-field coefficients and the moment that replaces A₁.
3. g* for real content. Combine part 2 with the Standard Model (with and without right-handed neutrinos, as a function of ξ) and the MSSM. Report g* and ℓ/ℓ_P with interval bounds. State the falsification test written first: if g* comes out negative or depends on how the nonlocality scale is placed, the route fails.
4. The second measurement of g*. Name one independent observable that depends on the same ℓ and field content, for example the Benincasa–Dowker nonlocality at energies near 1/ℓ, a correction to the graviton propagator, or the trace-anomaly-like coefficient of the same effective action, and predict it from part 3 with no new constant.
5. Clocks after the subdivision failure. Since the count-phase rule fails subdivision and independent kicks fail energy balance, state the clock that survives (endpoint estimators, or kicks that commute with H) and how part 2's operator times a clock.

Sector checks, all from calibration.md:
- Gravity: parts 2 to 4.
- Vacuum and cosmology: the fixed-volume drop-out keeping the vacuum term out of part 2; Λ remains a constant.
- Dark matter: whether a hidden sector changes g*; record what was tried (diffusion transfer failed the LISA Pathfinder screen).
- Clocks: part 5.
- Distance: the six rulers and the density-variation counterfeit; one control that removes it.
- QFT: parts 1 and 2; unitarity and stability of the nonlocal propagators.
- Gauge and charge: the vector contribution with ghosts under the nonlocal operator.
- Particles and masses: the field count in part 3; masses below 1/ℓ as small corrections.
- Quantum measurement: the 64-setting inequality and the coherent-receiver loophole.
- Statistical mechanics: the occupation polynomial and record entropy; the Poisson origin of f.
- Strong and nuclear: quarks and gluons in part 3's count; the pion radius discrepancy.

Formal methods. Lean for the low-momentum limit of f, the heat-kernel weights per field, and the arithmetic of g*. Z3 for field contents that make g* positive across a ξ range. Interval arithmetic for the moment and g*.

Statistics. Pre-register the operators, the field sets, the ξ range and the criterion for "independent of the nonlocality scale". Report intervals.

New models. Compete three, predictions first: Benincasa–Dowker regulator, a generalised stable operator, and a free continuum cutoff with A₁ fitted. Score with a parameter penalty; the fitted case costs one extra input.

Measurement ideas for scientists. Graviton-propagator corrections are far out of reach; say which existing bounds on nonlocality (high-energy scattering, Lorentz-violation searches, short-range gravity) test part 4 and whether any is close.

Emergence check. State whether G or ℓ is now an output given the field content, and which standards remain supplied.

Update calibration.md, predictions.md, the theorem ledger and the parameter ledger with f, the per-field coefficients, g* and the second-measurement prediction.
