# G144 · Reproducing the finite instrument

Read [the result](result.md) and [the frozen protocol](protocol.md). Run `bash replay_all.sh` inside this directory. environment.txt gives the reference numerical versions.

The replay verifies the file manifest and the forecast Git bundle, checks the frozen files against locks.json, regenerates forecast.csv and observations.csv, scores all rows, and reproduces the figure. The predicted and rival columns are pre-scoring forecasts. The measured column is the primary simulated observation in signed differential travel time per herald. Additional columns record instrument populations, phases, positions or selection rates as applicable. The case IDs are the input columns in their original order. The shared batch algebra check runs through Z3; Lean sources are included for optional kernel checking.

Use observations.csv for the signed energy ledger and denominators. return_yield and miss are per launch; reunion_error, error_A and error_B require a returned clock. A sentinel of −1 means that conditional state was unavailable. source_spent + external_work equals recoil_work + clock_work. Supplemental figures or tables in a directory with replay_all.sh are verified by that complete replay.
