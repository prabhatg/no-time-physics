"""Agent B · PROBE-0013 · registered scorer.  Standard library only.

Usage: python3 score.py inputs/calibration.json READINGS.json OUT.json

READINGS.json = {"ratios": [{"id": 1..38, "value": "decimal string, clock_1 / clock_2", "u_frac": fractional total
uncertainty}, ...]}.  For each ratio y = value / reference - 1, computed in 60-digit decimal arithmetic, with
u^2 = u_frac^2 + u_reference^2 and z = y / u.  A ratio between two clocks of one species has reference exactly 1.
A set passes if every |z| in it is within the family-wise 99% limit for its size, which holds under any correlation
between ratios.  The verdict is the primary set's.
"""
import json, math, sys
from decimal import Decimal, getcontext
from statistics import NormalDist

getcontext().prec = 60
Z99 = 2.5758293035489004


def score(cal, readings):
    ref = {(r["numerator"], r["denominator"]): (Decimal(r["value"]), r["fractional_uncertainty"]) for r in cal["reference_ratios"]}
    rows = {t["id"]: t for t in cal["table_2_rows"]}
    sp = cal["species"]
    out = {"lane": "PROBE-0013", "agent": "B", "kind": "retrospective comparison of published measurements", "units": "y = measured / reference - 1, fractional",
           "synthetic": bool(readings.get("synthetic")), "ratios": {}, "missing_ids": []}
    got = {int(r["id"]): r for r in readings["ratios"]}
    assert len(got) == len(readings["ratios"]), "duplicate id"
    for i, t in sorted(rows.items()):
        if i not in got:
            out["missing_ids"].append(i)
            continue
        a, b = sp[t["clock_1"]], sp[t["clock_2"]]
        value = Decimal(got[i]["value"])
        if a == b:
            r0, u0, inverted = Decimal(1), 0.0, False
        else:
            r0, u0 = ref[(a, b)]
            inverted = abs(float(value / r0 - 1)) > 1e-6 and abs(float(1 / value / r0 - 1)) < 1e-6          # tabulated the other way round
            if inverted:
                value = 1 / value
        y = float(value / r0 - 1)
        assert abs(y) < 1e-6, "ratio %d is not near its reference" % i
        u = math.hypot(got[i]["u_frac"], u0)
        out["ratios"][str(i)] = {"clock_1": t["clock_1"], "clock_2": t["clock_2"], "link": t["link"], "y": y, "u_measured": got[i]["u_frac"], "u_reference": u0, "u": u, "z": y / u,
                                 "inverted_on_entry": inverted, "flagged_unreliable_by_the_authors": i in cal["flagged_unreliable_by_the_authors"]["ids"]}
    out["sets"] = {}
    for name, ids in cal["sets"].items():
        zs = {i: out["ratios"][str(i)]["z"] for i in ids if str(i) in out["ratios"]}
        if not zs:
            continue
        limit = NormalDist().inv_cdf(1 - 0.005 / len(zs))
        worst = max(zs, key=lambda i: abs(zs[i]))
        out["sets"][name] = {"n": len(zs), "registered_n": len(ids), "family_limit_99": limit, "largest_abs_z": abs(zs[worst]), "largest_id": worst,
                             "beyond_family_limit": sorted(i for i in zs if abs(zs[i]) > limit), "beyond_2.576": sorted(i for i in zs if abs(zs[i]) > Z99),
                             "mean_z_squared": sum(z * z for z in zs.values()) / len(zs), "all_inside": all(abs(z) <= limit for z in zs.values())}
    clocks = {}
    for r in out["ratios"].values():
        if not r["flagged_unreliable_by_the_authors"]:
            clocks.setdefault(r["clock_1"], []).append(r["z"])
            clocks.setdefault(r["clock_2"], []).append(-r["z"])
    out["per_clock_signed_z_primary_set"] = {c: {"ratios": len(v), "mean_signed_z": sum(v) / len(v)} for c, v in sorted(clocks.items())}
    p = out["sets"].get("primary_31")
    if p is None or p["n"] < 28:
        out["verdict"] = "UNRESOLVED-INCOMPLETE: fewer than 28 of the 31 primary ratios were available"
    elif p["all_inside"]:
        out["verdict"] = "PASS: the 2021 ratios predict every primary 2022 ratio within its stated uncertainty"
    else:
        out["verdict"] = "FAIL-TRANSFER: at the stated uncertainties the 2021 ratios do not predict every primary 2022 ratio"
    return out


if __name__ == "__main__":
    result = score(json.load(open(sys.argv[1])), json.load(open(sys.argv[2])))
    json.dump(result, open(sys.argv[3], "w"), indent=1, sort_keys=True, allow_nan=False)
    open(sys.argv[3], "a").write("\n")
    print(result["verdict"])
