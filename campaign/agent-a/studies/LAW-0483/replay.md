# Reproduce LAW-0483

[Protocol commit](https://github.com/prabhatg/no-time-physics/commit/1c19e7e3dc546f6c9a78568f5788b5dc699858d5) · [Successful proof check](https://github.com/prabhatg/no-time-physics/actions/runs/51696514654)

From campaign/agent-a/archives use a Python 3.12 environment with Lean and Mathlib 4.19.0 on the path and LEAN_PATH set for Mathlib.

```bash
sha256sum -c LAW-0483.sha256
d=$(mktemp -d)
unzip -q LAW-0483.zip -d "$d"
cd "$d/LAW-0483"
python -m pip install --no-deps -r requirements.txt
bash verify.sh
```

Use --skip-lean only for a separate numerical replay. The push workflow runs Lean in the pinned Mathlib checkout, checks all 14 axiom reports for missing proofs and compares the unpacked tree to the source. The manifest covers every study file except itself. The archive checksum is external. No downloaded data, seeds or untracked imports are required for the Python calculations.

* [Work.lean](Work.lean) and [Work.log](Work.log) record 14 checked declarations. Relocation uses scaled approximants and closedness of the finite linear image. Dimension uses injectivity, surjectivity, Hermitian dimension and the diagonal witness implication. Polarization, cosine bound, dual upper bound, integral trace gap, missing-axis defect and scalar finite-reference identities are formal. The matrix-to-hypothesis steps, group growth, full channel argument and interpretation of measurements are analytical. [Initial run](https://github.com/prabhatg/no-time-physics/actions/runs/51696214647) failed because a redundant ring tactic followed an already closed goal. It was removed. Lean ran on GitHub, not on the local host.
* [checks.py](checks.py) and [checks.log](checks.log) use Z3 4.15.4 on exact reals and integers. Four satisfiable and thirteen unsatisfiable queries, no unknowns. Two-vertex multigraph in tree gauge, invariant matrices, trace restriction, diagonal witnesses through size ten and invariant projector. The endpoint search is exhaustive through length eight in Python. A first script draft used an unhashable Z3 object as a dictionary key, corrected before enumeration.
* [score.py](score.py) reads [readings.csv](readings.csv) and [munich.csv](munich.csv). Source locations and assumptions in [data.md](data.md), exact output in [score.log](score.log). The counts are hand-transcribed public aggregate data. The comparison uses the original headline runs, without a pooled p-value. Finite-M inversion, priors, growth gap, GWTC-3 translation and laboratory sample sizes are exploratory.
* The mathematical and physical reviewers independently wrote [mathcheck.py](mathcheck.py) and [physicalcheck.py](physicalcheck.py) before seeing scores. They received the proposed assumptions, not one another's implementations. They are separate from Agent B. Character multiplicities and sphere moments agree exactly through M=64. See [mathcheck.log](mathcheck.log) and [physicalcheck.log](physicalcheck.log). [diagram.py](diagram.py) renders the enumerated counts and triplet ceiling. The lab protocols are proposals only.
