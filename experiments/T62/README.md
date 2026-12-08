# T62 · Reproducing the finite instrument

Read [the result](result.md) and [the frozen protocol](protocol.md). Run `bash replay_all.sh` inside this directory. environment.txt gives the reference numerical versions. T64’s supplementary plot uses Matplotlib 3.10.8.

The replay verifies the file manifest and the forecast Git bundle, checks the frozen files against locks.json, regenerates forecast.csv and observations.csv, scores all rows, and reproduces the figure. The predicted and rival columns are pre-scoring forecasts. The measured column is the primary simulated observation in bright probability. Additional columns record instrument populations, phases, positions or selection rates as applicable. The case IDs are the input columns in their original order. The shared batch algebra check runs through Z3; Lean sources are included for optional kernel checking.

The additional control has an incremental Git bundle based on the primary forecast. The complete replay verifies both revisions and re-runs the independent-preparation control.
