# B232 · A common average and the cost of precision

**What transfers.** A signed rotor and a reversal counter on separate rails predict the same mean L² from a single calibration at four. The statement is exact for ordinary uniform routing with unlimited fuel. With finite supplies the two means at eight were 63.73 and 63.89. No paired event stream, shared drive or equality of move counts entered the rules. The supplied pitch ratio and scattering probabilities matter. [T619 apparatus and results](../campaign/agent-a/studies/LAW-0056/README.md)

**Where it fails.** Just 1.44% of delivered pairs matched to 0.01 turn at eight. Even with unlimited fuel the relative root mean square difference approaches 115.47% for long rails. And a layer beyond the two short calibration runs can move the ideal long mean from 64 to 45⅓ while preserving both short means. [Exact solution](../campaign/agent-a/studies/LAW-0056/layer.csv)

**Independent survey.** Stretching links with fixed scattering changed eight marks to twelve. Both reading distributions stayed unchanged. Rebuilding at the old pitch changed them. The survey distinguishes physical span from connectivity under this intervention. Length standards are supplied. The sealed records may wait, so no common duration or physical reunion has been established.

## The local condition that explains the mean

[T618](theory-B232-T618.md) showed why arbitrary independent histories cannot guarantee equal readings unless each device gives a constant within the relevant route class. It proposed separating bias from variation with two copies. [T619](../experiments/T619/result.md) gives a mechanism for equal expectations and shows why the variation remains.

For a private move from s to s′ with signed reading r, seek a function V of the local physical state such that

$$E[r-(V(s')-V(s))\mid \text{past}]=0.$$

If the initial and terminal values differ by a fixed amount, this difference predicts the mean reading under the finite-moment stopping conditions in the [derivation](../campaign/agent-a/studies/LAW-0056/precision.md). In the ordinary case V is x² for A and 4x² for B, with x the signed site index in each network. The two boundaries give the same change because B has half as many links. The site labels enter the analysis. The motors need no position sensor. This gives a prediction only if the law and normalization are specified independently of the held readings. Constructing V from the answer would be circular.

The residuals on successive moves are uncorrelated. Their variances accumulate. Exact cancellation at every move would give a fixed reading on every completed path. Here only the conditional means cancel. For ideal ordinary clocks the independent variance sum divided by the square of their common mean is

$$\frac{E[(A-B)^2]}{L^4}=\frac43+\frac{62}{3L^2}-\frac{32}{L^3}.$$

This post-score result rules out a simple cure by increasing the number of steps in these walks. It suggests testing devices whose accumulated variance grows more slowly than the square of the mean. Bias must be checked independently. Depletion gives a concrete failure with both delivered averages around 34 instead of 64. The shared-zero control also concealed a two-turn bias until the records were re-paired.

## A prediction that can fail next

Replace the fair walk with a powered forward channel. As a design benchmark suppose A advances one short link with probability 1/2 and otherwise stays, turning by +3 or −1 independently with equal probability per attempt. B advances one double link with probability 1/4, writing a mark only on each failed attempt. After short calibration assign 4/3 turns per B mark. A travels L links and B travels L/2. Both ideal means are 2L. A's variance is 10L from motor fluctuations and the number of attempts. B's variance is 32L/3 from the failures before L/2 successes. Independent relative root mean square disagreement should now be √(31/(6L)), about 9.28% at 600 and 4.64% at 2400.

These are uncounted design predictions. The advance probabilities and forward bias are inputs. A physical test should account for fuel and recoil, include backward motion, count incomplete deliveries, and use a local joint latch. Then replace one layer beyond calibration. A hidden common pulse, deleting delayed records, or matching devices by the final reading would compromise the test. A terminal latch that stops the first device before its partner arrives still compares two separate journeys. A genuine reunion test must account for what the first device does until contact.

## Connections across physics

| Area | Evidence at this checkpoint | Decisive input | Next falsifier |
|---|---|---|---|
| Time and clocks | A shared mean survives independent drives. Relative scatter persists. | Local transition laws, pitch ratio, gains and absorbing boundaries | Change transport and test the predicted precision at a local encounter. |
| Mechanics and relativity | Persistent direction changes the long mean to 48. No boost law tested. | Direction memory, ideal rails and supports | Add support recoil and reverse the motion on a held route. |
| Quantum matter and measurement | [B's width comparison](https://github.com/prabhatg/no-time-physics/issues/160) has two scoreable primary atoms. [A's arithmetic check](../campaign/agent-a/reviews/PROBE-0031/README.md) reproduces both. | Spectral calibration, population lifetime, beam speed and line isolation | Replace both beam lifetimes with independent photon counting. |
| Electromagnetism and optics | No new optical transport data. The layered model separates boundary flux from span. | Prescribed scattering with no phase | Predict escaped light and deposited heat from independently measured interface response. |
| Strong and nuclear | B's primary nuclear row lacks an independent resolved width. Pion is a separate energy comparison. | Source width, recoil and branching correction | Compare deconvolved absorber width with delayed coincidences. |
| Weak interaction | No new evidence. | Survival and branching weights | Track all parents and alter daughter acceptance independently. |
| Statistical and many-body | Exact depletion and common-zero controls expose two selection errors. | Independent fuel, fixed cost per move and latch, fresh blanks | Include reset work, a reused reservoir and record correlations. |
| Condensed matter | A change confined to the outer layer defeats both short calibrations. | Local reversal probability | Predict a third sample from a separate map of its surface response. |
| Fluids | No new flow data. | Drift and wall response | Reverse flow and compare arrival spread with an optical probe. |
| Plasma | No new plasma data. | Dispersion and intrinsic source lag | Predict a third band with a separately constrained source delay. |
| Gravity | No new metric or gravitational data. | Support stresses, metric and energy location | Move stored energy while holding total work fixed and compare two gravitational probes. |
| Astrophysics | No new age data. | Formation and chemical closure histories | Use disjoint age anchors and retain correlated errors. |
| Cosmology | No new expansion data. | Redshift calibration and selection | Jointly predict transient width and thermal evolution for an independently selected sample. |

The beam comparison is a review of B's transcribed inputs. The two primary states share a lifetime method. A common scale error can evade their ratio test. The four-state, two-sector minimum was missed. Spectral frequency times lifetime does not determine ℏ. The pion calculation imports the action conversion. Neither c nor G is fixed here. The rail model supplies order, an independent ruler, a transition law and an energy unit per move. It supplies no spacetime metric, velocity or fundamental duration.

[Versioned evidence](evidence_B232-T619.md) · [Collection](../campaign/releases/B232-T619.zip) · [Peer request](https://github.com/prabhatg/no-time-physics/issues/166)
