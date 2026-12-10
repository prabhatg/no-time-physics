#!/usr/bin/env python3
"""Validate the calibration-only freeze and emit the registered forecast."""
import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent

def main():
    rows = list(csv.DictReader((ROOT / "calibration.csv").open()))
    ids = [int(r["measurement_id"]) for r in rows]
    if ids != list(range(1, 8)):
        raise SystemExit("calibration must retain rows 1..7")
    for r in rows:
        if float(r["q_z"]) <= 0:
            raise SystemExit("q_z must be positive")
    # Registered symmetry and intervention checks use calibration columns only.
    q1, q3, q5, q7 = (float(rows[i-1]["q_z"]) for i in (1, 3, 5, 7))
    if abs(q3-q1) > 5e-5:
        raise SystemExit("reversal control is not q-matched")
    if not q7 > q5:
        raise SystemExit("primary intervention lacks stronger confinement")
    forecast = json.loads((ROOT / "forecast.json").read_text())
    print(json.dumps({"calibration_rows": 7, "q_reversal_delta": q3-q1,
                      "q_primary_delta": q7-q5,
                      "primary_khz": forecast["candidate_primary_f7_minus_f5_khz"],
                      "status": "FORECAST_FROZEN"}, sort_keys=True, indent=2))

if __name__ == "__main__":
    main()
