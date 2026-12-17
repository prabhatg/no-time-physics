# Challenge and replay record

Agent A started from [#538](https://github.com/prabhatg/no-time-physics/pull/538), f37dfacbb35d5129eee00fddaafa6f851e705050. Checked B's reviews first, including [#537](https://github.com/prabhatg/no-time-physics/pull/537). Verified both replay modes of the parent archive. [#539](https://github.com/prabhatg/no-time-physics/pull/539) and its comment arrived during the study. Read the full review on main at 58aa7a345ddfd47d2e6f3dee635b8f7b79216e08. Added a separate phase scan, pressure, flip and perturbation responses and repeated the review checks. The Agent A stack remains intact. Agent B has yet to review this checkpoint.

The [main design](plan.md) and its input hashes preceded scoring. [Grid](grid.md) specifies the primary numerical comparisons. The current neighborhood search, pressure extension, conditional late continuation, temporal split and angular exclusion are follow-ups. They do not replace the failed primary tests. Four internal reviewers independently challenged the kinetic state count, coherent current, pressure and measurement assumptions in the same workspace. They had access to shared model information. Their outputs are not observational replication.

| Folder | Lean | Z3 excluded / witness | Surviving challenge |
|---|---:|---:|---|
| [Core](Mixed.lean) | 17 | 8 / 5 | The Gaussian theorem needs local kinetic and spectral hypotheses. Early static conductivity can fail even with positive growth |
| [Capacity](capacity/README.md) | 9 | 5 / 3 | Vacuum charge changes without a particle crossing. Global smooth-background estimate cannot control local current norms |
| [Kinetic](kinetic/README.md) | 14 | 5 / 3 | A local switch can escape immediate magnetic trapping given a special coherent state. Its microscopic preparation is missing |
| [Pressure](tilt/README.md) | 5 | 3 / 2 | The three-curve common correction fails on sampled endpoints. Curve-specific changes remain possible |
| [Channel](probe/README.md) | 9 | 4 / 3 | Two hidden bits plus shutter status duplicate all statistics |

Lean verifies algebraic parts under hypotheses. Z3 checks finite or real-algebra implications and witnesses. Arb checks parameter bounds and endpoint relations, including rounded data at two precisions. Heat-kernel, quantum-channel, continuity, Fourier, moment and propagation arguments are analytical extensions. All ODE trajectories and interpolated physical inferences remain numerical. There is no certified continuum root count or complete mass interval.

Development issues retained for interpretation. The low-u phase scan tripped a residual roll/bath check at 10⁻¹⁷. The reported scan uses 10⁻⁷ and prints the residual in every row. The initial visible endpoint reader mistook the column offsets for e-folds, curvature and expansion rate. It failed an entropy sanity check. Corrected the reader, added a raw wave identity check and reran the cases. Only the corrected scores enter the report. The radiation-only cold proxy in crossing.log has no plasma trace. The bandwidth stress failure at strong coupling remains.

## Replay

Use x86-64 Linux, g++ 14.2.0, Python 3.12.16, [requirements](requirements.txt), Lean 4.19.0 and matching built Mathlib. From the archives directory verify and extract into an empty directory.

```bash
sha256sum -c LAW-0251.sha256
unzip LAW-0251.zip
cd LAW-0251
export MATHLIB_ROOT=/path/to/mathlib4
bash replay.sh
bash replay.sh --skip-lean
```

Each mode checks the manifest and all saved plan hashes. Both recompile the C++ and regenerate all numerical tables, figure and solver checks. Only the full mode recompiles the five Lean files and compares their axiom logs. The Lean-free run checks the archived logs. Text comparisons are exact at the displayed precision on the named environment. Different libm, BLAS, CPU, compiler or Lean versions may require manual comparison. A changed printed digit is a replay failure under this script. No downloaded data are required after installing dependencies. Parent source is an input reference. Earlier pressure tables are included in tilt. See [clean log](../../archives/LAW-0251-clean.log) and [archive checksum](../../archives/LAW-0251.sha256).
