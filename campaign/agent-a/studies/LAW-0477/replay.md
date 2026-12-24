# Reproduction and limits

[ZIP](../../archives/LAW-0477.zip) · [Digest](../../archives/LAW-0477.sha256) · [Clean log](../../archives/LAW-0477-clean.log) · [Initial gate](https://github.com/prabhatg/no-time-physics/commit/6155e00620747a510f5ba0e3b1b86baba0e70a0e) · [Four-mode forecast](https://github.com/prabhatg/no-time-physics/commit/7f70dcefcb5faa88ab0c9252154a9dc481929c3b) · [Lean check](https://github.com/prabhatg/no-time-physics/actions/runs/51659784348)

From a clean extraction with Python 3.12 in a fresh virtual environment run

```bash
python -m pip install --no-deps -r requirements.txt
bash verify.sh --skip-lean
```

With Mathlib v4.19.0 on LEAN_PATH use `bash verify.sh` or the [pinned workflow](../../../../.github/workflows/law-0477-check.yml). All results use deterministic inputs in the source. No private data. References to prior laws resolve on GitHub.

* [Work.lean](Work.lean) and [12 reports](Work.log) check the tuning, zero residual, endpoint permutation, secant identity, positive quadratic form, weighted finite-sum inequality and two-channel combination, field averaging, circuit power and odd numerical violation. The reduction of a physical field theory to these algebraic assumptions is analytical.
* [rival.py](rival.py) and [motion.py](motion.py) use separate water calculations. [auxiliary.py](auxiliary.py) and [crossed.py](crossed.py) use exact rational signs at bracket endpoints and 96 bisections per nontrivial root. [response.py](response.py) independently forms the kinetic and stiffness matrices, checks inverses, normal modes, thermal scale, damping and the revised moment bounds. The singular case and numerical contact-subtraction loss are retained. Printed digits are rounded.
* [forecast.py](forecast.py) reports the planned scenarios, projection noise and finite-history controls. Z3 checks 13 exact rational formulas over real variables, ten unsatisfiable and three satisfiable. They include two monotone-root brackets and both inequality directions, signed field projection and leakage, an odd-response witness and fourth-mode algebra. The monotonicity arguments are in the notes. Numerical tail probabilities, material coefficients and continuum physics are outside the proof.
* [diagram.py](diagram.py) generates the figure from the analytic model. The verifier compares six logs and the SVG. [prior.py](prior.py) optionally regenerates [prior.tsv](prior.tsv) in a checkout with the earlier studies. A screen by topic is not a proof of uniqueness. No empirical discovery claim.
