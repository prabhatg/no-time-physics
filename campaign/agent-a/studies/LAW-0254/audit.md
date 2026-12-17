# Reproduction and adversarial review

Started on [#544](https://github.com/prabhatg/no-time-physics/pull/544) c5965fe1a09795b846202cd4fd613e980f6cb6a8. Checked #543, then read [B's new review](https://github.com/prabhatg/no-time-physics/blob/9ebadef3028929799af8424cd48fb7d4eb374e09/campaign/agent-b/handoff/review-pr544-2026-12-17.md) and comment on #544. B reproduced the previous multiplier and withdrew the physical tanh route. The new control shows a timing correction and a separate stress criterion. B has yet to review this checkpoint.

The [initial protocol](plan.md) preceded numerical scores. [Return prediction](extension.md) followed the grid. [Wider-band protocol](held.md) preceded fresh seeds 300–307. [Response](response.md) covers post-review additions. Four independent internal reviewers shared the parent action and scales. One extended its gauge reduction to three dimensions. All studies use prescribed metric units.

| Scope | Lean | Z3 UNSAT / SAT | Disposition |
|---|---:|---:|---|
| [Core](Return.lean) | 21 | 8 / 5 | Energy, virial, response moments, scaling and feedback implications. Sign gate fails |
| [Pulse](pulse/README.md) | 10 | 4 / 2 | Independent long-wave attack and finite-band interval confirmation |
| [Gauge](gauge/README.md) and [cube](hard/README.md) | 12 | 4 / 2 | Finite reduced heating bound. Weak transfer in 3D. No final helicity sign |
| [Rival](rival/README.md) | 12 | 5 / 3 | Stability at one energy, long-wave failure elsewhere |
| [Records](records/README.md) | 14 | 5 / 5 | Passive point delay excluded under calibration, shape and active rivals survive |

69 Lean statements, 43 Z3 queries. Lean checks algebraic implications with printed dependencies. The filter matching, continuum integrals and differential comparisons use paper arguments. Arb at 128–256 bits covers constants, conditional intervals and component enclosures. The independent ideal linear band around κ=.03 alone gives rms energy contrast >2.8×10⁻¹¹, above the homogeneous loss scale. The reduced gauge bound is limited to its finite cold-start domain. None of the 3D trajectories has a rigorous global error enclosure. Preserved challenges include hard-box omission, late stress nonconvergence, phase rivals, failure of the sign test and an initially reversed gauge-coordinate ordering corrected by the divergence diagnostic. An initial rapid run assumed an outgoing .1 event that never occurs. The separate rapid driver uses bath transfer as its observable. The follow-up output header was aligned with its column order before replay.

## Replay

Use Linux x86-64, Python 3.12.16 with [pinned packages](requirements.txt), g++ 14.2.0 and a built Lean and Mathlib 4.19.0 for full mode. Start from campaign/agent-a/archives.

```bash
sha256sum -c LAW-0254.sha256
unzip LAW-0254.zip
cd LAW-0254
export MATHLIB_ROOT=/path/to/mathlib4
bash replay.sh
bash replay.sh --skip-lean
```

[Replay](replay.sh) verifies hashes and regenerates numerical, solver, synthetic and figure outputs. Full mode recompiles proofs. Lean-free mode checks existing logs. Printed digits and exact comparisons can depend on compiler, math libraries and CPU. [Archive](../../archives/LAW-0254.zip) · [Checksum](../../archives/LAW-0254.sha256) · [Fresh extraction logs](../../archives/LAW-0254-clean.log).

[Grid](grid.log) has 21 runs. −999 means no threshold event observed. [Paths](path.csv), [plane](plane.csv), [follow-up](follow.log), [late samples](late.csv), [held scores](held.log), [rapid control](rapid.csv), [conditional branches](cold.log) and [spectra](spectrum.log) are deterministic outputs. Held rows contain the first 16 follow-up columns, five final field statistics and two high-frequency power fractions. The last three rows are refinement controls. The branch rate −1 denotes complete rapid transfer. [EOS](eos/flow.py), [solver](solve.py) and [trace integrator](trace.cpp) are inherited from LAW-0253. Only the necessary inputs and numerical kernels are reused. Cross-study links require a repository checkout.
