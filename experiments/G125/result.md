# G125 · Equal echo and clock gap on distinct materials

Three ten-site samples all returned the separate null pulse in 18 link steps and had edge gap 0.0707872. Their head second moments differed, at 0.302500, 0.062892 and 0.024894. A third local measurement resolved material differences hidden by the first two readings.

## What was tested

Compare two 2M-site open chains. Tune the overall hopping of material r to the same edge-pair gap as the reference r0=0.55, b0=1. A separate unit-speed null pulse crosses and returns. At the head measure the second spectral moment. Echo count 2(2M−1) and gap can be matched, while the head moment a² remains material dependent. Reject matches if gap error exceeds 1e−10. A reader using just null count and edge gap assigns the reference head moment to all gap-matched samples.

The separate forecast and simulated instrument agreed on 6 of 6 frozen cases within 1e-10 head energy². The maximum absolute error was 3.89e-16. The largest rival discrepancy was 0.277606 on case 6, where the instrument read 0.0248938 and the competing rule gave 0.3025. These are deterministic model comparisons. Null links, a common unit speed, the energy unit, a tunable bulk scale and ħ=1 are imposed. This tests material ambiguity at fixed span.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
