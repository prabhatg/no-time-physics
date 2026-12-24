# Reproduction

The [archive](../../archives/LAW-0474.zip), [outer hash](../../archives/LAW-0474.sha256) and [clean log](../../archives/LAW-0474-clean.log) are in the repository. Inside the extraction use Python 3.12 and the [pinned requirements](requirements.txt).

```bash
python -m pip install --no-deps -r requirements.txt
bash verify.sh --skip-lean
```

With Lean and Mathlib v4.19.0 configured on LEAN_PATH use `bash verify.sh` for both parts. Alternatively from that Mathlib checkout with the cache installed run `lake env lean /absolute/path/to/LAW-0474/Work.lean`. Compare the 21 lines starting with 'L474 to [Work.log](Work.log). See the [successful proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51640674727) and [workflow](../../../../.github/workflows/law-0474-check.yml). The workflow checks Lean against the study, then when present compares the archive with the in-tree study and replays its Python outputs.

* [Work.lean](Work.lean) covers all support sizes via recursive finite differences, branch arithmetic, the envelope conditional on the dual row identity and marginal equations, mixtures and scalar game implications. The full process-space reduction, positivity coupling, optical system and experiments are outside Lean.
* [dual.py](dual.py) uses exact rational Krawtchouk moments on every exterior count class through 12. [second.py](second.py) tests the independent coupling locally up to ten zeros and the moment formula for sizes 1–9, 12, 16, 24 and 32. The unbounded arguments are in [theorem.md](theorem.md).
* [games.py](games.py) has 50 unsat and two sat decisions, no unknowns. At each N through 12 the reduced constraints cover continuous real e, not a sampled grid. The old cyclic certificates remain in LAW-0473. [control.py](control.py) enumerates the three-slot physical controls using integers. [tests.py](tests.py) uses numerical matrix exponentials and exact-distribution numerical binomial tails. [figure.py](figure.py) draws the analytical boundary. All runs are deterministic without seeds.
* [prior.py](prior.py) is optional and needs earlier reports in a full checkout. [prior.tsv](prior.tsv) includes the resulting digests. The [prospective protocol commit](https://github.com/prabhatg/no-time-physics/commit/791ecf416950c62171ea6af60d2fd0317987d7f5) followed the analytical discovery and preceded the numerical intervention forecasts. No empirical records are bundled.

The clean check compares five logs and the SVG byte for byte. Links to other laws and the archive resolve in the full repository.
