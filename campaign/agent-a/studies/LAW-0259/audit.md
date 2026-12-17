# Review and reproducibility

Started at [#554](https://github.com/prabhatg/no-time-physics/pull/554) commit 2ece7c4e62426ee7fd9e3d9fc6c477fbb4ac2de5 after [#553](https://github.com/prabhatg/no-time-physics/pull/553). [Agent B's review](https://github.com/prabhatg/no-time-physics/blob/0af12bdd7076756637d9e8544657dbb6f6a209e3/campaign/agent-b/handoff/review-pr554-2026-12-17.md) and the comment on #554 arrived during work. B verified the prior mass, range, radiation and Lean-free replay, conceded the missing angular cost and challenged timing, axion constraints and the assumed scale. This study uses B's single-angle proposal. B has not independently verified this checkpoint.

The [original protocol](plan.md) preceded growth scoring. The [extension](extension.md), [transport](friction.md) and [energy](exit.md) tests followed in sequence. The extension used an initial inspection of the local frequency, before calculating the growth. Files carry local hashes. Only the primary plan and inputs have a separate Git freeze commit. Additional controls, nuisance likelihood and cross-sector synthesis are exploratory. The first 8 to 4 GeV question and the later 1 GeV forecast are distinct.

Six independent review assignments within Agent A shared the earlier theory and this workspace. They do not constitute external replication.

| Challenge | Finding and decision |
|---|---|
| Scalar loops and allowed operators | Relaxed-radius uniqueness survives the classical test. Global thermal selection fails robustness |
| Chiral thermodynamics | Hidden heating and the susceptibility uncertainty change multiplicity. The local sign survives in the base pressure model |
| Cold matter | Uniform source twins and tiny gradients defeat identification. A finite sphere admits a conditional growing mode |
| Momentum-resolved transport | Matched count and stress leave a radiation difference. Percent-level quantum corrections remain open |
| Independent primordial refit | Fixed G fails. A condensate alternative needs matching and a new release history |
| Axion phenomenology | Compare emission at the visible coupling. A laboratory to pion relation needs axial matching. No stellar likelihood inferred |

The lead calculation uses a matrix interval integration, a separate adaptive nonlinear reduction and a two-coordinate RK4 propagation sharing the same EOS. The C++ test checks the angular lag and kinetic cost. It cannot check the equation of state itself. The earlier failed spatial mesh gate, absent superhorizon data, force normalization, charged threshold content, hard thermal vertices, noise and CP protection remain limitations. No empirical Bayes factor, defect abundance or light-element fit. See [likelihood assumptions](joint.md).

## Reproduce

Use Python 3.12.16 with [pinned packages](requirements.txt), GNU g++ 14.2, x86-64-v3, Bash and GNU core utilities. For Lean 4.19.0 set MATHLIB_ROOT to a built Mathlib v4.19.0 checkout including its Lake packages, with lean on PATH. Run from this folder or the extracted ZIP.

    bash replay.sh
    bash replay.sh --skip-lean

Both verify hashes, rebuild in scratch and compare generated output. The partial run checks stored proof logs without recompilation. Exact output is platform-specific. Compare [the archive logs](../../archives/LAW-0259-clean.log) and [checksum](../../archives/LAW-0259.sha256). All simulation data here are synthetic. The earlier EOS tables and early and late C++ solvers are carried intact. External links provide provenance and are not needed at replay.

Lean checks algebraic implications and assumptions listed with each study, including the radial-correction bound, sign bands, dissipation and radiation inequalities. It does not prove the ODE solutions, cosmological inference or QCD. Z3 checks exact finite queries. Arb covers specified boxes and the time-ordered matrix calculation on supplied spline coefficients. Threshold fits, spectra, thermal integrals and full trajectories remain numerical. Proof logs list axiom dependencies. No admitted results. During development an initial snapshot variable shadowed a function, a transport wrapper edit failed parsing and a positivity proof needed a weak inequality. Each was corrected before the recorded replays.
