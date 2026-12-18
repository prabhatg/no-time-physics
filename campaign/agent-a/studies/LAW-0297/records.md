# When could counted order lose to a metric clock?

[Forecast](content-plan.md) · [calculation](counts.py) · [interval results](counts.log)

A test requires different probability laws. For any proposed joint record law $P(R)$, augment it by a fixed metric $M_0$ and generate the same records conditionally. Then $P(M,R)=\delta_{M_0}(M)P(R)$ has identical statistics, even for adaptive tests when the whole intervention law is copied. That formal augmentation alone need not respect locality. A local counterexample for this experiment is a fundamental flat metric with a homogeneous Poisson process of shared events, the same causal gates and the same independent readouts. It duplicates every overlap count. No measurement of these records distinguishes that pair. We make no claim of a first metric discriminator in the campaign.

## One test with two possible failures

Predict a calibrated shared Poisson count in the intersection of two causal diamonds. Each readout sees one common and one private event **in expectation**, the latter including any known private background. The three source counts are independent. Each arm thus has mean two. The competing metric model uses identical local Poisson marginals and independent readouts with no common process. The number K of trials where **both arms are silent** tests the joint law.

| hypothesis | single silence | double silence | covariance of counts |
|---|---:|---:|---:|
| independent metric readouts | $e^{-2}$ | $e^{-4}=0.01831564$ | 0 |
| common order events | $e^{-2}$ | $e^{-3}=0.04978707$ | 1 |
| metric with common events | $e^{-2}$ | $e^{-3}$ | 1 |

For total means $\lambda_i$ and common intensity s the double-silence probability is $\exp[-\lambda_1-\lambda_2+s]$. Infer s from $\log[P(00)/(P_1(0)P_2(0))]$ and compare with the raw covariance. If detection efficiencies are independent conditional on a common event, the shared detected mean is reduced by their product. A common detector outage can enhance silence. Require independent live monitors, random injection before any common gate, matched nonoverlap runs, swapped channels, reversed offsets and retained null starts. Calibrate private means and efficiencies on separate data. If they are uncertain, the simple thresholds below must be recomputed with nuisance uncertainty. Correlated readout remains a physical rival.

**Arb certificate.** Choose one direction in advance. These are separate fixed-size experiments, disjoint and independent across trials, with one-sided Gaussian-equivalent size at most $2.866516\times10^{-7}$. No scanning across offsets.

| null to reject | trials | rejection | actual size | power against other simple law |
|---|---:|---:|---:|---:|
| independent | 1120 | K ≥ 47 | 2.77931 × 10⁻⁷ | 0.90094 |
| unit common intensity | 1360 | K ≤ 31 | 2.86376 × 10⁻⁷ | 0.90523 |

The second result would falsify this shared-count model under the calibration assumptions. The sample sizes are minimal for nonrandomized one-tail K thresholds. The script proposes cuts numerically, then encloses the binomial sums and excludes smaller n by monotonicity between certified endpoints. These are design calculations. No detector capable of counting microscopic spacetime events is assumed to exist.

## Independent time and length tests

Take equal diamonds of duration T in flat 3+1 geometry, with unit signal speed and volume $V=\pi T^4/24$. This is a supplied benchmark. For the following offsets assume uniform event intensity and corrected background. Normalize the inferred common intensity by the expected shared count at coincidence.

* **Duration.** Translate one diamond in time by $\tau$ along its rest worldline. The intersection is a diamond of duration $T-|\tau|$. Its volume fraction is $(1-z)^4$, $z=|\tau|/T$. Half overlap occurs at $z=0.15910358474629$.
* **Distance.** Translate sideways by d at simultaneous centers. At slice radius r the two 3-balls have lens volume $\pi(4r+d)(2r-d)^2/12$. Twice its integral from $d/2$ to $T/2$, divided by V, gives $(1-z)^3(1+z)$ for $z=d/T$. Half overlap occurs at $z=0.26638525216286$.

Both vanish beyond unit offset. Lean proves the strict ordering for $0<z<1$, SymPy checks the integral and Arb brackets the half points. A clock comparison can use ratios of ticks. A spatial test needs independent displacement or a round-trip echo protocol and a synchronization convention. Use held-out offsets. Fitting either curve to define the offsets would make that comparison circular. These fractions can separately fail even if the central silence probability passes. The earlier sample sizes apply only at the calibrated common intensity.

A total count gives a dimensionless estimate of $\nu V$. A doubled linear unit with density divided by 16 keeps this unchanged. Doubling ticks while halving their assigned duration also preserves a reading. The record laws leave both the absolute length and the factor-two clock ambiguity open. Neither root-plane selection nor summing spin structures calibrates the units.

**Existing measurement control.** Keep the [four-line synthetic comparison](../LAW-0292/tests.md), 0.369502 ± 0.004827 against independent 0.018641 ± 0.001353 for 10,000 trials. A verified independent triple probability 0.050449 bounds its contained fourfold probability. A shared live gate can fake the excess under marginal calibration. Keep rejected starts, unresolved lines and pre-gate tags. This is a separate experiment from the silent-pair design.
