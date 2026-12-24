# Reproduction · 24 December 2026

[Primary lock](https://github.com/prabhatg/no-time-physics/commit/b064de79bf4503eb18be05803800c745c780578b) · [Dimension amendment](https://github.com/prabhatg/no-time-physics/commit/681e2fa6bf01c29cb5ca9c4233d60296616c2d1f) · [Second filling](https://github.com/prabhatg/no-time-physics/commit/340ac2115b2c21b0a75220b59ee63185804c2aac)

From campaign/agent-a/archives, with Lean 4.19.0 and matching Mathlib on LEAN_PATH and Python 3.12 installed, run

```bash
sha256sum -c LAW-0482.sha256
d=$(mktemp -d)
unzip -q LAW-0482.zip -d "$d"
cd "$d/LAW-0482"
python3 -m venv "$d/env"
source "$d/env/bin/activate"
python -m pip install --no-deps -r requirements.txt
bash verify.sh
```

The --skip-lean switch replays numerical tables with separate compiler verification. MANIFEST.sha256 hashes each study file except itself. Outputs are compared in a new temporary directory. Older reports linked from here reside in the full checkout. No article scans, private notes or manuscript files are included.

* [Work.lean](Work.lean), [20 reports](Work.log). The [first compiler run](https://github.com/prabhatg/no-time-physics/actions/runs/51685996541) left the odd exponent equality open after rewriting. The [verified revision](https://github.com/prabhatg/no-time-physics/actions/runs/51686297186) supplies that equality explicitly. The proof covers the dimension recurrence, rank-one contradiction and tolerance, conjugate swap on a line, internal commutator on complex pairs, integer block parity, sign and dimension implications. In particular onlyOne assumes the derived path scalars and noDim assumes the planar witness. The representation argument, existence of the planar experiment, and physical orientation identification are not kernel proofs. The last is unresolved.
* [checks.py](checks.py), [results](checks.log). Nineteen exact arithmetic and bounded sequence queries, 11 unsatisfiable and 8 satisfiable. All witnesses re-evaluated. No timeout. The planar query checks logical compatibility only. The exhaustive scheduling check restricts three directed moves to Boolean occupancies. The cyclic labels are bounded integers. The lab transfer assumptions are not encoded.
* [operations.py](operations.py), [output](operations.log). Deterministic angles, Gram calculations through K=8, exterior minors, two explicit hopping algebras and three finite clock and shift examples. Matrices compared at absolute tolerance 1e−10. Exact binomial planning distribution evaluated numerically. [Independent character code](audit.py) and [log](audit.log) use integers through K=64.
* [phase.py](phase.py), [signed inputs](phases.csv), [output](phase.log). Original units and source locations in [data.md](data.md). Gaussian approximation conditional on the paper's fits. Also contains fit-derived neutron widths, explicit calibration stress rows, injection controls and uniform angle quadrature. [diagram.py](diagram.py) draws [turn.svg](turn.svg) from rows neutron, third and fifths. No sampling or seeds.

## Challenge ledger

|Source and information available|Challenge and disposition|
|---|---|
|Independent mathematical reviewer received the axioms and suggested obstruction, no data or code.|[Weyl character proof](math-audit.md) confirms the restriction. A globally truncated boson model evades factorization. Its two-mode control defeats any stronger two-mode claim.|
|Independent physical reviewer received the mode and doublet assumptions and pair protocol, no scores.|[Commuting-site control](physical-audit.md) reverses the exchange and identifies the singlet sign. Explicitly replayed in the main evaluator. A residual two-body phase remains open.|
|B #1023 reviewed the preceding LAW after work started.|[Dimension amendment](dimension-gate.md). Physical turn and dimension gates fail. The universal extension is separately ruled out under the selected winding interpretation.|
|Author stress checks after 1/3.|The [2/5 lock](surface-gate.md) precedes extraction of the numerical 2/5 result. Charge and coupling stress rows are exploratory. Conventional theory ties. No external reviewer certified the empirical mappings.|

After [correction #1024](gauge.md), [gauge.py](gauge.py) and [gauge.log](gauge.log) add a 256-case parity enumeration, 8 static-link checks and neutron and Hall charge arithmetic. These checks follow the primary locks.
