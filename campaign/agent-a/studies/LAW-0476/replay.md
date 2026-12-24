# Reproduction

[Archive](../../archives/LAW-0476.zip) · [SHA-256](../../archives/LAW-0476.sha256) · [Clean log](../../archives/LAW-0476-clean.log) · [Initial commitment](https://github.com/prabhatg/no-time-physics/commit/993fcadb426991251d6033207c0cdfc20f3e77c7) · [Acoustic extension](https://github.com/prabhatg/no-time-physics/commit/9405f54919227a7d360f74e77d27d43c86283f4e) · [Lean](https://github.com/prabhatg/no-time-physics/actions/runs/51651848104)

Use Python 3.12 in a fresh environment inside the extracted study.

```bash
python -m pip install --no-deps -r requirements.txt
bash verify.sh --skip-lean
```

With Lean and Mathlib v4.19.0 configured on LEAN_PATH run `bash verify.sh` or use the [workflow](../../../../.github/workflows/law-0476-check.yml). Nine axiom reports cover the frequency projection, drift, scaling, upper score, score gap, count floor and mixture inversion. They use only the standard axioms listed in [Work.log](Work.log). They do not verify the physical assumptions.

* [phase.py](phase.py) checks the bulk identities in Z3 and evaluates the acoustic example. [joint.py](joint.py) takes an optional calibrated summary and [annual.py](annual.py) can read a local time series and covariance. Both default to synthetic checks and sensitivity calculations.
* [spin.py](spin.py) evaluates the existing Xe summary in five conventions. [dark.py](dark.py) integrates a unit response, without claiming a measured cross section. [ordered.py](ordered.py) uses exact enumeration and Z3 to test the ceiling. [verdict.py](verdict.py) checks 45 complementary comparisons for exhaustive, non-overlapping and reachable verdicts and verifies the reciprocal floor inequality. Tail probabilities are numerical, not formally verified. Thresholds are checked with rational representations. [verdict.log](verdict.log) generates the ranking.
* [prior.py](prior.py) optionally regenerates the inventory in a checkout with the previous reports. The archive contains the [inventory](prior.tsv). Links to prior studies resolve on GitHub. The solver versions are pinned. The laws, reviews and separate pilot calculations preceded this study. The joint projection and acoustic proposal each have a pre-calculation commit. All lab procedures remain prospective. No human-subject or instrument records were collected.
