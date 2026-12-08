# G189 · Coupled gauge loops as a probe of longer source memory

Read [the registered protocol](protocol.md) and [the result](result.md). From a fresh extraction run `bash replay.sh` with the dependencies in [environment.txt](environment.txt). The output list is [replay-targets.txt](replay-targets.txt). All target bytes reproduce on the reference stack. On a different BLAS, compare floating-point columns within 2×10⁻⁸ and pass flags exactly.

[Local binary counts](calibration_counts.csv) feed the [fit](fit.csv) and [numeric forecasts](predictions.csv). A separate command `python3 core.py held` generates [observations](observations.csv), [scores](scores.csv), the [ambiguity lower bounds](ambiguity.csv) and [figure](figure.svg). The evaluator tracks complete polarity words. Its [compressed raw terminal records](raw.csv.gz) give each grouped word count, probability and weighted observable contribution. Sum weighted contributions by observable. Group mass repeats once per observable; count it once per group. The independent [controls](controls.csv) use the calculations specified in the protocol.

The first scoped commit seals the protocol, source and independent check. The next seals the actual numeric forecasts, before the held evaluator runs. The last includes the held results and their interpretation.

A separately frozen post-primary cutoff check is also included. Its replay command is part of the entry point and recomputes the [refinement table](refinement.csv).
