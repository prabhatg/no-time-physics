#!/usr/bin/env python3
"""PROBE-0035 · evaluator.  Usage: python3 evaluator/score.py design.json readings.json predictions.json score.json
Applies the frozen refusal rule to each reading, scores every rival by circular residual on each graded run, gives one verdict.
It never runs the apparatus or the predictor."""
import json, math, sys
design, rd, pr = (json.load(open(a)) for a in sys.argv[1:4]); ref = design["refusal"]; tol = design["tolerance_rad"]
runs = []; rivals = None
for h in design["held_out"]:
    r = rd[h["id"]]; gap = 2 * h["clock"]["s"] * h["clock"]["g"] * h["B"]; t = r["T"]
    conv = abs(math.remainder(t["phase"] - r["2T"]["phase"], 2 * math.pi))
    why = [w for w, bad in (("contrast", t["contrast"] < ref["min_contrast"]), ("work", abs(t["net_work"]) / gap > ref["max_abs_net_work_over_gap"]),
                            ("survival", t["survival"] < ref["min_survival"]), ("convergence", conv > ref["max_convergence_rad"])) if bad]
    p = pr[h["id"]]; rivals = rivals or sorted(p)
    res = {k: abs(math.remainder(t["phase"] - v, 2 * math.pi)) for k, v in p.items()}
    runs.append(dict(id=h["id"], refused=why, graded=not why, phase=t["phase"], convergence=conv, residual=res))
graded = [r for r in runs if r["graded"]]
holds = {k: all(r["residual"][k] <= tol for r in graded) for k in rivals}
others = [k for k in rivals if k not in ("C", "C-fixed")]
gid = {r["id"] for r in graded}; delivered = {c: [p for p in design.get("pairs", []) if p[2] == c and p[0] in gid and p[1] in gid] for c in ("charge", "gap")}
pair_contrasts = [dict(pair=p, contrast=math.remainder(rd[p[0]]["T"]["phase"] - rd[p[1]]["T"]["phase"], 2 * math.pi)) for c in delivered for p in delivered[c]]
if len(graded) < design["minimum_graded_runs"] or not all(delivered.values()): v = "UNRESOLVED-REFUSED"
elif not (holds["C"] and holds["C-fixed"]): v = "FAIL-C"
elif any(holds[k] for k in others): v = "UNRESOLVED-EQUIVALENT"
else: v = "PASS"
first_miss = {k: next((r["id"] for r in graded if r["residual"][k] > tol), None) for k in rivals}
out = dict(verdict="%s: %d of %d runs graded; %d charge and %d gap pairs delivered; C within %.3f rad on every graded run: %s; rivals holding everywhere: %s" % (
    v, len(graded), len(runs), len(delivered["charge"]), len(delivered["gap"]), tol, holds["C"] and holds["C-fixed"], [k for k in others if holds[k]] or "none"),
    delivered_pairs=delivered, pair_contrasts=pair_contrasts,
    holds=holds, first_graded_miss=first_miss, max_residual={k: max((r["residual"][k] for r in graded), default=None) for k in rivals}, runs=runs)
json.dump(out, open(sys.argv[4], "w"), indent=1, sort_keys=True); print(out["verdict"])
