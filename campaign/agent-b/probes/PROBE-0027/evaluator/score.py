"""PROBE-0027 · the evaluator.  Run once, after both forecast tables are committed and the sealed parts are opened.
Usage: python3 score.py <calls.json> <energy.json> <count.json> <reunion.csv> <truth.json> <score.json>
Grades every call against the sealed world's truth table and every forecast against the reunion counts, on every
issued clock-trip.  Standard library only."""
import csv, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "apparatus"))
import world

TOL, TJ = world.DESIGN["tol_count"], world.DESIGN["tol_jump"]


def score(calls, energy, count, reunion, hidden):
    t = world.truth(hidden)
    graded = {k: dict(called=calls.get(k), truth=v, right=calls.get(k) in (v, "NO-TRIPS")) for k, v in t.items()}
    wrong = sorted(k for k, g in graded.items() if not g["right"])
    c = dict(issued=0, missing=0, no_count_forecast=0, count_right=0, count_wrong_late=0, count_wrong_other=0, late_trips=0,
             ledger_due=0, ledger_inside=0, paused_trips=0, paused_flagged=0, largest_accepted_error=0.0, wrong_other=[])
    rows = {r["trip"]: r for r in count["trips"]}
    for hid in reunion:
        row = rows[hid["trip"]]; route = "split" if row["split"] else "grouped"
        if hid["pause"] > 0:
            c["paused_trips"] += 1; c["paused_flagged"] += ("no_call" not in row["X"] and abs(row["X"]["jump"]) > TJ)
        for s in "XY":
            c["issued"] += 1
            if not hid[s]["returned"]: c["missing"] += 1; continue
            if "no_call" in row[s] or row[s]["forecast"] is None: c["no_count_forecast"] += 1; continue
            r = hid[s]["carried"] / hid[s]["home"]; err = row[s]["forecast"] / r - 1; late = hid["late"] > 0 and s == "Y"
            c["late_trips"] += late
            if abs(err) <= TOL: c["count_right"] += 1; c["largest_accepted_error"] = max(c["largest_accepted_error"], abs(err))
            elif late: c["count_wrong_late"] += 1
            else: c["count_wrong_other"] += 1; c["wrong_other"].append(dict(trip=hid["trip"], species=s, error=err))
            if t["bridge_%s_%s" % (route, s)] != "FAILS" and not late and hid["pause"] == 0:
                lo, hi = energy["ledger_forecast"]["%d,%d" % (row["n_out"], row["n_back"])]
                c["ledger_due"] += 1; c["ledger_inside"] += (lo * (1 - TOL) <= r <= hi * (1 + TOL))
    ok = not wrong and c["count_wrong_other"] == 0 and c["ledger_inside"] == c["ledger_due"]
    world_bridge = sorted({t[k] for k in t if k.startswith("bridge_")})
    return dict(verdict="PASS" if ok else "FAIL", calls_right=not wrong, wrong_calls=wrong, graded=graded, forecast_checks=c,
                sealed_world=dict(bridge=world_bridge, hidden=hidden))


def read_reunion(path):
    out = {}
    for r in csv.DictReader(open(path)):
        h = out.setdefault(int(r["trip"]), dict(trip=int(r["trip"]), late=float(r["late"]), pause=float(r["pause"])))
        h[r["species"]] = dict(carried=float(r["carried"]), home=float(r["home"]), returned=r["returned"] == "1")
    return [out[k] for k in sorted(out)]


if __name__ == "__main__":
    a = sys.argv; res = score(json.load(open(a[1])), json.load(open(a[2])), json.load(open(a[3])), read_reunion(a[4]), json.load(open(a[5])))
    json.dump(res, open(a[6], "w"), indent=1, sort_keys=True); print(res["verdict"], res["wrong_calls"], {k: v for k, v in res["forecast_checks"].items() if k != "wrong_other"})
