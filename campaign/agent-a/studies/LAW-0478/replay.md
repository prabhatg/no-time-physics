# Reproduce LAW-0478

The [initial protocol](https://github.com/prabhatg/no-time-physics/commit/7c38900bea11856510e681809be874129553db41) and [absolute-size amendment](https://github.com/prabhatg/no-time-physics/commit/9a0544503b3d6c20ece49f3b36fdec1283925608) are separate commits. The amendment responds to Agent B. The seed, extra power grid, isotope substitutions and spatial challenge are exploratory. There was no live instrument stream. Thresholds and the mixture family preceded the power study.

From campaign/agent-a/archives run the following in a fresh directory with Python 3.11 or 3.12 and a Lean 4.19.0 environment with matching Mathlib on LEAN_PATH.

```bash
sha256sum -c LAW-0478.sha256
d=$(mktemp -d)
unzip -q LAW-0478.zip -d "$d"
cd "$d/LAW-0478"
python -m venv "$d/env"
source "$d/env/bin/activate"
python -m pip install --no-deps -r requirements.txt
bash verify.sh
```

The --skip-lean switch only skips the compiler. [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51673929275) compiled Work.lean with twelve axiom reports. The workflow on the completed branch compiles the same file and compares the unpacked tree with the source. The local clean log records Python and solver replay. Check the final PR run independently. The manifest covers every other archive entry. The external SHA covers the entire ZIP. No live download of an experimental dataset is required.

* [Work.lean](Work.lean) and [Work.log](Work.log) cover projection and identical (contrast and mimic), trace, spacing, spread, forceRatio (algebra after differentiating), chiral, lightPole and mixingBound (finite matrix), shellLaw and shellSpread (recurrence and mixture), rectangle (a necessary interval inequality). The compiler gave a style warning in identical. No incompleteness axiom. The physics assumptions, differentiation, sphere integral, numerical thresholds and statistical coverage are separate arguments.
* [decision.py](decision.py) and [log](decision.log) contain twelve Z3 real-arithmetic checks, ten unsatisfiable and two satisfiable. The witnesses are a single-isotope error and room under an illustrative direct-only cap. Integer weights use gyros in kHz/T and charges in ten-thousandths. The last region checks encode rounded inequalities after numerical evaluation. Z3 does not certify experimental limits or transcendental evaluations. The narrow direct-only example is a planning comparison. The solar test relaxes detection to a favorable mean crossing, yet still fails.
* [balance.py](balance.py), [source.py](source.py) and [shell.py](shell.py) reproduce the independent checks with their own conventions and [logs](balance.log), [source output](source.log) and [spatial output](shell.log). [model.py](model.py) evaluates the main geometry and checks the force derivative by a central difference. The main formula uses logarithms to retain the very small fixed signal. Orientation sums are tested to 10⁻¹⁵ nHz at the injection and force derivatives to 10⁻⁸ relative. The spatial code checks angular quadrature under refinement. The exact log comparison uses pinned packages and one BLAS thread. The optimizer's last digits may depend on platform. Compare physically significant digits separately before attributing a difference to the theory.
* [prior.py](prior.py) regenerates [prior.tsv](prior.tsv) inside the complete earlier checkout at #1012 with this study added. It is a provenance utility outside the numerical replay. The index lists hashes for 476 local records and a pointer to [issue 65](https://github.com/prabhatg/no-time-physics/issues/65). No claim that keyword matches exhaust related physics.
