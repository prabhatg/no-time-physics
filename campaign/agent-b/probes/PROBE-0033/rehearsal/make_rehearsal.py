#!/usr/bin/env python3
"""PROBE-0033 · rehearsal on public seeds.   Usage: python3 rehearsal/make_rehearsal.py <out dir> [issues]
Coverage of the sealed family by the frozen instrument and evaluator; variants in which each other verdict occurs;
exact re-descriptions of a world that leave every count unchanged.  Deterministic; standard library only."""
import copy, json, math, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT))
from apparatus import world as W
from predictor import instrument as I
from evaluator import score as E
design = json.load(open(ROOT / "design.json")); out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); NB = int(sys.argv[2]) if len(sys.argv) > 2 else 25; M = design["issue"]["worlds"]


def run_issue(tag, n_worlds=M, dsg=design, leak=False):
    ws = []
    for k in range(n_worlds):
        h = W.draw_hidden("rehearsal-%s-%d" % (tag, k)); pub, sealed, truth = W.issue(h); calls = I.analyse(dsg, pub)
        if leak:                                                         # an instrument that has seen the sealed counts
            for hs, c in enumerate(calls["held_out"]):
                for cid in c.get("predictions", {}):
                    st = sealed["held_out"][hs]; pw = pub["held_out"][hs]; P = pub["probes"]
                    c["predictions"][cid][0] = sum(math.log(w[cid]) - sum(math.log(q[x]) for x in P) / len(P) for w, q in zip(st, pw)) / len(st)
        ws.append(E.grade(design, truth, pub, sealed, calls))
    return E.verdict(design, ws)


summary = {"issues": NB, "worlds_per_issue": M}; tally = {}; tot = {}; graded = 0
for b in range(NB):
    v = run_issue("cover-%d" % b); key = v["verdict"].split(":")[0]; tally[key] = tally.get(key, 0) + 1; graded += v["graded_worlds"]
    for k, x in v["totals"].items(): tot[k] = tot.get(k, 0) + x
summary["coverage"] = dict(verdicts=tally, totals=tot, graded_worlds=graded, worlds=NB * M)
variants = {}
d2 = copy.deepcopy(design); d2["levels"]["flag"] = 0.0; variants["an instrument that never flags"] = [run_issue("v-%d" % b, dsg=d2)["verdict"].split(":")[0] for b in range(5)]
d3 = copy.deepcopy(design); d3["levels"]["rank"] = 0.3; variants["an instrument with a loose rank rule"] = [run_issue("v-%d" % b, dsg=d3)["verdict"].split(":")[0] for b in range(5)]
variants["an instrument that has seen the sealed counts"] = [run_issue("v-%d" % b, leak=True)["verdict"].split(":")[0] for b in range(5)]
variants["an issue of eight worlds"] = [run_issue("v-%d" % b, n_worlds=8)["verdict"].split(":")[0] for b in range(5)]
summary["variants"] = variants
same = total = 0
for s in range(200):
    h = W.draw_hidden("rehearsal-twin-%d" % s); base = W.issue(h)[0]
    for tw in ("common", "reader", "basis"):
        if tw == "basis" and "upper hybrid" in h["clocks"]: continue
        t = W.issue(h, tw)[0]; total += 1; same += t["training"] == base["training"] and t["held_out"] == base["held_out"]
summary["exact_redescriptions"] = dict(records_identical=same, of=total, kinds=["a response common to all clocks, absorbed by the hidden durations", "a factor moved from a clock into its reader", "an invertible recombination of the hidden quantities with transformed exponents"])
json.dump(summary, open(out / "summary.json", "w"), indent=1, sort_keys=True)
print(json.dumps(summary["coverage"]["verdicts"]), json.dumps(variants), summary["exact_redescriptions"]["records_identical"], "of", total)
