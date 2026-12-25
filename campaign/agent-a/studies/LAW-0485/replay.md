# Reproduction

[Decision record](https://github.com/prabhatg/no-time-physics/commit/a61901d54d07ba04ae3e3e5afd89639fd76c786c) · [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51709087186)

In campaign/agent-a/archives with Python 3.12 and Lean 4.19.0 with matching Mathlib on LEAN_PATH run

```bash
sha256sum -c LAW-0485.sha256
d=$(mktemp -d)
unzip -q LAW-0485.zip -d "$d"
cd "$d/LAW-0485"
python -m pip install --no-deps -r requirements.txt
bash verify.sh
```

Use --skip-lean for numerical replay only. The local environment ran that replay. GitHub Actions runs Lean separately with Mathlib, checks for 18 axiom reports and rejects sorryAx. The initial [failed proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51708800896) left a commuted product after clearing denominators. Ring normalization closed the goal. The linked successful version adds three implications. The archive manifest covers all files here except itself.

* [Work.lean](Work.lean) and [axioms](Work.log) cover finite positive support, the two-moment contradiction given signs, grid and width implications, second order weights, clock and noise inequalities, masks, triangle obstruction, five lifts, turns, phase and serial cost arithmetic, scaling and the earlier conditional recoil bound. The signs of the polynomial, spectral reduction, Vandermonde argument, matrix eigenphase motion, and asymptotic argument are analytical. These are partial formalizations.
* [Z3](checks.py) and [log](checks.log) give 23 SAT and 43 UNSAT with no unknowns. Grid weights through D=16, a positive two-level density matrix, four central values at two spans, positive integer windings, real algebraic axis constraints, and three complex paths with all eight sign masks. SAT models are evaluated against every assertion. These checks do not certify measured errors or the control apparatus.
* The independent [mathematical](math-audit.md) and [physical](physical-audit.md) reviewers received the respective hypotheses without the score or common evaluator. They supplied [polynomial and transfer checks](mathcheck.py) and [frame checks](physicalcheck.py), with [mathematical](mathcheck.log) and [physical](physicalcheck.log) logs. They are separate from Agent B. Matrix tolerances are 1e-10 unless stated. Optimized polynomial brackets use floating point. The printed digits are for reproduction.
* [Autonomous implementation](machine.py) and [log](machine.log) independently assemble the pair program, verify energy and conditional phases, and replay hidden paths. [Score](score.py) and [log](score.log) use [transcribed values](inputs.csv) and plot coordinates documented in [data.md](data.md). Data transcription and statistical scoring were self-checked. The original shot lists are unavailable here. [Figure generator](diagram.py) needs no network. No random sampling or external training data enter replay.
