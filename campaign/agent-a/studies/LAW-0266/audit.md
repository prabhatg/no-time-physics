# Audit and reproducibility

Parent [#569](https://github.com/prabhatg/no-time-physics/pull/569) at 66d87d5e0153322463554800ac38981c65c42d18. The parent archive hash and clean replays with and without Lean passed. The initial review available was [#568](https://github.com/prabhatg/no-time-physics/pull/568). The later [B review #570](https://github.com/prabhatg/no-time-physics/pull/570) of the parent and its comment were read during this study. B has not thereby endorsed LAW-0266. [Initial protocol](plan.md), [threshold extension](gauge.md), [matrix challenge](texture.md) and [release test](release.md) are preserved in order. Their hashes establish the exact files. They do not independently timestamp discovery. The substudies include their own design notes.

| Challenge and reviewer | Resolution | Remaining limitation |
|---|---|---|
| B asked for the absolute origin vacuum and explicit scales | [Matching](matching.md) proves the algebra and gives the vanishing condition | Open protection of the finite constant and explicit Higgs scale |
| B asked for a dark prediction | [Dark loop](dark/README.md) tests 55 phase cases, brackets a root, and removes local terms from a shape test | Matching freedom survives. Two Yukawas can break the angular symmetry |
| B asked for four controls and a supertrace | [Costs](controls.md) and [partners](bosons/README.md) include actual gauge running | Exact paired cancellation at one loop changes gauge and strong dynamics |
| B asked for non-Gaussianity, running and axions | [Response](cmb/README.md) includes a blind pulse and stresses | Conditional on a repaired parent trajectory and a specified transfer |
| B asked for nuisance costs | [Priors](prior/README.md) includes Higgs, top and EDM stresses | Synthetic likelihood, no new observation |
| Internal frame and spectral reviewers | [Frame](frame/README.md) and [Higgs](spectra/README.md) allow a polynomial transfer and independent operators | Extra coefficients evade a unique inference |
| Internal cold and gauge reviewers | [Cold](cold/README.md) catches the saddle and radiative tadpole. [Frontier](frontier/README.md) bounds continuous schedules | Local truncation, uncertain initial running and force interpolation |
| Internal fluid reviewer | [Heat](heat/README.md) and [fall](fall/README.md) replace first arrival with a specified final density | A one-pass [free channel](production.md) fails, interacting reheating remains open |

The internal reviewers worked on separate calculations under a shared parent and common inputs. The threshold calculations reuse the inherited interval integrator, the mode calculations use the inherited Cartesian solver, and the two fluid histories share a transport implementation. These are complementary attacks. They are not independent reproductions of all underlying algorithms. The strongest claim was narrowed twice, first to constrained matching and then to squared-mass dependence. The mixed U texture and favorable gauge inputs survive. The initial range conversion in exploratory code was corrected to ℏc=197.32698×10⁻¹² GeV μm. Root intervals are clipped to the physical mixing domain when the requested endpoints do not exist. The cold tadpole audit records a failed numerical margin. No unresolved solver unknown is used as evidence.

## Replay

Use Python 3.12.16 with [requirements](requirements.txt), Lean and mathlib 4.19.0, a populated mathlib build including its Lake packages, bash and GNU coreutils. Set MATHLIB_ROOT to that mathlib checkout, with lean on PATH. From the extracted LAW-0266 folder run

    bash replay.sh
    bash replay.sh --skip-lean

Check the [ZIP](../../archives/LAW-0266.zip) using [its checksum](../../archives/LAW-0266.sha256) from the archives directory. [Clean logs](../../archives/LAW-0266-clean.log) cover both extractions. The manifest checks all files except itself. Source, fixed numerical inputs, deterministic grids, control failures, logs, figure and protocols are included. No stochastic samples are required. The partial replay checks the saved Lean log only. Byte equality of numerical logs may depend on the environment. Repository links outside the archive refer to context, with no external data needed for replay.

[Lean](Trace.log) checks 39 declarations and prints axioms. The finite matrix proof defines multiplication via finite indexed sums. It does not derive the one-loop action, continuum inequalities, gravity, a quantum state or a transfer law. Z3 checks 27 exclusions and 14 satisfiable cases across the logs. They cover reduced relations. The simple burst comparison uses the separate analytical bound. Arb checks arithmetic, root brackets and the stated running enclosures. ODE forecasts, fits, likelihoods, pole-to-laboratory interpolation, and extrapolations to QCD and reheating have their own assumptions.
