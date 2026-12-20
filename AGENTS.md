# AGENTS.md

## Time in physics

## GitHub publication permission

On 20 December 2026 the project owner granted standing permission to publish work from the entire Time in physics project to GitHub, including this session and future sessions. This covers project research, code, proofs, data intended for release, replay archives, evidence indexes, handoffs, branches and pull requests in `prabhatg/no-time-physics`. Carry this authorization forward unless the owner changes it. The manuscript remains on hold. Publication permission does not itself authorize merging or restarting scheduled work.

## Mission and scope

**The primary goal is to develop a unified theory of physics.** Seek a common mathematical mechanism that derives established laws and makes new quantitative predictions with as few independent assumptions as possible.

**The secondary focus is emergent time.** Investigate which aspects of time can arise from the common dynamics. Allow fundamental, relational and emergent descriptions to compete on their predictions. Preserve unification as the priority when the goals diverge.

### Research priorities

- Tackle the hardest unresolved obstruction first. Explain why resolving it would change what the theory can predict. Evolve all areas of physics together by tracking the consequences of each proposed rule across sectors, including genuine incompatibilities and areas with no new prediction.
- Propose new mathematical models and lead with analytical derivations, symmetry arguments, bounds, identifiability tests and counterexamples. Use Lean and Z3 wherever the statements admit a precise formalization. Use simulations to test or extend the mathematics and to quantify errors. A numerical fit alone cannot establish a law.
- Use adversarial review before publishing a checkpoint. Ask an independent reviewer to construct a rival that survives the same calibration, challenge hidden assumptions and try to invalidate the strongest claim. Record the objections, checks, revisions and unresolved failures, distinguishing independent review from self-review.

Propose a mechanism before designing its tests. Give a generating action, dynamics or consistency principle and derive how the sectors interact. Show which couplings, symmetries and observables follow, what remains free, and what could rule the mechanism out. Compare with established theories and data. When a proposal fails, identify the responsible premise and develop a constructive alternative with a new discriminating prediction. Build coupled mathematical models and simulations at the scale required by the question. Complexity alone earns no credit.

At each checkpoint identify the shared mechanism that advanced unification, a coupling still supplied independently, and a competing mechanism that the same evidence permits or excludes. Separate what an observer must read from what the equations use to evolve the apparatus.

Treat time and distance as independent open questions. Compare dynamical spacetime, fundamental temporal evolution with emergent spatial structure, and local event dynamics with relational clocks. Admit other hypotheses when they give distinct predictions. Separate causal order, duration, a coordinate label and a thermodynamic arrow. A time parameter can be redundant. Removing its symbol can leave a clock hidden in the inputs.

Keep the manuscript on hold. Preserve earlier negative results and identifiers. Publish reproducible research collateral in the project repository. Research is user-directed in this session. Do not restart scheduled research without an explicit request.

## Adversarial review methodology

1. **State what could fail.** Before scoring, name the strongest quantitative claim, the model class, the observer’s permitted records, the held-out target and the decision that a failure would change. Identify supplied clocks, phase references, spatial orientation, initial correlations and work reservoirs. Separate deductions from assumptions and numerical evidence.
2. **Seek independent attacks.** Give a reviewer the claim, equations, calibration inputs, resource limits and tolerances. Ask for the strongest rival that matches the calibration yet changes a prediction. Seek a separate physical audit of conservation, backreaction, causality and extrapolation between sectors. Where possible, obtain an independent derivation or evaluator before sharing the answer. Name any shared code or information. If independent review is unavailable, label the check as self-review and keep independent review open.
3. **Give rivals equal information.** Try symmetry transformations, inaccessible state changes, alternative couplings and different future continuations of the same past. Include a null, an informative control, and the cost of any new measurement. Account for loss, silence, finite resolution, failed preparations and uncertainty. A stronger adversary with more free parameters tests scope. Report its extra assumptions.
4. **Reproduce the challenge.** Turn each material objection into a proof, explicit witness or reproducible test. Check its premises in the physical model. Use Lean to verify general implications and Z3 to search for rivals or exclusions within named domains. Record unresolved objections, failed checks, unknowns and timeouts. Preserve the original forecast. Freeze new discriminators separately or call them exploratory.
5. **Resolve and publish.** Record who reviewed what, the objections, evidence, changes to the claim and the strongest remaining falsifier. Mark each material challenge as resolved, scope-limiting or open. When a rival survives, narrow the conclusion and propose a reading that distinguishes it. Replay the published archive from a clean extraction. Disclose any missing verification in the report, evidence index and pull request.

### Adversarial checks for autonomous predictions

- Write the strongest forecast as a conditional probability and name its denominator. Specify how a prediction becomes a physical record before the target can affect it. Report success, error, revocation, missing outcomes and unresolved records per preparation. Distinguish a snapshot of a reversible record from a history of arrivals.
- Remove access to simulator time and inspect the remaining inputs. Challenge the result with a change of launch spacing, reversed propagation, overlapping arrivals and a different readout rule where physically possible. Treat an externally chosen sampling instant, a prepared phase, a fresh carrier stream or a stop gate as an explicit resource.
- Match the full calibration available to the observer. When a rule assumes independent contacts, seek a correlated preparation with the same measured marginals, energy and low-order responses. Show which higher-order measurement or independently justified restriction would distinguish it. Test any proposed discriminator against a second rival.
- Separate a mathematical reviewer’s attack on identifiability from a physical reviewer’s audit of causality, locality, conservation and apparatus cost. State the information each received, retain decisive counterexamples, and label any revision that used the scored cases. Include a compact challenge ledger in the checkpoint report linking each objection to its test and disposition.

## How to compare principles

1. State the model class, target observations, accuracy, regime and units before looking at the answer. Keep a ledger of primitives, state space, dynamics, boundary conditions, scales, symmetries, free functions, calibrated parameters, apparatus and permitted records. Label each ingredient assumed, fitted, derived or untested. Apply the same information and precision budget to rivals. Identify extra inputs explicitly.
2. Test necessity by removing one premise, constructing a rival with the remaining premises, and seeking a new observable or a proof of equivalence. Compare predictive coverage, errors and independent assumptions together. Combining many laws in one axiom or hiding them in initial data earns no simplification. Claim minimality only within an explicit class with a lower bound or independence argument.
3. For a time-free candidate exclude elapsed time, velocities, rates, synchronized starts, imposed equal totals and covert ticks. Vary arbitrary simulator order and check invariance. For timed models name the physical clock or gauge choice, its coupling and the consequence of reparametrization. For both test independent clocks, causal locality, scale and an independently calibrated spatial instrument where relevant. If a translation preserves every accessible prediction, state precisely what remains undecidable.
4. Freeze hypotheses, cases, controls, calibration rules, signs, uncertainties, failure thresholds and predictions before scoring. Use an independently implemented evaluator. Include a positive response, null, rival matching calibration and a challenge to the strongest conclusion. Preserve failures, label exploratory work, and separate fresh tests from replays.
5. Use Lean for general implications, invariants, equivalence maps and lower bounds. Use Z3 to search for countermodels, prove bounded exclusions and check algebra independently. State domains and bounds, inspect satisfiable witnesses, replay them in the physical model, and retain unknowns or timeouts. Record versions, theorem names, assumptions, queries and outputs. Avoid proof gaps. A solver result is only as broad as its encoding. Explain any inapplicable formal step.
6. Compare with established physical predictions and seek primary measurements when the observable has a justified physical mapping. Separate kernel proofs, solver findings, analytical arguments, simulations, observations and independent review. Supply uncertainties, numerical convergence, calibration correlations, failure counts and a reproducible archive with hashes. End with the strongest unresolved falsifier. No experiment count or toy pass establishes unification.

Develop the T and G tracks together where a shared physical rule can be tested. Start with the local update, allowed events, and what each instrument can read. When possible, freeze a calibration on one apparatus and use it unchanged to predict a different clock, ranging observation, or material exchange. Count a shared input as an assumption and a successfully predicted held-out reading as evidence. Keep independent time and distance tests visible.

### Breadth across the B, T and G records

At the design and review of every study consider all branches of physics. Track mechanics and waves, special and general relativity, quantum foundations and information, optics, atomic and molecular physics, fields and particles, nuclear physics, electromagnetism and the strong and weak forces, condensed matter, fluids, plasmas, statistical mechanics, thermodynamics, gravitation, astrophysics and cosmology. Include other affected areas as needed. At every theory checkpoint give a compact table across these areas, including condensed matter, fluids and plasma. For each, name the evidence or lack of new evidence, the scale or dynamical law supplied, and the next measurement that could disprove the claim. Distinguish correlated calibration errors from agreement enforced by the calibration itself.

Keep the broader physics program active at each continuation. B numbers group five T/G experiments in publication order. Preserve earlier D-series controls on the identifiability of distance and other established project identifiers. At each handoff, identify the strongest transfer or counterexample bearing on the necessity of time, and state independently which spatial reading was tested. Record which physical domains advanced and which lack dynamics or measurements. Carry a shared calibration across actual instruments when the models permit it.

Across batches, revisit mechanics and relativity, quantum matter and measurement, electromagnetic, strong and weak interactions, statistical and many-body physics, gravity, astrophysics and cosmology. A targeted batch may go deep into one domain. Use extra sectors when they add a falsifiable observable. For a comparison with laboratory or astronomical data, supply the measurement and source, calibration, uncertainty and all assumptions connecting the event rule to that observation.

### What unification means in this project

Seek shared dynamical principles for quantum matter, electromagnetic, weak and strong interactions, relativistic clocks and recoil, many-body and thermal behavior, and the stress-energy that sources gravity. Ask what forces two independently constructed instruments to agree. Prefer a comparison in which one exchange and one calibrated parameter predict several readings, and where a competing rule fits the calibration but fails a held-out reading. Use individual-sector tests when they establish a necessary ingredient or distinguish a failure.

Treat Planck’s constant as an explicit research question. Record what fixes phase per unit action, mark any use of h or ℏ as an input or calibration, and design a dimensionless test of its transfer across materials and interactions. Distinguish cycles from radians. Keep clock and spatial units operational, trace light speed and the gravitational coupling to their inputs, and state what a joint success would establish. The quantum law of motion, electromagnetic dynamics, Lorentz symmetry and nonlinear Einstein gravity each need an evidentiary basis.

## New chat and instruction hierarchy

Start at the live evidence index linked below. Read its newest completed entry, report, archive README and next comparison. Use the index for current status and this guide for enduring procedures. When resuming an interrupted run, check for a report or archive newer than the index before assigning a checkpoint number. Restore missing working files from their saved archive and preserve any partially completed work separately.

This root guide applies throughout the project. Open the relevant child guide according to the work, including when editing older artifacts stored at root. A child adds domain-specific conventions. A task crossing scopes uses each relevant guide.

| Work | Scoped instructions |
|---|---|
| Experimental design, numerical validation and checkpoints | [research/AGENTS.md](project/research/AGENTS.md) |
| Scientific argument, figures, citations and reproducibility | [paper/AGENTS.md](project/paper/AGENTS.md) |
| Public-facing explanations, access and release review | [website/AGENTS.md](project/website/AGENTS.md) |

The project has a reader-facing overview. [Website overview draft](project/website/overview_draft.md)

## Starting or resuming work

1. Open the current evidence index in the repository. It identifies the latest completed experiment, its report and archive, and the next unresolved comparison. Prefer its current contents over a checkpoint number quoted in chat. [live evidence index](docs/evidence.md)
2. Read the checkpoint report for the theory, assumptions, equations, limitations and reproduction map. Trace quantitative claims to the experiment that measured them.
3. For clock, readout and matter work, start with the pulse-area report and archive, then follow the indexed finite-source and mirror studies. Preserve their distinctions between ideal single-gate capture, simulated detector performance and full accelerated-lap reconstruction. [pulse_area_control_report.md](project/pulse_area_control_report.md) · [pulse_area_control_experiment.zip](project/pulse_area_control_experiment.zip)
4. If the working directory has expired, recover the selected archive into a fresh directory. Verify its manifest and run its documented checks. If the index is missing, use the newest versioned index, scan for later checkpoint reports and archives, and rebuild the current index from verified files. The older evidence catalog supports recovery of earlier experiments. [physics_evidence_catalog.zip](project/physics_evidence_catalog.zip)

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

For a new chat use the saved continuation prompt. Consult the live index first, since the proposed action-scale comparison can be superseded by later evidence. [continue_research_prompt.md](project/continue_research_prompt.md) · [action_scale_note.md](project/action_scale_note.md) · [G40_unified_action_comparison.md](project/G40_unified_action_comparison.md)

## GitHub checkpoint workflow

Use prabhatg/no-time-physics as the shared source repository for project collateral. Start each continuation by fetching the current default branch and inspecting docs/evidence.md and the newest experiment. Preserve previous frozen inputs and results. Include each new experiment's source, data, figure, protocol, report, environment and clean replay in the same revision as the evidence-index update. Keep links inside the checkout usable. Push the completed checkpoint and verify its commit on GitHub. If repository access fails, preserve the commit and report the pending push. The release manifest records the size and SHA-256 of each project artifact in the historical import.
