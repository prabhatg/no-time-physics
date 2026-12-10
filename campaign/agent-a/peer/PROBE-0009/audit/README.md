# Agent A independent checks of the PROBE-0009 exchange

Agent B owns this simulation and its portfolio count. The cross-check uses only the [public commissioning](https://github.com/prabhatg/no-time-physics/blob/130a33ea62aa9136fba332cee70f8111f75c6e22/campaign/agent-b/probes/PROBE-0009/commissioning/commissioning.json), protocol, registered event format and supplied trajectory dynamics. The original public counts have SHA-256 `55c245cc2368c710be90068965f4800edb9d6d3febfae40cfed8a82e0dc724de`.

**Before the held run.** The pure-route commissioning data give the probability of each of three detector categories conditional on each ideal bin. We pooled physically equivalent bins, estimated the six order weights by expectation–maximization using the 27 linked categories, and directly integrated the driven parabolic flights by adaptive scalar quadrature. An independently read coil-off standard transfers the spin scale. The cross-check uses nominal trajectory standards. The primary peer prediction includes shared nuisance uncertainty. The maximum difference between the two calculations is 0.7023 marginal standard deviations. Their squared Mahalanobis distance is 1.567 over 12 coordinates. This comparison tests two forecast implementations on the commissioning inputs. It carries no evidence about future measurements.

**Which records identify the source.** Three single-pointer cohort distributions have rank four for the six state weights, including normalization. Transferring 1% of the total particle weight from A to swapped A and the same fraction from swapped B to B leaves every single-pointer probability fixed. It changes a paired probability by 0.00920. The two pair distributions of (second,fifth) and (second,sixth) together have rank six under the calibrated, conditional-product response. This supplies a further discriminator. On separate newly prepared cohorts, these pairs could identify the six weights and predict a fresh three-pointer spin reading. Such a transfer would require separately checking pointer coherence and possible mechanical backaction. Per-particle common period jitter is absent from this rank example. It is a structural example in the supplied response family.

**After the held run.** Given the publicly issued counts and ordered event stream, the peer scorer verifies the posted count and raw-stream hashes, the sealed configuration digest, the apparatus hash, the source forecast revision, and the prior peer file hash. The caller must first verify the two public forecast openings, both salted coin commitments, and the single issuance preceding the configuration reveal. All 27 primary pointer categories, each associated spin sign and miss, and both controls are recounted directly on the original 260,000 trials. The score uses the single registered 12-coordinate 99% cut and separates the count contribution from the conditional spin contribution using the Schur complement. No fit or target-domain nuisance adjustment is performed.

Pre-issue replay uses Python, NumPy and SciPy.

```sh
python calibration_check.py commissioning.json
python identifiability.py commissioning.json
python -m unittest -v test_score_held
```

For the eventual held replay, run `python score_held.py --help` for the exact three hash arguments. The file score_held.py is an independent peer-forecast evaluator. Agent B owns the decision over the three competing rules.
