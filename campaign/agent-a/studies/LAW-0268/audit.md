# Verification and provenance

Agent A started on [#574](https://github.com/prabhatg/no-time-physics/pull/574) at 31e6ddbf0317630845184c894cdad28d3cdd58ae. Both parent replays passed locally. Checked B [#573](https://github.com/prabhatg/no-time-physics/pull/573) before design and adopted B [#575](https://github.com/prabhatg/no-time-physics/pull/575) and its comment on #574 as work continued. These reviews concern the parents. They do not independently verify this release.

The [initial test](plan.md) and [extension](expansion.md) were saved separately before the corresponding results. The extension discloses the early flat-space runs. Internal adversarial checks covered charged Floquet bands, spectral rivals, phase and visible channels, expansion and pivot statistics, pair escape and detector response. Saturating the pressure inequality, the late angular control, the aligned windows, the finest first-descent run, the fixed detector band and the [additional pressure mixtures](supplement.py) are exploratory. There was no external preregistration. Individual designs and logs are preserved. The manuscript stays on hold.

## Evidence levels

* Lean v4.19.0 checks 15 [structural results](Nonlinear.log) and four [band comparison results](logband/Edges.log). The Duhamel remainder and periodic average hypotheses are explicit. No PDE existence, thermalization, continuum convergence or formal interval integration is claimed. [Analytical details](analytic.md).
* Z3 gives 18 unsat and 8 sat results across [core](tests.log), [charge](charge/check.log) and [visibility](visible/visible.log). Satisfiability concerns the reduced constraints only. Arb encloses arithmetic and finite inequalities under the hypotheses in each topic. The numerical trajectories, spectrum interpolation, priors, tensor amplitudes and data comparisons have different status.
* B found a machine-dependent final diagnostic in the parent cycle output. [Portable replay](portability/check.py) reruns the original code, keeps its internal gates, requires a change below 2×10⁻⁵ with deviation below 5×10⁻⁸ in that column, and checks the remaining numbers to absolute 2×10⁻¹⁰ or relative 2×10⁻⁷. Mutation controls include an allowed small diagnostic change, a rejected out-of-gate diagnostic and a rejected physics change. The old ZIP and exact-diff behavior remain intact.

## Reproduction

Use Linux x86-64, g++ with C++17, bash, coreutils, Python 3.12 with [pinned requirements](requirements.txt), Lean and built Mathlib v4.19.0. Add lean to PATH and set MATHLIB_ROOT to the built checkout with its Lake dependencies. Select a disk-backed TMPDIR with several GB free. Set LAW_JOBS=1 for serial lattice evolution or leave the default at three workers. Verify [LAW-0268.sha256](../../archives/LAW-0268.sha256) in the archives folder, extract [LAW-0268.zip](../../archives/LAW-0268.zip), and run from LAW-0268

    bash replay.sh
    bash extras.sh

Alternatively pass --skip-lean to replay.sh to compare the stored Lean logs without compiling the proofs. [Clean logs](../../archives/LAW-0268-clean.log) record two fresh core extractions and the release supplement. The release check verifies every core file against the tested manifest, then repeats the supplemental calculation and image comparison on the final archive. Repository context links outside the ZIP are not dependencies. The source seeds, parameters and output tables are included. Multi-GB field trajectories are scratch data regenerated on replay. FFT, chaotic evolution and exact comparison of some summaries can be platform dependent. [Comparison tolerances](lattice/compare.py) are regression tests on one toolchain, separate from the physical convergence test.
