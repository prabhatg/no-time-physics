# G123 · Replay

Run `bash replay.sh` inside this directory using the versions in environment.txt. Read [the result](result.md) and [prescoring protocol](protocol.md) first. The complete forecast, numerical apparatus, input table and predictions were committed to forecast.bundle before the first instrument run. locks.json identifies the commit and SHA-256 of each file. The script verifies this snapshot, regenerates the readings and checks the numerical outputs and figure in a temporary directory.

Cases are listed in inputs.json. In forecast.csv the predicted and rival columns are the two forecasts. In observations.csv measured is the primary reading (moment in reference hopping units); remaining observables document the instrument or its controls. checks.csv gives both absolute errors. A one in passed means the instrument agreed with the primary forecast under the frozen tolerance. The largest rival error must exceed the registered floor.

The batch has one shared supplementary algebra check, recorded in formal/. Z3 runs during replay. Lean source is provided for optional kernel checking. The source and data here are simulated.
