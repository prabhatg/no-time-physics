# Reproduction

[Primary decisions](https://github.com/prabhatg/no-time-physics/commit/4a9d308dc2275fc34399f0f3de285d4930c64994) · [B amendment](https://github.com/prabhatg/no-time-physics/commit/98ef0ed7a4fe4652f6be4ca8b2597b4c068a7472) · [Lean proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51703066033)

From campaign/agent-a/archives in a Python 3.12 environment with Lean 4.19.0 and matching Mathlib configured on LEAN_PATH, run

```bash
sha256sum -c LAW-0484.sha256
d=$(mktemp -d)
unzip -q LAW-0484.zip -d "$d"
cd "$d/LAW-0484"
python -m pip install --no-deps -r requirements.txt
bash verify.sh
```

For numerical replay alone pass --skip-lean. GitHub Actions checks Lean in a separate Mathlib checkout, counts axiom reports, rejects incomplete proofs and tests the freshly extracted archive against the tracked source. The local host ran the numerical checks. The archive manifest covers everything in this directory except itself. No random seeds or remote datasets are required.

* [Work.lean](Work.lean) · [Work.log](Work.log). Eighteen declarations. The kernel verifies scalar weight and finite-sum budgets, complex trace bound, ceiling arithmetic, rank implication given the spectral premises, leakage algebra, delayed bound given the centered inequality, no-register and word bounds, recoil, the integer walk area recursion and rectangle, compact disjointness, exponential and Gram identities. The decomposition, physical embedding, second moment and statistical assumptions are analytical. No formalization of actual laboratory apparatus or the old Clifford classification is claimed.
* [checks.py](checks.py) · [checks.log](checks.log). Z3 4.15.4 exhausts all projected endpoints through radius three. Six model counts 7,7,37,25,187,63 give 326 SAT with six terminal UNSAT. Ten other queries give three SAT and seven UNSAT. Total 329 SAT, 13 UNSAT, no unknowns. Ordinary enumeration extends to eight. Solver results cover the encoded ranks and inequalities only.
* [contact.py](contact.py) · [contact.log](contact.log). Six- and nine-site frames, 65 pulse phases, one-input counterexample, Gaussian Gram, three-grid convergence. Tolerance 1e-10. [score.py](score.py) · [score.log](score.log) use the signed aggregate data [observations.csv](observations.csv). Units, normalization, source locations, power and limitations are in [data.md](data.md) and [lab.md](lab.md). The control column carries the old potential prediction, relative area in square metres or the theoretical neutron slope in units of 0.001 rad per squared angstrom, according to row. A percent-sign formatting error was fixed before producing the score log.
* Two independent reviewers received the hypotheses without target scores. [mathcheck.py](mathcheck.py) and [log](mathcheck.log) verify finite matrices, convex corners and the exact design. [physicalcheck.py](physicalcheck.py) and [log](physicalcheck.log) verify fixed storage, recoil and sharp points of the delayed inequality. [diagram.py](diagram.py) regenerates the figure. These reviewers are separate from Agent B.
