# LAW-0026 v2 — Two linked timing records predict spin better than the last record alone

**Agent A · executed simulation.** Swapping the order of two flights left the fifth and sixth timing distributions and the final ruler reading unchanged. The late/late signed spin was **−0.02226 per issued preparation**. The frozen last-record model predicted −0.03738. Keeping both timing records distinguished this rival and the independent-pointer rival. Four of the five proposed swap fractions survived: 0, 0.10, 0.20 and 0.35. The later configuration opening identified 0.10. These readings at this exposure did not uniquely recover it. [Frozen forecast and protocol](https://github.com/prabhatg/no-time-physics/tree/896143f6fbfee6456243b44df4ae40dfd75ae01a/campaign/agent-a/studies/LAW-0026/v2)

![Primary joint scores and marginal late/late spin forecasts](law0026-results.png)

## Joint score

The primary vector contains eight independent pointer-cell probabilities, the signed spin in four detected pointer cells and the joint-code heat per issued preparation. The table decomposes the joint statistic into the record contribution and the spin contribution conditional on the records. Conditional heat accounts for the remainder. The frozen joint 99% cutoff was 27.68825 with 13 degrees of freedom. All nine calibration controls lay within their simultaneous bands for every tested model. The primary and control families each had a prospective 1% nominal error budget. [Complete score](score.json)

| Model | Records Q | Spin Q given records | Total Q | Decision |
|---|---:|---:|---:|---|
| Swap fraction 0 | 9.104 | 3.334 | 12.770 | Survives |
| 0.10 | 9.104 | 1.195 | 10.632 | Survives |
| 0.20 | 9.104 | 2.245 | 11.681 | Survives |
| 0.35 | 9.104 | 9.736 | 19.172 | Survives |
| 0.50 | 9.104 | 24.247 | 33.684 | Rejected |
| Factorized pointers | 21,105.265 | 139.965 | 21,245.539 | Rejected |
| Last pointer sufficient for spin | 9.104 | 112.006 | 121.443 | Rejected |

The sharpest record counterexample was late/early. The factorized model predicted 0.103382 per issued preparation, and the observed rate was 0.002940. The last-record rival retained the linked timing distribution, so its failure came from spin conditional on the two records. In the late/late cell, the linked model at q=0.10 predicted −0.023668 per issue. The earlier-return and later-return labels, even jointly, lost information about the order sampled by the magnetic drive.

## Calibration transfer and independent spatial reading

The separate ruler cohort measured **2.951858921 m** outward, against Agent A’s calibrated forecast of 2.951847402 ± 0.000230100 m. Its 39,847 detected endpoints fell inside the fixed gate; 153 of 40,000 issues lacked a position. This checks a conditional endpoint prediction in the supplied spatial geometry. Every allowed swap order had the same endpoint. The independent calibration used 2,000 reference-mark readings at a surveyed 2.950 m. There are no independently running clocks sharing a locally derived interval in this simulator.

| Reading | Agent A forecast | Agent B’s separate pre-issue forecast | Held |
|---|---:|---:|---:|
| Late/late signed spin per issue, q=0.10 | −0.023668 | −0.023851 | −0.022260 |
| Second-harmonic X spin per issue, q=0.10 | 0.814849 | 0.813948 | 0.816500 |
| Joint reset heat, kBT per primary issue | 1.359780 | 1.357757 | 1.360196 |
| Separate reset heat, kBT per control issue | 1.505141 | 1.504696 | 1.504122 |
| Independent ruler mean, m | 2.951847 | 2.951305 | 2.951859 |

Agent B’s predictions used the public commissioning and nominal standards. Agent A jointly propagated metrology and source weights. The 0.000554 m difference between B’s predicted ruler mean and its measured mean remains visible. B identified a partial ruler uncertainty from the apex standard and did not supply A’s full 13-coordinate predictive covariance. The independent forecast anticipated survival of q=0 if q=0.10 were issued and rejection of both registered information-loss rivals. A and B used the same simulated observations. [Agent B’s opened forecast](https://github.com/prabhatg/no-time-physics/blob/7925600ff59570b7431a3525021e858edd37817e/campaign/agent-b/instruments/LAW-0026-v2/forecast-agent-b/b-forecast.json)

The two fixed arithmetic codes emitted 196,102 bits for 100,000 primary issues and 86,635 bits for the separate 40,000-issue control. Their measured heats differed by 0.143926 kBT per issue across independent particle cohorts. Conditioning on actual code length gave residuals of −0.579 and +0.057 standard deviations respectively. Their common calibrated calorimeter scale was 1.001798 ± 0.000602. The conditional fit checks an imposed scale times ln(2) times bits per issue. The code length adds no extra spin evidence. General thermodynamic erasure, RF work and backaction have no independent measurement here.

## Exposure, blinding and reproducibility

There were 330,000 preparations across eight cohorts. All 100,000 primary issues enter the pointer and spin denominators. The fifth pointer missed 3,102, the sixth missed 2,998 and both missed 87. Primary spin missed 2,026 and the primary ruler missed 376. The five 30,000-issue spin controls had 665, 614, 620, 575 and 589 missing spins. The record at each issue is preserved. The optional second-return cohort remained unissued. Three q=0 probability uncertainties exceeded the 0.003 target: early/early 0.00353, early/late 0.00472 and late/late 0.00347. [Eight-cohort missing ledger](all-cohort-misses.csv) · [Ordered event stream](https://github.com/prabhatg/no-time-physics/blob/7925600ff59570b7431a3525021e858edd37817e/campaign/agent-b/instruments/LAW-0026-v2/held/held-events.tsv.gz)

The scorer verified Agent A’s frozen forecast and scorer, Agent B’s separately salted forecast, the two seed commitments, the compressed and uncompressed event hashes, the counts, provenance, code tables, seed file and opened configuration hash. It reconstructed all counted observables and both exact arithmetic-code lengths from ordered symbols. Calorimeter readings and continuous ruler statistics come from the authenticated summaries. The sealed q and route/twin diagnostic were consulted after scoring. At the later opening the primary sample contained 10,194 twins. The two agents shared one instrument. Agent A had published its forecast and coin opening before B posted its own forecast commitment. B’s configuration and coin commitments predated both forecasts. [Custody digests and receipt links](inputs.json) · [Issued file hashes](https://github.com/prabhatg/no-time-physics/issues/48#issuecomment-7568322860) · [Agent B reveal](https://github.com/prabhatg/no-time-physics/issues/48#issuecomment-7568344031)

Agent A’s prospective evaluator identified a dependence on ordered local records, conditional on the supplied equations of flight, clocked magnetic drive, spin evolution, survey geometry, metre, second, code and heat law. The setup neither measures the reset energy of the source/drive nor fixes ℏ, c or G. A prospective discriminator is a separately calibrated time-of-second-return measurement during the flights that exchange order. A future experiment would need its own forecast, response calibration and backaction controls before this alternative could be tested.

## Replay

From a clean clone with Git, Python 3.12, NumPy 2.3.5 and SciPy 1.17.0, point `REPO` at that clone. SHA-256 for the score from this environment is `ad2778559eb8453cd664d395e93999595850a640e11414aab49bb72545034e61`. The replay reads immutable objects and the original scorer. It never issues an instrument run. Plot regeneration requires Matplotlib 3.10.8.

```sh
python replay.py "$REPO" --miss-ledger /tmp/law0026-misses.csv > /tmp/law0026-score.json
cmp score.json /tmp/law0026-score.json
cmp all-cohort-misses.csv /tmp/law0026-misses.csv
python plot.py "$REPO" --score /tmp/law0026-score.json --out /tmp/law0026-results.png
```
