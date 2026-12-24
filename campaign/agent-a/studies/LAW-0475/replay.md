# Reproduction

[Archive](../../archives/LAW-0475.zip) · [SHA-256](../../archives/LAW-0475.sha256) · [Clean log](../../archives/LAW-0475-clean.log) · [Forecast commit](https://github.com/prabhatg/no-time-physics/commit/c420d8cb9fd1b40ab8d5558e174687906a5bccb6) · [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51647583115)

From the extracted study, use Python 3.12 in a fresh environment.

```bash
python -m pip install --no-deps -r requirements.txt
bash verify.sh --skip-lean
```

With Lean and Mathlib v4.19.0 configured on LEAN_PATH run `bash verify.sh`. Alternatively use `lake env lean /absolute/path/to/LAW-0475/Work.lean` from the pinned Mathlib checkout with the cache installed and compare all 15 L475 axiom reports to [Work.log](Work.log). The [workflow](../../../../.github/workflows/law-0475-check.yml) runs Lean on the tree, then checks the digest and extracted contents and runs the Python tests.

1. [Lean](Work.lean) formalizes arbitrary support cancellation of the signed column, a weighted sandwich, conditional stability, scalar propagation, meter and tag implications. It does not formalize the Fourier reduction, the entire sign-support decomposition, the physical coupling or statistics.
2. [face.py](face.py) uses exact rational arithmetic and Z3 real linear constraints. The row generator [matrix.py](matrix.py) is adapted from [LAW-0473](../LAW-0473/hierarchy.py), exposing column labels. For two and three slots at three calibrations, nine endpoint checks are sat and six outside-hull queries unsat. No unknowns. The [vertices](vertices.tsv) refer to the symmetric projected program. [witness.py](witness.py) reconstructs the unused-setting rows from them and computes binomial tail probabilities.
3. [signed.py](signed.py) verifies the signed weights, each exterior coefficient and the sharp perturbations with fractions through 32. [meter.py](meter.py) checks the overlap counts of tag permutations and three deficit values through 32, and the finite energy and sampling identities.
4. [sweep.py](sweep.py) performs 112 numerical optimizations with HiGHS interior point and checks primal residuals. It rounds numerical answers to ten decimal places before the printed summary. [figure.py](figure.py) draws the stated three-slot probabilities. The five logs, rational vertices and SVG are compared byte for byte. No random seeds or physical recordings are used.
5. [prior.py](prior.py) is an optional full-checkout topic screen of previous laws. Its output is included. Links to other studies resolve in the repository. The [protocol](protocol.md) follows initial analytical discovery and precedes the main numerical sweep. No preregistered empirical claim is made.
