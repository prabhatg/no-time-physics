# Replay T18

Run `bash replay.sh` with the dependencies in [environment.txt](environment.txt). It validates the frozen input and forecast hashes, recomputes the independent untagged graphs and the explicit pointer simulation in a fresh directory, and compares every CSV field. The script uses 1e−9 absolute and relative tolerances for floating-point outputs; it checks all test names and pass flags. The SVG is regenerated. Source files and reference data remain unchanged.

For separate runs from this directory:

```sh
PYTHONDONTWRITEBYTECODE=1 python forecast.py --out /tmp/T18-forecasts
PYTHONDONTWRITEBYTECODE=1 python run.py --reference /tmp/T18-forecasts --out /tmp/T18-pointer
```

- [Protocol](T18_protocol.md) includes the four analyzer angles, predictions, criteria and rivals. [Route inputs](routes.csv) are the two previous T16 locks. [Result](T18_result.md) reports how registration changed both readings.
- [Forecast solver](forecast.py) uses separate ordinary and π-flux untagged graphs. [Scorer](run.py) uses an explicit z-pointer. [Common table routines](tables.py) specify signs and output conventions. [Joint pre-measurement matrices](full_z_density.csv) use the order (S0,S1,A0,A1,B0,B1).
- [First forecast](first_forecast/integration.csv) records the undersized time window. [Final forecast hashes](forecast.sha256) cover the independent prediction source and numerical outputs. The [local freeze history](forecast_history.bundle) contains three ordered Git commits. The first froze the protocol at c3198cba72, the second saved the incomplete forecast at 1965aa321d, and the third froze the tail-corrected tables at 1c10601091 before the doubled-state scorer ran. Inspect with `git clone forecast_history.bundle /tmp/T18-freeze`.
