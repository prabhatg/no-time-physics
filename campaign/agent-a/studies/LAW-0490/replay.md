# Reproduction map

Starting snapshot [8628302](https://github.com/prabhatg/no-time-physics/commit/862830267b782d7f82996c8503e1a63184faecea). The LAW-0489 archive SHA-256 was 9b94f64edea13f4e53d75e1dab2b9bbad069c620306b4b12c9a9d76ba94b3410. We recovered it separately and reproduced five logs and its SVG from a clean extraction. Its prior Lean run was not repeated. The new [gate](gate.md) was committed separately before the new measurements were extracted. Later choices are identified in [data.md](data.md).

From campaign/agent-a/archives run

```sh
sha256sum -c LAW-0490.sha256
d=$(mktemp -d)
unzip -q LAW-0490.zip -d "$d"
bash "$d/LAW-0490/verify.sh" --skip-lean
```

Python 3.12.16, standard library, Linux libz3.so.4 version 4.13.3.0 for the recorded local logs. Run without --skip-lean inside a mathlib v4.19.0 environment with lean on PATH. For example, from a mathlib checkout after lake exe cache get, use lake env bash "$d/LAW-0490/verify.sh". See [Lean verification](https://github.com/prabhatg/no-time-physics/actions/runs/52700330269) and [axioms](Work.log). Sixteen declarations, no proof holes. One unused nonzero assumption in eliminateGate is harmless in Lean's totalized division. The [first attempt](https://github.com/prabhatg/no-time-physics/actions/runs/52700049673) had three residual polynomial goals and a nonzero-denominator proof failure, repaired without altering the physical prediction.

- [Work.lean](Work.lean) establishes normalized-label symmetry, ratio identification, composition gap, conditional exchange transfer, exponential memory bounds, inverse odds, loss and distance algebra. It does not certify stochastic independence, the reported measurements or the physical mapping.
- [checks.py](checks.py) emits complete QF real arithmetic inputs with --queries. Eight excluded violations and six pinned witnesses. No unknown results or timeouts. The connected case has two exchange edges. Single-boost ambiguity uses two positive shutter strengths with different normalizations. The delay witness exchanges travel and waiting. The ray example only tests a product. Full physical rivals are in the reports.
- [machine.py](machine.py) uses exact enumeration and floating-point controls at 1e−9 or tighter. [mathcheck.py](mathcheck.py) and [physicalcheck.py](physicalcheck.py) are separate audit programs. [source-audit.md](source-audit.md) contains an optional NumPy sensitivity calculation outside the standard-library replay.
- [score.py](score.py) reads [inputs.csv](inputs.csv). Values are literature summaries, with no raw detector files. [design.py](design.py) computes conditional tails using exact integers. [figure.py](figure.py) draws the prospective curves from the formulas. All main programs are deterministic. Compare the six logs and the regenerated figure byte for byte on the reference environment. Platform-dependent final digits on another system should be inspected at relative or absolute 1e−9 without accepting any changed decision.
- The manifest covers all files inside the directory except itself. The ZIP digest and actual clean replay are retained beside the ZIP. The handoff and evidence indexes live outside it.
