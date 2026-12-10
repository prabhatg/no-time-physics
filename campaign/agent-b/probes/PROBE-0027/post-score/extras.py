"""PROBE-0027 · tables of the reporting addendum and exploratory numbers, after the single score.  Not part of the verdict.
Usage: python3 post-score/extras.py [out.json]   (from the study directory; default post-score/extras.json)"""
import csv, json, math, pathlib, statistics as st, sys
sys.path.insert(0, "apparatus"); import world

energy = json.load(open("forecasts/agent-b/energy.json")); count = json.load(open("forecasts/agent-b/count.json")); calls = json.load(open("forecasts/agent-b/calls.json"))
hidden = json.load(open("reveal/hidden.json")); truth = world.truth(hidden); TOL = world.DESIGN["tol_count"]
reunion = {}
for r in csv.DictReader(open("reveal/reunion.csv")):
    reunion[(int(r["trip"]), r["species"])] = dict(carried=float(r["carried"]), home=float(r["home"]), returned=r["returned"] == "1", late=float(r["late"]), pause=float(r["pause"]))
rows = {r["trip"]: r for r in count["trips"]}
cat = dict(issued=0, returned=0, missing=0, count_forecast=0, count_no_call=0, late_sealed=0, late_and_missing=0, late_and_no_call=0,
           bridge_truth={"HOLDS": 0, "UNRESOLVED": 0, "FAILS": 0}, energy_forecast_checked_without_count_forecast=0)
errs, late_errs, ledger_gap, lam, mutual = [], [], {}, [], []
best = energy["rest_energy"]["best"]
for (trip, s), u in sorted(reunion.items()):
    row = rows[trip]; route = "split" if row["split"] else "grouped"; late = u["late"] > 0 and s == "Y"
    cat["issued"] += 1; cat["returned"] += u["returned"]; cat["missing"] += not u["returned"]; cat["late_sealed"] += late
    cat["late_and_missing"] += late and not u["returned"]; cat["bridge_truth"][truth["bridge_%s_%s" % (route, s)]] += 1
    nocall = "no_call" in row[s] or row[s]["forecast"] is None
    cat["count_no_call"] += nocall; cat["count_forecast"] += not nocall; cat["late_and_no_call"] += late and nocall
    if not u["returned"]: continue
    r = u["carried"] / u["home"]
    if not nocall: (late_errs if late else errs).append(row[s]["forecast"] / r - 1)
    lo, hi = energy["ledger_forecast"]["%d,%d" % (row["n_out"], row["n_back"])]
    if not late: ledger_gap.setdefault("%d,%d" % (row["n_out"], row["n_back"]), []).append(r)
    if route == "grouped" and not nocall:
        d = sum(energy["ledger_ratio"][str(row["n_out"])]) / 2; lam.append(math.log(row[s]["a_out"]) / math.log(d))
for trip in rows:
    x, y = reunion[(trip, "X")], reunion[(trip, "Y")]
    mutual.append(dict(trip=trip, late=y["late"] > 0, y_over_x=(y["carried"] / y["home"]) / (x["carried"] / x["home"]) - 1))
out = dict(kind="after the single score; not part of the verdict", verdict_of_the_frozen_scorer=json.load(open("score.json"))["verdict"], clock_trips=cat,
           no_trips_calls=[k for k, v in calls.items() if v == "NO-TRIPS"],
           count_forecast_error=dict(without_late_change=dict(n=len(errs), largest=max(abs(e) for e in errs)), with_late_change=dict(n=len(late_errs), smallest=min(abs(e) for e in late_errs), largest=max(abs(e) for e in late_errs)), tolerance=TOL),
           ledger_forecast_had_it_been_due={k: dict(ledger_range=energy["ledger_forecast"][k], reunion_ratio=[min(v), max(v)], trips=len(v)) for k, v in sorted(ledger_gap.items())},
           exponent_read_from_grouped_trips=dict(what="ln(count stretch) / ln(centre of the ledger ratio range); exploratory", n=len(lam), mean=st.fmean(lam), low=min(lam), high=max(lam), sealed=hidden["lam"]),
           mutual_agreement_at_reunion=dict(trips_without_late_change=dict(n=sum(not m["late"] for m in mutual), largest=max(abs(m["y_over_x"]) for m in mutual if not m["late"])),
                                            trips_with_late_change=dict(n=sum(m["late"] for m in mutual), smallest=min(abs(m["y_over_x"]) for m in mutual if m["late"]), largest=max(abs(m["y_over_x"]) for m in mutual if m["late"]))),
           rest_energy_range_is="a profile range: the first rung at its best value for each rest energy; not a joint coverage region",
           forecasts=dict(agent_b="PASS for the instrument, no class forecast: right", agent_a="PASS for the instrument, no class forecast: right; its three primary reports equal Agent B's byte for byte; its independent numerical check differs by at most 2.23e-16 on 80 count forecasts and 4.69e-11 on 18 ledger endpoints (its statement, issue 139 comment 7601938817)"),
           what_this_draw_did_not_test=["the bridge holding", "the ledger forecast as a positive (0 of 80 trips eligible)", "a neutral store", "reduced inertia", "a pause at the turn", "missing reunion records", "a species stretch", "a count rapidity within a few percent of the ledger's"])
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else "post-score/extras.json", "w"), indent=1, sort_keys=True)
print(json.dumps({k: out[k] for k in ("clock_trips", "count_forecast_error", "exponent_read_from_grouped_trips", "mutual_agreement_at_reunion")}))
print(json.dumps(out["ledger_forecast_had_it_been_due"]))
