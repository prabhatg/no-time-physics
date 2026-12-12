# AGENTS.md

## Time in physics

Follow the [root mission and research methodology](../AGENTS.md).

**What is the smallest set of fundamental physical principles from which the known laws of physics can be derived, and is time required among those principles?**

Treat time and distance as independent open questions. Compare dynamical spacetime, fundamental temporal evolution with emergent spatial structure, and local event dynamics with relational clocks. Admit other hypotheses when they give distinct predictions. Separate causal order, duration, a coordinate label and a thermodynamic arrow. A time parameter can be redundant. Removing its symbol can leave a clock hidden in the inputs.

Keep the manuscript on hold. Preserve earlier negative results and identifiers. Publish reproducible research collateral in the project repository. Research is user-directed in this session. Do not restart scheduled research without an explicit request.

### What unification means in this project

Seek shared dynamical principles for quantum matter, electromagnetic exchange, relativistic clocks and recoil, and the stress-energy that sources gravity. Ask what forces two independently constructed instruments to agree. Prefer a comparison in which one exchange and one calibrated parameter predict several readings, and where a competing rule fits the calibration but fails a held-out reading. Use individual-sector tests when they establish a necessary ingredient or distinguish a failure.

Treat Planck’s constant as an explicit research question. Record what fixes phase per unit action, mark any use of h or ℏ as an input or calibration, and design a dimensionless test of its transfer across materials and interactions. Distinguish cycles from radians. Keep clock and spatial units operational, trace light speed and the gravitational coupling to their inputs, and state what a joint success would establish. The quantum law of motion, electromagnetic dynamics, Lorentz symmetry and nonlinear Einstein gravity each need an evidentiary basis.

## New chat and instruction hierarchy

Start at the live evidence index linked below. Read its newest completed entry, report, archive README and next comparison. Use the index for current status and this guide for enduring procedures. When resuming an interrupted run, check for a report or archive newer than the index before assigning a checkpoint number. Restore missing working files from their saved archive and preserve any partially completed work separately.

This root guide applies throughout the project. Open the relevant child guide according to the work, including when editing older artifacts stored at root. A child adds domain-specific conventions. A task crossing scopes uses each relevant guide.

| Work | Scoped instructions |
|---|---|
| Experimental design, numerical validation and checkpoints | [research/AGENTS.md](research/AGENTS.md) |
| Scientific argument, figures, citations and reproducibility | [paper/AGENTS.md](paper/AGENTS.md) |
| Public-facing explanations, access and release review | [website/AGENTS.md](website/AGENTS.md) |

The project has a reader-facing overview. [Website overview draft](website/overview_draft.md)

## Starting or resuming work

1. Open the current evidence index in the repository. It identifies the latest completed experiment, its report and archive, and the next unresolved comparison. Prefer its current contents over a checkpoint number quoted in chat. [live evidence index](../docs/evidence.md)
2. Read the checkpoint report for the theory, assumptions, equations, limitations and reproduction map. Trace quantitative claims to the experiment that measured them.
3. For clock, readout and matter work, start with the pulse-area report and archive, then follow the indexed finite-source and mirror studies. Preserve their distinctions between ideal single-gate capture, simulated detector performance and full accelerated-lap reconstruction. [pulse_area_control_report.md](pulse_area_control_report.md) · [pulse_area_control_experiment.zip](pulse_area_control_experiment.zip)
4. If the working directory has expired, recover the selected archive into a fresh directory. Verify its manifest and run its documented checks. If the index is missing, use the newest versioned index, scan for later checkpoint reports and archives, and rebuild the current index from verified files. The older evidence catalog supports recovery of earlier experiments. [physics_evidence_catalog.zip](physics_evidence_catalog.zip)

## Conducting an experiment

- Choose a question that can distinguish competing physical rules. Check existing reports first. Replaying a saved run verifies it; record that separately from a new experiment.
- Before scoring, record the candidate rule, observable, controls, held-out cases, parameters, units, seeds or deterministic enumeration, failure threshold and established-physics benchmark. Label exploratory follow-ups and preserve the primary score.
- Include a positive response and a counterexample when the observable permits both. A silent model can pass a null test. Use an independent analytical, numerical or refinement check appropriate to the claim. Preserve failed predictions, solver failures that affect interpretation, and the data needed to inspect them.
- For gravity, identify what fixes the physical interval scale, how matter changes the geometry, and which probes share a coupling. Specify dimension, signature, boundary data, and any metric, slicing, transport or field equations supplied as inputs. Distinguish a flat Euclidean compatibility check, a weak-field observable, linearized spin-two dynamics and nonlinear Lorentzian Einstein dynamics.
- Publish the research collateral in the designated public GitHub repository. Keep the manuscript and historical copies of it private.

## Preserving the theory and results

Save the new checkpoint report and a reproducible experiment archive in the project repository. Include the protocol, executable code, input and output data, seeds, assumptions, failed controls, dependency versions and replay commands. Record hashes for frozen inputs and the archived snapshot. Keep earlier checkpoint artifacts addressable.

Record the theoretical argument, result, limitations and reproduction map in the checkpoint report. Update the canonical evidence index with direct links to the report and archive and the next open question. Save a versioned index for the checkpoint. Use the current file versions when editing so overlapping runs do not overwrite newer results. Before reporting completion, verify successful saves and that a fresh reader can locate the supporting evidence through the index. A conversation response or temporary working copy is insufficient for preservation.

## Current handoff

Read the first checkpoint entry and the next open comparison in the live index. Check for a later report before running it, especially when scheduled and manual runs overlap. For distance studies, record the calibration specimen, what each reader can observe, the scales supplied to the underlying equations and any pair of systems whose readings coincide despite different equilibrium spans.

For a new chat use the saved continuation prompt. Consult the live index first, since the proposed action-scale comparison can be superseded by later evidence. [continue_research_prompt.md](continue_research_prompt.md) · [action_scale_note.md](action_scale_note.md) · [G40_unified_action_comparison.md](G40_unified_action_comparison.md)

## GitHub checkpoint workflow

Use prabhatg/no-time-physics as the shared source repository for project collateral. Start each continuation by fetching the current default branch and inspecting docs/evidence.md and the newest experiment. Preserve previous frozen inputs and results. Include each new experiment's source, data, figure, protocol, report, environment and clean replay in the same revision as the evidence-index update. Keep links inside the checkout usable. Push the completed checkpoint and verify its commit on GitHub. If repository access fails, preserve the commit and report the pending push. The release manifest records the size and SHA-256 of each project artifact in the historical import.
