# T183 · Repairing a missed or reversed crossing

Infer both individual phases using the first reference reading, wrapped second oscillator and terminal spring displacement. Preserve the depleted-bank cases.

| Model | Within threshold | Maximum absolute error |
|---|---:|---:|
| dual_reference | 168 / 192 | 0.999194 |
| single_reference | 56 / 192 | 2.459194 |

## A case to inspect

For setting **L2.35-bank0.29-vent0.16-fault-1-delay0.2-try2** the rotor reading was **5.8824602**. The dual reference rule gave 4.8832662. The single reference rule gave 3.4232662. The common reference supply ran dry on 12 of 96 branch settings. Two failures on each depleted branch account for the 24 misses. In an example the references stopped at 6.5625 cycles and independent clocks continued to 7.93125. The second phase resolves count errors only while the references remain powered.

The [frozen protocol](protocol.md) specifies the units, supplied physics, cases and controls. Exact scores and declared tolerances are in [scores.csv](scores.csv).
