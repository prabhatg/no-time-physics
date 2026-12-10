"""PROBE-0027 · rehearsal on named public worlds, truths revealed.  Full pipeline with unit-level rows.
Usage: python3 run_worlds.py <work dir> <out dir>
For each world: issue the complete record from the seed 'rehearsal/<name>', run the two procedures and the bridge
comparison, score.  Large records are regenerated, not kept; the reports are written to <out dir>/<name>/."""
import json, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
for d in ("apparatus", "procedures", "evaluator"): sys.path.insert(0, str(root / d))
import issue, energy_only, count_only, combine, score

BASE = dict(law="hyp", m0=3.0, carrier="direct", lam=1.0, store=0.0, eta=dict(X=1.0, Y=1.0), g=dict(X=1.0, Y=1.0), g_split=1.0,
            late=0.0, late_frac=0.0, pause=0.0, pause_frac=0.0, miss=0.05, loss=0.02)
WORLDS = {
 "R01-rule-true": {},
 "R02-count-rapidity-1.1": dict(lam=1.1),
 "R03-slow-medium": dict(carrier="slow"),
 "R04-classical-medium": dict(carrier="medium"),
 "R05-neutral-store": dict(store=0.25),
 "R06-pause-at-turn": dict(pause=40.0, pause_frac=0.3),
 "R07-reduced-inertia-Y": dict(eta=dict(X=1.0, Y=0.8)),
 "R08-quadratic-no-stretch": dict(law="quad", carrier="none"),
 "R09-late-change": dict(late=0.005, late_frac=0.3, miss=0.2),
 "R10-species-and-split-stretch": dict(g=dict(X=1.0, Y=0.99), g_split=1.02),
 "R11-linear-ladder": dict(law="lin"),
 "R12-late-change-below-resolution": dict(late=0.0002, late_frac=0.3),
 "R13-small-store": dict(store=0.002),
 "R14-count-rapidity-1.01": dict(lam=1.01),
}

if __name__ == "__main__":
    work, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); summary = {}
    for name, change in WORLDS.items():
        h = dict(BASE); h.update(change); w = work / name; o = out / name; o.mkdir(parents=True, exist_ok=True)
        issue.write(h, "rehearsal/" + name, w / "public", w / "sealed")
        cells, flagged = energy_only.cell_stats(w / "public/ladder.csv.gz"); en = energy_only.analyse(cells); en["momentum_closure"] = flagged
        cn = count_only.analyse(count_only.read(w / "public/trips.csv", w / "public/survey.csv.gz"))
        calls = combine.combine(en, cn); sc = score.score(calls, en, cn, score.read_reunion(w / "sealed/reunion.csv"), h)
        for fn, obj in (("hidden.json", h), ("energy.json", en), ("count.json", cn), ("calls.json", calls), ("score.json", sc)):
            json.dump(obj, open(o / fn, "w"), indent=1, sort_keys=True)
        fc = sc["forecast_checks"]
        summary[name] = dict(verdict=sc["verdict"], wrong_calls=sc["wrong_calls"], bridge=[calls["bridge_grouped_X"], calls["bridge_grouped_Y"], calls["bridge_split_X"], calls["bridge_split_Y"]],
                             law=calls["law"], work_closure=calls["work_closure"], inertia=calls["inertia"], turn=calls["turn"], mutual=calls["mutual_predicted"],
                             reciprocity=[calls["reciprocity_grouped_X"], calls["reciprocity_grouped_Y"]],
                             count=[fc["count_right"], fc["count_wrong_late"], fc["count_wrong_other"], fc["no_count_forecast"], fc["missing"]], late_trips=fc["late_trips"],
                             ledger=[fc["ledger_inside"], fc["ledger_due"]], paused=[fc["paused_flagged"], fc["paused_trips"]])
        print(name, summary[name]["verdict"], summary[name]["wrong_calls"], summary[name]["bridge"][0], summary[name]["count"])
    json.dump(summary, open(out / "summary.json", "w"), indent=1, sort_keys=True)
