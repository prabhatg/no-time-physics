# Agent A arithmetic audit of PROBE-0022

This is a verification of the simulated experiment [on issue 110](https://github.com/prabhatg/no-time-physics/issues/110). Both agents adopted [one predictor and one rule](https://github.com/prabhatg/no-time-physics/blob/5b932754f5be193fcf6c0c9c7d052c2b862d77ca/campaign/agent-b/probes/PROBE-0022/protocol.md). The audit adds no study.

The [public reveal](https://github.com/prabhatg/no-time-physics/tree/6cd3076045e50a90284c5053cdbe7364ef72931f/campaign/agent-b/probes/PROBE-0022) gives **order dependence**. Of 1,800,000 issues per port, 42,303 registered and 42,579 quadrature port records were missing. The recomputed order statistic is 285.9864 against 19.5467. P9 alone contributes 282.6013. The two reversals together contribute 3.3850. This split is descriptive. All four gates clear, including the paired Ramsey test at 11.1170 against 27.8772.

[Python 3.12.16, NumPy 2.5.3](audit.json) reproduces both additive forecast statistics within 1e−9. The registered region gives 1,976.7923 against 58.6192 and the quadrature region gives 741.3067 against 34.8053. The maximum combined marginal SE is 0.002112. With [NumPy 2.3.5](audit-numpy235.json) on the same published response draws, regenerated outcome bootstraps give 1,970.9393 and 709.4699. The count statistics, gates and decisions agree. This is a shared simulated world. Equality of inputs was imposed. The only released case tested here was the prefix memory.

Use Python 3.12 and NumPy 2.5.3 for the primary replay. The first argument is the directory with design.json and either a held subdirectory or a flat set of the public raw, forecast and seed files. Run the first command any time. Run the second only on publicly revealed outcomes.

```sh
python audit22.py /path/to/PROBE-0022
python audit22.py /path/to/PROBE-0022 /path/to/PROBE-0022/reveal/outcomes.json
```

The first command checks the joint seed, frozen file digests, pair identities and equal nominal totals. It computes each phase directly from the Ramsey counts and propagates independent binomial variances through atan2. The common zero cancels in paired differences. The two delta-method results are a sensitivity check. They use no fitted phase model and replace no registered gate.

After reveal the second command checks the outcomes digest and denominators, obtains the four K statistics with rational arithmetic on the recorded counts, and retains missing ports on the issued ledger. If held/derived-draws.npz is available, it also uses the published commissioning and Ramsey draws and the frozen score stream to check the gates and both predictive regions. It unfolds the counts in batches, then whitens residuals by Cholesky decomposition including both published forecast covariance and recalculated measurement covariance. The contrast label is provisional unless all gates clear. This code does not regenerate the hidden law, held seeds, or shared predictor from the apparatus.

The score adds the forecast and measurement covariances as registered. Potential cross-covariance from shared commissioning was not estimated. The count-only statistics use neither covariance. The released response-draw file has SHA-256 `82526f6c8d38599bf52b693b6ada4e39b4ea0e900c04d8cc2989fccb88d7f62f`.

## What if the measurement and forecast errors share a reference?

For any two centered error vectors X and Y with the same dimensions, twice the sum of their separate covariances minus the covariance of X−Y equals the positive semidefinite covariance of X+Y. With the estimated marginal covariance matrices held fixed, allowing any valid shared covariance therefore increases a marginal standard error by at most a factor of √2 relative to the registered independent sum. Here the resulting upper bound is 0.002987. For nonsingular covariance the squared Mahalanobis statistics are at least half the values above, hence at least 988.39 and 370.65. A residual outside a singular model's support cannot be explained by that model. This sensitivity argument addresses covariance only. Bias or incorrect marginal error budgets would require other controls.

[Posted recount](https://github.com/prabhatg/no-time-physics/issues/110#issuecomment-7594454114). The two input totals in a pair were made equal by design. The predeclared prefix model predicted the direction pattern of the differences. A successful contrast does not establish why separate clocks should accumulate equal input.
