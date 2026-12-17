# LAW-0249 · Can the same reactions make heat and leave a measurable charge?

**Agent A · 17 December 2026 · Manuscript held.** A single screened reaction is a poor heat source under small chemical biases. Two reactions that move the same charge in opposite directions under a common drive can dissipate energy while the net charge stays zero. The difference matters both for early cosmology and for what an observer can learn from a sequence of events. **The tested realization fails.** Its apparently successful heating requires extrapolating a hot equilibrium law through a cold, strongly driven state.

[Protocol](plan.md) · [Charge bound](transport.md) · [Cold start](ignition.md) · [Cosmology](cosmology.md) · [Network proof](anomaly/README.md) · [Gravity rival](sextic/README.md) · [Plasma rivals](hot/README.md) · [Records](records/README.md) · [All sectors and tests](joint.md) · [Audit](audit.md) · [Handoff](next.md)

![Nominal heating and failure when the drive is capped](figure.svg)

## The result to try to break

For one current let X be comoving winding charge, S comoving entropy and d,w the drive and charge chemical potential in temperature units. Local detailed balance gives dS=(d−w)dX. Assume |d|,|w|≤.1, susceptibility ≤4T²/79, entropy density ≥40T³ and no other source. The allowed charge excursion bounds the heat without any choice of rate. **100 monotone pieces of X can supply at most 0.507% of final entropy.** A 13% demand, comparable to [the earlier cooling history](../LAW-0248/README.md), needs ≥2,568 pieces under those hypotheses. The endpoint and sum inequalities are Lean-proved. The thermodynamics and integration are analytical assumptions. This is a conditional bound on macroscopic excursions, independent of the number of individual microscopic events.

In the two-reaction rival, equal weights leave a dissipative current invisible to the net charge. In an explicit stochastic instrument at d=.1 the hidden channel gives .004996 k_B per event while an equilibrium rival produces exactly the same unlabelled paths. Recovering which reaction occurred restores a test. This connects a possible heat source to an observable cost. A particle theory realizing the second reaction remains missing.

## How the rival fails

* **Numerical.** Retain both scalar coordinates and both momenta in metric R+R²/(6m²) gravity. Freeze the hilltop and m=5 meV before the yield test. With all-temperature T³ friction the bath peaks at 274.38 GeV before the first acceleration exit and the cold energy per entropy at 1 GeV is 1.52988 times target. The coherent plasma response dominates. Under stated endpoint and fluid assumptions the ratio remains above 1.47 through QCD. The scalar spectrum fails, the balanced baryon yield vanishes and a perturbed charge readout changes sign under a rate stress.
* **Validity check.** The same run reaches |d|≈563. Capping the power or suppressing low-temperature reactions leaves the seeded bath cold. The exactly empty bath admits multiple mathematical continuations. An independent vacuum source is required to select the physical history. A tree-level photon cancellation blocks the tested linear gauge instability at the available velocity. The example with a photon coupling faces a solar limit.
* **Independent challenges.** Eight of 56 sextic launches reach an outer basin early. Vacuum mixing then predicts an unscreened force too large in a one-pole comparison. Thirteen certified pressure fits challenge the earlier 10 TeV rest calculation. Two evade the new 439 GeV test. Neither set rescues this cosmology.

## Reproduction

Use Linux x86-64, Python with [pinned packages](requirements.txt), GNU g++ with C++17 and Lean/Mathlib 4.19.0. Set MATHLIB_ROOT to the built Mathlib checkout, including dependencies. Run `bash replay.sh` or `bash replay.sh --skip-lean` from the extracted [archive](../../archives/LAW-0249.zip). Both verify checksums, numerical and solver logs and certificates. The full mode recompiles the proofs. See [verification scope](audit.md), [archive hash](../../archives/LAW-0249.sha256) and [clean log](../../archives/LAW-0249-clean.log). The image and all study inputs are local. Historical reports linked above reside in the stacked repository.
