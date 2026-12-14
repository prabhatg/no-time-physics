# LAW-0157 · mathematical review supplement

**VERIFIED provenance.** These four Python scripts are the mathematical reviewer's original exploratory calculations. They use the copies of bench.py, geometry.py, lift.py and quartic.py from LAW-0156/math156 at 3a2d3d093e74a710499a6edaa1b627843cab40e9. This is an internal adversarial check with shared code. Agent B's independent reviews are separate. The [full study](../../studies/LAW-0157/README.md) and its original archived bytes are unchanged.

**VERIFIED replay.** Run bash replay.sh in this directory with Python 3.12, SymPy 1.14.0 and python-flint 0.9.0. It checks the manifest, executes each script separately and compares the resulting logs. The two direct scripts specialize the bundled quartic solver by reading its source. Run with the matching source versions. The logs were regenerated from the original scripts when preparing this handoff.

| File | Role |
|---|---|
| rival.py | Ambient rank screen at three values of the diagonal parameter. The third is exploratory. |
| shape_ind.py | Reconstructs the equation normal, runs lattice reduction and tests candidate shapes. The line with ambient relation rank 361 leaves no weak pair. |
| direct.py | Computes crossed differences at the old equation after changing the map. Rank 361 is the untuned control. |
| dtune.py | Repeats the calculation on the rival tuned shape at rank 359. |

**VERIFIED scope.** The direct logs list QQQL and uude in that order modulo 10009. The first residual coordinate chosen by the exploratory scripts can depend on the input. These scripts diagnose the failure of the naive cancellation. For a fixed coordinate across entries, the exact rank argument, the uddN channel and the two-prime checks use [the main calculation](../../studies/LAW-0157/flavor.md). The physical review is already preserved in [physical.md](../../studies/LAW-0157/physical.md), Coverage.lean and selection.py. **UNRESOLVED** A physical decay rate and a consistent mechanism eliminating the remaining left-handed channel.
