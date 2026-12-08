# T119 · A matched single-contact census conceals collision memory

Run `bash replay.sh` in the extracted experiment directory with Python 3.12 and NumPy 2.3.5. The replay recalculates the short-census estimate, forecasts and held scores, including the finite trajectory blocks. See [protocol](protocol.md), [instrument and assumptions](result.md), [raw launch-block readings](raw-blocks.csv), [population reference](raw-moments.csv), [all scores](observations.csv), [figure](figure.svg) and [frozen numerical forecasts](predictions.json). The figure shows maximum absolute errors for each observable, with exact numbers in observations.csv.

The scoped Git bundle preserves the protocol/software, a distinct numerical forecast commit and the results commit. All time coordinates, velocities, clock frequencies and transport units are simulator quantities. The outputs compare at exact byte identity on the archived environment.
