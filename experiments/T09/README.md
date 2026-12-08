# Replay T09

Run `bash replay.sh` in this experiment directory to verify the saved package and regenerate results. To produce fresh raw tables and the figure without touching the reference files, run:

```sh
python run.py --out /tmp/time-physics-T09
```

The scorer writes six files: calibration.csv (single-probe predictions), readings.csv (all joint readouts and predictions), density.csv (absolute unconditioned matrices), checks.csv (all frozen success flags), refinement.csv (late-time propagation diagnostic) and T09_profiles.svg. Rows distinguish the common profile at δ=0 from the changes to one B contact. The replay must reproduce four frozen misses. The post-score integration diagnostic and additional population comparisons leave those scores intact.

[T09 protocol](T09_protocol.md) · [T09 result](T09_result.md)

## Verified archive replay

From the repository root or the root of the extracted archive, run the command below. The replay verifies every reference checksum and reruns the experiment in a temporary directory. CSV comparisons use 10⁻⁹ absolute and relative tolerance and compare labels and row order. Plot bytes can vary with the plotting environment.

```sh
bash experiments/T09/replay.sh
```

Pass `--formal` for the additional algebra checks. T09 uses Lean 4.19.0 and Z3 4.13.3. [Theorems and scope](formal/README.md)
