"""Structural checks for Agent A's public PROBE-0005 forecast."""
import hashlib
import json
from pathlib import Path

import numpy as np


root = Path(__file__).resolve().parent
forecast = json.loads((root / "agent-a-forecast.json").read_text())
receipt = json.loads((root / "input-receipt.json").read_text())
assert hashlib.sha256((root / "agent-a-forecast.json").read_bytes()).hexdigest() == receipt["forecast_sha256"]
assert forecast["held_stage_outcomes_accessed"] is False
assert forecast["issued_heldout"] == 288
assert forecast["forecastable_from_counter"] == 280
assert forecast["unforecast_missing_counter"] == 8
count = 0
calls = {}
for family, sites in forecast["families"].items():
    for site, entry in sites.items():
        n = len(entry["labels"])
        assert n == len(entry["x"])
        cov = np.asarray(entry["covariance"])
        assert cov.shape == (n, n)
        assert np.linalg.eigvalsh(cov).min() > 0
        assert entry["c_call"] in {"lower", "higher", "none"}
        assert entry["drive_call"] is None
        count += n
        calls[site] = entry["c_call"]
assert count == 280
assert {k: v for k, v in calls.items() if v != "none"} == {"R3": "higher", "R4": "higher", "R6": "lower"}
print("PASS 280 forecasts, 8 issued missing counters, covariance positive definite, calls frozen")
