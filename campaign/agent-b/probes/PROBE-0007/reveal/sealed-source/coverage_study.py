"""Agent B · PROBE-0007 · pre-freeze coverage study with throwaway seeds (no scored data).

Usage: python3 coverage_study.py DESIGN.json PROBE_DIR REPLICATES OUT.json
"""
import contextlib
import io
import json
import pathlib
import sys
import tempfile
import numpy as np

design_path, probe_dir, n, out_path = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
sys.path.insert(0, probe_dir)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import forecast
import make_sites
import score

tmp = pathlib.Path(tempfile.mkdtemp())
checks, verdicts, inside, ratio = {}, {}, {}, {f: [] for f in "WIZ"}
calls = {f: {"two_speed_called": 0, "two_speed": 0, "false": 0, "resolved": 0, "sites": 0} for f in "WIZ"}
keys = ("candidate_at_one_speed_sites", "candidate_at_two_speed_sites", "optical_ruler_control", "no_refractive_correction", "supplied_c_where_light_speed_is_1", "supplied_c_where_light_speed_is_not_1")
for rep in range(n):
    with contextlib.redirect_stdout(io.StringIO()):
        make_sites.main(design_path, tmp / "pub.json", tmp / "sealed.json", False, study_seed=930000 + rep)
        forecast.main(design_path, tmp / "pub.json", tmp / "fc.json")
        score.main(design_path, tmp / "pub.json", tmp / "fc.json", tmp / "sealed.json", tmp / "score.json")
    s = json.load(open(tmp / "score.json"))
    verdicts[s["verdict"][:19]] = verdicts.get(s["verdict"][:19], 0) + 1
    for k, v in s["checks"].items():
        checks[k] = checks.get(k, 0) + int(v)
    for f in "WIZ":
        for k in keys:
            inside["%s:%s" % (f, k)] = inside.get("%s:%s" % (f, k), 0) + int(s["families"][f][k]["inside"])
        r = s["families"][f]["candidate_at_one_speed_sites"]
        if r["n"]:
            ratio[f].append(r["chi2"] / r["n"])
        c = s["families"][f]["optical_ruler_control"]
        ratio.setdefault(f + ":control", []).append(c["chi2"] / c["n"])
    for v in s["sites"].values():
        c = calls[v["family"]]
        c["sites"] += 1
        c["resolved"] += int(v["resolved"])
        c["false"] += int(v["false_call"])
        if v["true_light_over_mechanical"] != 1.0:
            c["two_speed"] += 1
            c["two_speed_called"] += int(v["call_correct"])
out = {"replicates": n, "verdicts": verdicts, "checks_passed": checks, "inside_count": inside,
       "chi2_per_scored_target_mean": {k: float(np.mean(v)) for k, v in ratio.items()}, "light_calls": calls}
json.dump(out, open(out_path, "w"), indent=1)
print(json.dumps(out, indent=1))
