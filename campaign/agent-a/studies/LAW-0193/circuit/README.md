# A signed prediction after receiver calibration

**Certified for a supplied Gaussian preparation.** The old four circuits distinguish two changes together, the smeared inverse and a different state. No empirical record or identification with minimal electric transport is claimed.

[Design](plan.md) · [Full matrices](predict.py) · [Independent recurrence](check.py) · [Intervals](check.log) · [Receiver algebra](calibrate.py)

Use the same 1024-event order, ε=.03, G=B⁻¹ and K=i(G−G†) as the [order test](../order/README.md). Prepare W=(I+K/2)²/2 and V=(I−K/2)²/2. Both are positive with W−V=K. This polynomial floor changes the occupation on the kernel. The [phase test](../response/README.md) explores another smoothing. Neither is selected by B.

Take two independent flavors and O=(φ₁†φ₂+φ₂†φ₁)/√2. Wick gives Fᵢⱼ=Wᵢⱼ conjugate(Vᵢⱼ), a positive Gram matrix of tensor products. For a pulse −jO the transfer from earlier i to later j is Rᵢⱼ=2 Im Fᵢⱼ. The noise S=Re F satisfies Sᵢᵢ Sⱼⱼ≥Sᵢⱼ²+Rᵢⱼ²/4. Every local variance on these four ports exceeds 1/4. The difference-history term i A₋ᵀ d S dᵀ A₋/2 accompanies the mixed term A₋ᵀd Rᵀ cᵀ A₊, restricting S to the outputs. Here c,d are the signed source and receiver circuit columns from [LAW-0192](../../LAW-0192/state/README.md). Each incidence vanishes. A positive covariance does not imply backreaction or a propagating photon.

| Background | R₁₁R₂₂/(R₁₂R₂₁) | LAW-0192 interval |
|---:|---:|---:|
| 0 | (2.4891,2.4892) | [−5.36,−5.26] |
| 1.3 | (2.5063,2.5064) | [−5.75,−5.63] |

The proposal uses a dense numerical inversion. A separate checker constructs the order and phases from seven-place integers, sums saturated paths recursively and solves four rows and columns by substitution with 160-bit outward complex balls. The rational intervals follow from strict comparisons.

Use rounded predictions as synthetic injections. Measure the baseline and two independent unit injections per background. Subtract the baseline and invert their two-column matrix. If nonsingular and unchanged on remote trials, the fourth transfer equals the ratio times the two off-diagonals divided by the first diagonal, even with unknown per-source gains. Z3 checks the inverse. This is an algebraic holdout with the theoretical ratio already computed from all four entries. Errors of .1% per demixed reading fail to guarantee separation. The revised tolerance of .08% passes. It requires noise averaging, drift checks, dark trials and accounting of losses. No trial count is inferred. A setting-dependent mixer after calibration defeats the test.
