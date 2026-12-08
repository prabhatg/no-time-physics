# Replay G91

From this directory run `bash replay.sh`. The replay validates both frozen manifests, recalculates independent specimen calibrations and forecasts, performs the integer-history and rational phase checks, compares the numerical files exactly and regenerates the figure. [Software versions](environment.txt) list the reference environment; the optional algebra supplement uses a Z3 executable or native library.

```sh
python forecast.py --out /tmp/G91-forecast
python run.py --reference /tmp/G91-forecast --out /tmp/G91-score
python formal/run.py
```

- [Frozen design](G91_protocol.md), [apparatus definitions](apparatus.csv), [result](G91_result.md).
- [Inherited G89 result](../G89/G89_result.md), [G89 operational calibration](G89_calibration.csv), [G88 phase calibration](G88_calibration.csv).
- [Isolated C, light and matter calibration](isolated_calibration.csv), [return joint distribution](readouts.csv), [variance and mean rulers](extents.csv), [pairwise comparisons](pair_scores.csv).
- [Hidden message work by preparation](message_ledger.csv) and [service trace on the three-link example](causal_trace.csv). Hidden forwarding events are evaluator diagnostics. Returning instruments give H,N and the binary material phase mark.
- The [original freeze records](G91_lock_objects.json) name the exact Git objects from the protocol commit `470568e8f2afb38f0b26c6346398de33ac09bdb5` and its prediction child `aa574aa68eabad7d7fc2d1dbd45e654bcee3df29`. The [recovery program](lock_objects.py) uses the twelve unchanged source files to reconstruct both commits and trees and runs Git's strict object integrity check. Ordinary replay verifies the complete history. To retain an inspectable local copy, run the following commands from this directory with a new destination path.

```sh
python lock_objects.py verify --manifest G91_lock_objects.json --files . --recover /tmp/G91-freeze.git
git --git-dir=/tmp/G91-freeze.git log --reverse --oneline
```
