# Can conserved local exchanges supply a volume standard?

A pair of crossing packet streams can predict how many ticks a traveling clock accumulates relative to a clock at home. The prediction survived a near doubling of unrelated activity along the traveler's route. It failed when we reduced the probability of the measured reaction or redistributed its incoming packets, even though both interventions conserved charge and energy. The simulated reference therefore requires a physical preparation with stable flux and reaction statistics.

## What counts as an event?

Two oppositely directed packets meet. Each carries a binary charge. A local rule swaps the charges on a fair coin flip. A detector registers one exchange only when a unit of charge moves from one packet to the other. At half filling, two well-mixed packets have different charges about half the time. Combined with the coin flip, that makes about one transfer per four encounters. The sixteen-layer preparation used in the main test gave 0.251 transfers per encounter. A second charge can undergo its own exchanges along part of the route. The primary detector reads only the first charge.

If a causal diamond spans 30 packet paths from one direction and 40 from the other, it contains 1,200 possible encounters and roughly 300 transfers in the mixed medium. With steady incoming flux, the mean transfer count tracks the diamond's area in one space and one time dimension. The square root of this count estimates the interval length up to a common calibration factor. The predictor sums these lengths along the traveler and home paths and takes their ratio. It uses 24 and 48 subdivisions to reduce turning-path error. Each reaction depends only on the states of the two incoming packets. The readout receives interval counts and uses no elapsed-time variable.

## What the two clocks registered

We flew a finite-thickness charged-layer oscillator with packet-driven acceleration, a coast near +0.8c, a reversal, and a return coast near −0.8c. We read the vibration cycles and transverse light echoes at the same reunion, interpolating the fractional last cycle. The predictions were frozen before enabling either readout for those runs. A passing prediction had to fall within 1% of **both** independently recorded ratios. Sixteen random realizations of the reference medium shared each simulated flight.

| Reference preparation | Flights × realizations | Within 1% of both | Worst error against either |
|---|---:|---:|---:|
| One charge, nominal flux, original 0.8c series | 12 × 16 | 166/192 | 2.129% |
| One charge, twice that flux, same flights | 12 × 16 | 189/192 | 1.041% |
| One charge, one-step preparation, fresh 0.8c series | 8 × 16 | 106/128 | 1.785% |
| Four charges, same fresh flights and packet paths | 8 × 16 | 128/128 | 0.969% |
| Eight charges, same fresh flights and packet paths | 8 × 16 | 128/128 | 0.940% |
| Eight charges, fresh 0.9c series | 2 × 16 | 32/32 | 0.621% |

The follow-up protocol used the original nominal flux and added independently conserved charges to each packet. Each actual transfer of a different species counted separately. More internal degrees of freedom improved precision without increasing the number of packet paths. With eight charges on the fresh 0.8c series, the mean predicted traveler/home ratio was 0.69910. The material clock gave 0.70098 and the light clock gave 0.70086. These ratios cover the whole trip, including the slower portions of acceleration and reversal.

On the first fresh gentler-turn flight, the first eight-charge prediction was 0.70463. At reunion the traveler had completed 801.16 vibration cycles to the home clock’s 1,136.54, giving 0.70491. The optical readings were 1,882.60 to 2,671.22 echoes, giving 0.70477. Fractions are interpolated phases at the meeting event.

The remaining bias has a physical signature. The one-step preparation sends the two members of each prepared pair away with opposite charges. When they happen to meet again, an open exchange gate transfers a charge with certainty. This happened more frequently in the home intervals. Tracking packet ancestry on a subset shifted the ratio calculated from expected counts downward by 0.21% on average. No ancestry information was supplied to the clock predictor.

## Which changes defeat the reference?

| Intervention in the original 0.8c series | Outcome |
|---|---|
| Enable independent spectator exchanges along the traveler's route | All primary interval counts matched their quiet copies exactly on 96 paired records. Counting both species indiscriminately overpredicted the matter-clock ratio by 30.50% on average. |
| Halve the primary swap probability in the active corridor | Mean signed error −21.51%. Zero of 96 passed. |
| Redistribute the two incoming fluxes, preserving the complete inlet budgets | Mean signed error −7.75%. Zero of 96 passed. |
| Start with macroscopically clumped charge and apply the usual preparation | Zero of 96 passed. A fixed total charge did not guarantee local mixing over the available encounters. |

A separate area test calibrated one square and predicted seven other regions of different shapes, sizes and locations. Over 32 realizations, the largest absolute **mean** error for any of the seven was 0.47%. An individual estimate missed by as much as 6.39%. Every simulated charge ledger balanced as an integer. Splitting boundary deposits and interleaving zero-credit events left all 114,688 tested emission ports unchanged.

## What remains an input

The model assumes flat null propagation, statistically uniform flux per affine null length at the inlet, energy-degenerate charge states, a specified scattering law and transparent probes. The flight source, material dynamics, optical propagation and numerical solver use geometric structure. The collision rule itself needs only causal predecessors and local random choices. Reordering independent events gave the same counts. Hashes establish which predictions were frozen before scoring in this simulation. The experiment tests a conditional reconstruction of clock readings within the model.

The next physical question is whether finite local emitters that exchange energy and recoil can establish the reference flux themselves. A discriminating test would start them at different densities, use one calibration, and compare predictions across regions after the emitters have interacted. This targets the uniformity assumption exposed by the flux-redistribution control.

## Reproduce

The archive includes both frozen protocols, model derivations in `model.md`, all simulation sources, seeds, raw interval counts, prediction hashes, score tables and the figure. The included implementation runs on Linux x86-64 with POPCNT, a C++20-capable g++, Python 3 and NumPy. Figure generation also uses Matplotlib. For a verification using the supplied results, run from the extracted experiment directory:

```sh
OPENBLAS_NUM_THREADS=1 python verify.py
```

For a full regeneration, use a separate extracted copy and run:

```sh
export OPENBLAS_NUM_THREADS=1
python flights.py paths
python blind.py
python flights.py reveal
python volume.py
python analyze.py
python multi_paths.py
python multi_predict.py
python multi_score.py
python multi_analysis.py
python ancestry.py
python audit.py
python figure.py
python verify.py
```

Predictions and comparator registers are stored separately under `results/`. Floating-point results may vary slightly with compiler or numerical library versions. For background on causal order and the role of volume in causal-set theory, see [Sumati Surya, *The causal set approach to quantum gravity*](https://arxiv.org/abs/1903.11544).
