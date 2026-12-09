# Independent matrix check of the first-exchange clock

From this supplement directory in the repository, run

```sh
python3 check.py ../../experiments/T459
```

Alternatively pass the root of a clean extraction of the original T459 ZIP. The recorded replay used Python 3.12.16 and NumPy 2.3.5. The script reads the original calibration, phase case definitions and independent spectroscopy standard. It constructs a transient row generator and solves two linear systems for the status/mark signals and the complex phase. It imports neither archived forecaster nor time-domain evaluator. The original numerical tables are used only for the final comparisons. Every input SHA-256 is in the receipt. [Original T459 ZIP](../../project/T459_experiment.zip) · [Phase-rate derivation](../../docs/B158-B177-phase-rate.md)

A fresh extraction reproduced all 70 paired forecast rows. The maximum absolute discrepancy was 4.45 × 10⁻¹⁶ or less for each model and 1.15 × 10⁻¹³ for the candidate against the archived time-domain readings. Tiny variation in the last digits is permissible across numerical libraries. The script checks the probability normalization, numerical tolerance, and complete row keys. This post-score calculation introduces no experimental setting. [Executable](check.py) · [Replay and input hashes](replay.json)
