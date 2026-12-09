#!/usr/bin/env python3
"""Independently check B138 issue ledgers and T370 instrument readings.

Usage from the repository root: python3 docs/replay/check_b138.py experiments
"""
import csv
import json
import math
import sys
from collections import Counter
from pathlib import Path


def read_csv(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def issue_audit(directory):
    cases = json.loads((directory / "cases.json").read_text())
    records = read_csv(directory / "records.csv")
    scores = read_csv(directory / "scores.csv")
    issues = {c["trial"]: c for c in cases}
    status = {r["trial"]: r["status"] for r in records}
    assert len(issues) == len(cases) == len(status) == len(records) == 36
    assert issues.keys() == status.keys()
    for key, case in issues.items():
        timely = 2 * case["link"] <= case["deadline"]
        expected = ("missed_return" if not timely else
                    "exhausted_record" if case["capacity"] < 2 else "observed")
        assert status[key] == expected
    assert Counter(status.values()) == dict(observed=12, exhausted_record=12, missed_return=12)
    returned = {key for key in status if status[key] == "observed"}
    assert returned == {r["trial"] for r in scores}
    assert len({(r["trial"], r["channel"]) for r in scores}) == len(scores)
    channels = {r["channel"] for r in scores}
    assert all({r["channel"] for r in scores if r["trial"] == key} == channels
               for key in returned)
    print(directory.name, "issued 36, returned 12, missed 12, exhausted 12")
    return issues, scores


def t370(issues, scores):
    errors = Counter()
    failed = set()
    reached = set()
    channels = {"ramsey_rate", "torsion_rate", "loop_rad", "loaded_span", "stage_mark", "exterior_rate"}
    phases = []
    for row in scores:
        case = issues[row["trial"]]
        energy, light = case["e"], case["f"]
        pressure = energy / 3 * (light / 3 + (1 - light) / 10)
        force = 1.2 * pressure
        stroke = 0.7 * force
        rate = math.sqrt((1 - 0.8 / (8 + stroke)) / (1 - 0.8 / 13))
        heat = (1 - light) * energy / 3
        shift = rate * (1 + 0.06 * heat)
        phases.extend([1.7 * 0.72 * shift, 1.3 * 0.72 * rate])
        predicted = dict(ramsey_rate=shift, torsion_rate=rate, loop_rad=2 * 0.55 * stroke,
                         loaded_span=3 + force * (1 / 14 + 1 / 11), stage_mark=stroke,
                         exterior_rate=math.sqrt(1 - 0.8 / 13))
        channel = row["channel"]
        actual = float(row["observed"])
        errors[channel] = max(errors[channel], abs(actual - predicted[channel]))
        reached.add(case["trial"])
        if abs(float(row["candidate"]) - actual) > 1e-6:
            failed.add(case["trial"])
    assert max(phases) < math.pi and min(phases) > -math.pi
    assert len(scores) == 72 and errors.keys() == channels
    assert errors["torsion_rate"] < 1.32e-7
    assert all(errors[k] < 1e-14 for k in errors if k != "torsion_rate")
    passed = reached - failed
    assert len(passed) == 4 and len(failed) == 8
    assert all(issues[k]["e"] == 0 or issues[k]["f"] == 1 for k in passed)
    assert all(issues[k]["e"] > 0 and issues[k]["f"] < 1 for k in failed)
    assert len({(issues[k]["e"], issues[k]["f"]) for k in reached}) == 6
    print("Returned scores", len(scores), "all-channel passes", len(passed), "failures", len(failed))
    print("Maximum local phase (rad)", max(phases), "principal-branch margin (rad)", math.pi - max(phases))
    print("Largest independent absolute difference per channel", json.dumps(errors, sort_keys=True))


if __name__ == "__main__":
    data = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("experiments")
    for experiment in ("T370", "T371", "G433", "G434", "T372"):
        issues, scores = issue_audit(data / experiment)
        if experiment == "T370":
            t370(issues, scores)
