"""PROBE-0027 · the bridge call.  Compares the two reports; reads no record itself and no reunion count.
Usage: python3 combine.py <energy.json> <count.json> <calls.json>"""
import json, sys
from common import DESIGN

TOL, TR, WMAX = DESIGN["tol_count"], DESIGN["tol_recip"], DESIGN["width_max"]


def combine(energy, count):
    calls = {k: energy[k] for k in ("law", "work_closure", "inertia")}; calls.update(count["calls"])
    acc = {(r, s): dict(out=0.0, wide=0.0, recip=0.0, n=0) for r in ("grouped", "split") for s in "XY"}
    for row in count["trips"]:
        route = "split" if row["split"] else "grouped"
        for s in "XY":
            if "no_call" in row[s]: continue
            a1, b1, a2, b2 = (row[s][k] for k in ("a_out", "b_out", "a_back", "b_back"))
            A, G = acc[(route, s)], acc[("grouped", s)]
            lo, hi = energy["ledger_ratio"][str(row["n_out"])]; A["n"] += 1
            A["out"] = max(A["out"], (lo - a1) / a1, (a1 - hi) / a1); A["wide"] = max(A["wide"], (hi - lo) / 2 / a1); A["recip"] = max(A["recip"], abs(a1 / b1 - 1))
            lo, hi = energy["ledger_ratio"][str(row["n_back"])]; G["n"] += 1
            G["out"] = max(G["out"], (lo - 1 / a2) * a2, (1 / a2 - hi) * a2); G["wide"] = max(G["wide"], (hi - lo) / 2 * a2); G["recip"] = max(G["recip"], abs(a2 / b2 - 1))
    for (r, s), A in acc.items():
        calls["bridge_%s_%s" % (r, s)] = "NO-TRIPS" if not A["n"] else "NO-LAW" if energy["law"] == "NONE" else "FAILS" if (A["out"] > TOL or A["recip"] > TR) else "UNRESOLVED" if A["wide"] > WMAX else "HOLDS"
    return calls


if __name__ == "__main__":
    calls = combine(json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))); json.dump(calls, open(sys.argv[3], "w"), indent=1, sort_keys=True); print(calls)
