"""Decode the complete issued ledger and compare it with the published forecasts."""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
load = lambda path: json.loads((ROOT / path).read_text())
design = load("design.json")
forecast = load("forecasts.json")
raw = load("raw.json")
gaps = design["bank_gap_kBT"]
cases = {}


def decode_slot(key):
    key, out = divmod(key, 2)
    key, bit = divmod(key, 2)
    bank, tag = divmod(key, 3)
    return bank, tag, bit, out


for case, histogram in raw.items():
    sums = np.zeros(4)
    misses = [0, 0]
    bank_heat = np.zeros(3)
    issued = 0
    for key, count in histogram:
        packed, change = divmod(key, 27)
        s1, s2 = divmod(packed, 36)
        change, d2 = divmod(change, 3)
        d0, d1 = divmod(change, 3)
        delta = np.array([d0 - 1, d1 - 1, d2 - 1])
        per_issue_work = 0.0
        for slot, state in enumerate([s1, s2]):
            bank, tag, bit, out = decode_slot(state)
            work = gaps[bank] * (bit - out)
            sums[2*slot:2*slot+2] += count * np.array([work, out])
            misses[slot] += count * int(tag == 2)
            per_issue_work += work
        if abs(per_issue_work - np.dot(delta, gaps)) > 1e-12:
            raise ValueError("Work and finite bank endpoint energies disagree")
        bank_heat += np.array(gaps) * delta * count
        issued += count
    if issued != design["issue_blocks_per_case"]:
        raise ValueError("Issued denominator mismatch")
    cases[case] = {"issued_blocks": issued, "observed": (sums / issued).tolist(),
                   "audit_missing_by_slot": misses,
                   "block_heat_by_bank_per_issue": (bank_heat / issued).tolist()}


def within(case, table):
    rows = table["rows"][case]
    return all(abs(y - row["mean"]) <= row["halfwidth"]
               for y, row in zip(cases[case]["observed"], rows))


scores = {}
for model, tables in forecast["models"].items():
    scores[model] = {
        "common_states_surviving_all_cases": [t["state"] for t in tables
                                              if all(within(c, t) for c in cases)],
        "survives_case_alone": {case: any(within(case, t) for t in tables) for case in cases},
        "nominal": next(t["rows"] for t in tables if t["state"] == [0, 0, 0]),
    }
report = {"readings": cases, "scores": scores,
          "note": "All readings use every issued block. No laboratory observations."}
(ROOT / "results.json").write_text(json.dumps(report, indent=2) + "\n")
