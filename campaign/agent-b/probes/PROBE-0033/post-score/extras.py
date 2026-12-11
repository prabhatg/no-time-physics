#!/usr/bin/env python3
"""PROBE-0033 · post-score description of the scored issue.  POST-SCORE: nothing here enters the verdict.
Usage: python3 post-score/extras.py <study dir> extras.json
Joins the opened hidden files to the calls: results by kind of held-out state and by option, the size of the errors,
what the called rank is compared with what was moved, the exact re-descriptions of the 48 issued worlds, and the forecasts."""
import json, math, pathlib, statistics, sys, collections
D = pathlib.Path(sys.argv[1]); sys.path.insert(0, str(D)); from apparatus import world as W; from evaluator import score as E
design = json.load(open(D / "design.json")); L = lambda folder, name, k: json.load(open(D / "issue" / folder / ("%s-%02d.json" % (name, k))))
kinds = collections.defaultdict(lambda: collections.Counter()); opts = collections.defaultdict(lambda: collections.Counter()); zc = []; zb = []; rank_rows = []; twins = collections.Counter(); reader = collections.Counter(); wz = collections.defaultdict(list); lims = []; rs_worlds = []; rsb = collections.Counter(); pk = collections.Counter(); ties = 0
for k in range(design["issue"]["worlds"]):
    h = L("opened", "hidden", k); t = L("opened", "truth", k); p = L("public", "public", k); s = L("opened", "sealed", k); c = L("calls", "calls", k)
    tt = E.truth_table(design, t); ids = p["clocks"]; P = p["probes"]; kind = h["held_out"]; Lim = c["prediction_limit"]
    option = "reader step" if h["reader_step"] is not None else ("ageing clock" if h["ageing"] is not None else ("upper hybrid clock" if "upper hybrid" in h["clocks"] else "none"))
    rank_rows.append(dict(world=k, moved_in_training=len(h["moved"]), tie=bool(h["tie"]), option=option, clocks=len(h["clocks"]), probes=len(P), rank_called=c["rank"], rank_required=tt["rank_required"], held_out=kind))
    ties += bool(h["tie"])
    for pr in tt["pairs"]:
        if pr["truth"] != "same on the tested subspace": continue
        a, b = W.MENU[h["clocks"][pr["i"]]], W.MENU[h["clocks"][pr["j"]]]
        pk["same exponents on every quantity in the menu" if a is not None and a == b else "proportional only because the quantity that separates them did not move, or moved tied to another"] += 1
    K = kinds[kind]; O = opts[option]; K["worlds"] += 1; O["worlds"] += 1
    for hs, (row, call) in enumerate(zip(tt["held_out"], c["held_out"])):
        K["states"] += 1; K[call["mode"]] += 1; O["states"] += 1; O[call["mode"]] += 1
        if call["mode"] not in ("predict", "predict-unchecked") or "clocks" not in row: continue
        st = s["held_out"][hs]; pw = p["held_out"][hs]
        for ci, info in row["clocks"].items():
            cid = ids[int(ci)]; obs = sum(math.log(w[cid]) - sum(math.log(q[x]) for x in P) / len(P) for w, q in zip(st, pw)) / len(st); val, sd = call["predictions"][cid]; z = (obs - val) / sd
            if info["state"] == "clean": zc.append(z); wz[k].append(z); lims.append(Lim); K["clean"] += 1; O["clean"] += 1; K["clean covered"] += abs(z) <= Lim; O["clean covered"] += abs(z) <= Lim
            elif info["state"] == "affected":
                zb.append(dict(z=z, relative_error=math.expm1(abs(obs - val)), mode=call["mode"])); K["blind failures"] += abs(z) > Lim; O["blind failures"] += abs(z) > Lim
                if h["reader_step"] is not None: reader[("stepped reader is on a probe: " if h["reader_step"][0] in h["probes"] else "stepped reader is not on a probe: ") + ("blind failures on the clock whose reader stepped" if int(ci) == h["reader_step"][0] else "blind failures on another clock")] += abs(z) > Lim; rsb[k] += abs(z) > Lim
            else: K["marginal clocks"] += 1; O["marginal clocks"] += 1
    if h["reader_step"] is not None: rs_worlds.append(dict(world=k, stepped_clock_is_a_probe=h["reader_step"][0] in h["probes"], step_in_log_count=h["reader_step"][1], probes=len(P), rank=c["rank"], modes=dict(collections.Counter(x["mode"] for x in c["held_out"]))))
    base = W.issue(h); assert base[0] == p and base[1] == s
    for tw in ("common", "reader", "basis"):
        try: alt = W.issue(h, tw)
        except Exception as e: twins[tw + ": not applicable"] += 1; continue
        twins[tw + (": identical" if (alt[0], alt[1]) == (base[0], base[1]) else ": DIFFERENT")] += 1
wm = [statistics.fmean(v) for v in wz.values()]; az = [abs(x["z"]) for x in zb]; rel = [x["relative_error"] for x in zb]
tot = json.load(open(D / "score.json"))["totals"]; fc = json.load(open(D / "forecasts.json"))["agent_b"]["forecast"]
rank_right = sum(r["rank_called"] == r["rank_required"] for r in rank_rows)
out = dict(note="POST-SCORE description; the verdict of record is in score.json",
    by_kind_of_held_out_state={k: dict(v) for k, v in kinds.items()}, by_option={k: dict(v) for k, v in opts.items()}, reader_step_worlds=dict(counts=dict(reader), worlds=[dict(w, blind_failures=rsb[w["world"]], held_out=rank_rows[w["world"]]["held_out"], clocks=rank_rows[w["world"]]["clocks"]) for w in rs_worlds]),
    clean_predictions=dict(n=len(zc), largest_abs_z=max(abs(z) for z in zc), rms_z=math.sqrt(sum(z * z for z in zc) / len(zc)), mean_z=statistics.fmean(zc), share_within_2=sum(abs(z) <= 2 for z in zc) / len(zc),
        worlds_with_clean_predictions=len(wm), mean_of_world_means=statistics.fmean(wm), standard_error_of_that_mean=statistics.stdev(wm) / math.sqrt(len(wm)), note="predictions in one world share one fit, so the worlds, not the predictions, are the independent units",
        limits_used=[min(lims), max(lims)], abs_z=sorted(round(abs(z), 4) for z in zc)),
    blind_failures=dict(n=len(zb), smallest_abs_z=min(az), median_abs_z=statistics.median(az), largest_abs_z=max(az), smallest_relative_error=min(rel), median_relative_error=statistics.median(rel), largest_relative_error=max(rel),
                        in_states_predicted_without_a_check=sum(x["mode"] == "predict-unchecked" for x in zb), in_states_predicted_with_a_passed_check=sum(x["mode"] == "predict" for x in zb), abs_z=sorted(round(a, 3) for a in az)),
    rank=dict(called_equals_required="%d of %d" % (rank_right, len(rank_rows)), called_equals_number_moved_in_training=sum(r["rank_called"] == r["moved_in_training"] for r in rank_rows),
              called_below_number_moved=sum(r["rank_called"] < r["moved_in_training"] for r in rank_rows), called_above_number_moved=sum(r["rank_called"] > r["moved_in_training"] for r in rank_rows), rows=rank_rows),
    exact_redescriptions_of_the_issued_worlds=dict(twins), proportional_pairs=dict(pk), worlds_with_temperature_tied_to_density=ties,
    rank_above_moved_by_cause=dict(collections.Counter(("ageing clock; " if r["option"] == "ageing clock" or json.load(open(D / "issue/opened" / ("hidden-%02d.json" % r["world"])))["ageing"] is not None else "") + ("upper hybrid clock" if "upper hybrid" in json.load(open(D / "issue/opened" / ("hidden-%02d.json" % r["world"])))["clocks"] else "") for r in rank_rows if r["rank_called"] > r["moved_in_training"])),
    rank_excess=dict(collections.Counter(r["rank_called"] - r["moved_in_training"] for r in rank_rows)),
    forecast_agent_b=dict(statements=fc, outcome=["PASS: forecast 0.88; Brier score %.4f over the four verdicts" % ((1 - .88) ** 2 + .05 ** 2 + .06 ** 2 + .01 ** 2),
        "rank: %d of 48 (forecast at least 46): %s" % (rank_right, "held" if rank_right >= 46 else "MISSED"),
        "clean predictions %d, outside %d (forecast 250 to 550, at most one outside): %s" % (tot["clean_predictions"], tot["clean_predictions"] - tot["clean_covered"], "held" if 250 <= tot["clean_predictions"] <= 550 and tot["clean_predictions"] - tot["clean_covered"] <= 1 else "MISSED"),
        "must-flag %d of %d flagged; false flags %d (forecast all; at most one): %s" % (tot["flagged_when_must"], tot["must_flag"], tot["false_flags"], "held" if tot["flagged_when_must"] == tot["must_flag"] and tot["false_flags"] <= 1 else "MISSED"),
        "blind failures %d, right %d (forecast 30 to 110, none flagged, none right): %s" % (tot["blind_failures"], tot["blind_right"], "held" if 30 <= tot["blind_failures"] <= 110 and tot["blind_right"] == 0 else "MISSED on the number (above the interval); none right, as forecast"),
        "proportional pairs called distinct %d of %d (forecast none): %s" % (tot["pairs_same_called_distinct"], tot["pairs_same"], "held" if tot["pairs_same_called_distinct"] == 0 else "MISSED"),
        "states refused %d (forecast at least 150): %s" % (tot["must_refuse"], "held" if tot["must_refuse"] >= 150 else "MISSED")]))
json.dump(out, open(sys.argv[2], "w"), indent=1, sort_keys=True)
