# Replay G94

[Protocol](G94_protocol.md) · [Report](G94_result.md) · [Environment](environment.txt)

From this directory run `bash replay.sh`. All required inherited inputs are included. The replay verifies source and forecast hashes and runs spectral prediction and real-space evaluation anew in a temporary directory. All numerical tables, including CSVs compressed with deterministic gzip, are compared at 1e−10 relative and absolute tolerance, and the figure is regenerated.

To run the phases separately:

```sh
tmpdir=$(mktemp -d)
python -B forecast.py --out "$tmpdir"
python -B score.py --lock "$tmpdir" --out "$tmpdir"
```

[Source provenance](provenance.sha256) identifies **byte-for-byte** the following file copies from the project. The local filenames distinguish the original experiments.

| Source path in the project | Local copy | Role |
|---|---|---|
| experiments/G92/standards.csv | [G92_standards.csv](inherited/G92_standards.csv) | Adjacent ruler and independent local ticks per tile |
| experiments/T28/calibration.csv | [T28_calibration.csv](inherited/T28_calibration.csv) | Signed collision coefficients for each physical material |
| experiments/G93/predictions.csv | [G93_predictions.csv](inherited/G93_predictions.csv) | Carrier momentum and comparative plane-wave group speed |
| experiments/G93/packets.csv | [G93_packets.csv](inherited/G93_packets.csv) | Prior measured wide-packet centroid speeds |
| experiments/G93/packet.py | [G93_packet.py](inherited/G93_packet.py) | Preparation polarization and independent local colliding/streaming update |

[Badge calibration](badge_standard.csv), [all 11,520 locked probability bins](forecast_bins.csv.gz), and [forecast summaries](forecast.csv) were frozen before scoring. [direct.py](direct.py) simulates a moving ping, individual marked and no-click branches, a local latency and return rail. [source_echo_bins.csv.gz](source_echo_bins.csv.gz) holds raw local source receipts on all regular and control preparations; [site_crossings.csv.gz](site_crossings.csv.gz) is the separate evaluator's local incident, occupation and click record. [measured.csv](measured.csv) distinguishes per-launch acceptance and missed fractions from conditional ranges and widths. [velocities.csv](velocities.csv) compares the source estimator with material centroids. For Bminus4_w16, the G93 benchmark is the sign-reversal of the positive-0.4 result; the G94 negative preparation itself is directly propagated. [Checks](checks.csv) · [Figure](G94.svg)
