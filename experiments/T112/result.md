# T112 · A local carrier encounter starts the reunion measurement

The two-unit copper route passed the short-route forecast for both detectors. All 414 eligible clock readings passed across them. The three-unit ochre route retained a material transport state between units. The encounter detector’s four outcome probabilities each fell within the 0.01 limit, yet the forecast missed 175 of its 195 eligible clock readings. It missed 146 more on the independent detector. All eligible bins had positive forecast mass.

| Route and meter | Home | Bypass | Triggered blank | Timeout | Eligible clock readings failed | Worst clock error |
|---|---:|---:|---:|---:|---:|---:|
| Copper encounter | .209777 | .328170 | .447337 | .014716 | 0 / 207 | 3.42e−13 |
| Copper independent | .205266 | .307125 | .472893 | .014716 | 0 / 207 | 4.48e−13 |
| Ochre encounter | .206348 | .322796 | .440013 | .030843 | 175 / 195 | .480991 |
| Ochre independent | .179408 | .270797 | .518951 | .030843 | 146 / 195 | .577948 |

Each outcome is per original launch. The short-only estimate for the ochre encounter meter was .207443 home, .324512 bypass, .442352 blank, and .025692 timeout. The largest absolute error was .005151. For the independent meter the errors for home, bypass, blank and timeout were .019628, .024911, .039388 and .005151. Conditional clock errors include both quadratures.

| Pooled ochre encounter reading | Frozen complex forecast | Measured complex mean | Absolute error |
|---|---:|---:|---:|
| Two-level material A | .890272 + .442522i | .890848 + .441060i | .001572 |
| Exchange-dimer material B | −.505893 + .540615i | −.237506 + .391705i | .306930 |
| B-minus-A exchange | −.228939 + .745731i | −.054360 + .495462i | .305144 |

The observer can read the duration and Ramsey contrast of one unit, but that distribution is identical for persistent and independently reset material. Repeating the readout in isolation cannot determine which join was installed. Markov renewal is therefore an additional physical hypothesis. T114 changes the join directly. On the encounter apparatus the missed-return probabilities were .790223 for copper and .793652 for ochre. An independent bond-contact sweep on the same specimens measured six and seven reversible placements in G177.

The simulator supplies discrete kinetics, material-specific angular gaps and environmental frequency responses, an ideal local measurement and two wired terminals. It advances both stationary and traveling phases through the pointer wait. Exact ensemble weights avoid shot noise. Copper’s two independent numerical formulations agreed within 4.48e−13 on all eligible clocks. Physical calibration and rare-bin sampling uncertainties would be larger and are unmeasured here.

[Protocol](protocol.md) · [Frozen numerical predictions](forecast.csv.gz) · [Outcomes and complex numerators](measurements.csv.gz) · [Every bin](bins.csv.gz) · [Pooled scores](scores.csv) · [Figure](figure.svg) · [Replay](README.md)
