# Replay G110

Run `bash replay.sh` from this directory. The replay recovers and checks the original pre-score Git snapshot, reconstructs the forecast and computes independent observations in a fresh temporary directory. It checks every generated CSV (absolute/relative tolerance 10⁻⁹ for platform roundoff), regenerates the figure, and checks every frozen numerical score. Figure reproduction uses the versions in the environment record. To inspect the pre-score files in Git, fetch `lock_history.bundle` at `refs/heads/forecast` into a temporary empty repository.

[Findings](result.md) · [Pre-score protocol](protocol.md) · [Frozen numerical forecast](forecast.csv) · [Independent readouts](observations.csv) · [Decisions](checks.csv) · [Figure](figure.svg) · [Dependency versions](environment.txt) · [Supplementary algebra](formal/README.md)

The standard replay also checks the [post-primary test of common contact scaling](scale_control/README.md), including a Z3 calculation. G110 therefore requires an installed Z3 executable or shared library for this part.
