"""Agent B · PROBE-0005 · pre-freeze coverage study with throwaway seeds (no scored data).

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
ratio, checks, verdicts = [], {}, {}
calls = {f: {"off_called": 0, "off": 0, "false": 0, "resolved": 0, "sites": 0} for f in "RMN"}
drive = {"correct": 0, "sites": 0}
rule_inside = {}
for rep in range(n):
    with contextlib.redirect_stdout(io.StringIO()):
        make_sites.main(design_path, tmp / "pub.json", tmp / "sealed.json", False, study_seed=920000 + rep)
        forecast.main(design_path, tmp / "pub.json", tmp / "fc.json")
        score.main(design_path, tmp / "pub.json", tmp / "fc.json", tmp / "sealed.json", tmp / "score.json")
    s = json.load(open(tmp / "score.json"))
    verdicts[s["verdict"][:19]] = verdicts.get(s["verdict"][:19], 0) + 1
    for k, v in s["checks"].items():
        checks[k] = checks.get(k, 0) + int(v)
    ratio.append([s["families"][f]["candidate_hyperbolic"]["chi2"] / s["families"][f]["candidate_hyperbolic"]["n"] for f in "RMN"])
    for f in "RMN":
        for r in ("candidate_hyperbolic", "newtonian", "supplied_c", "supplied_c_at_sites_with_c_1", "supplied_c_at_sites_with_c_off", "records_unchanged_drive", "records_after_drive_change"):
            rule_inside["%s:%s" % (f, r)] = rule_inside.get("%s:%s" % (f, r), 0) + int(s["families"][f][r]["inside"])
    for v in s["sites"].values():
        c = calls[v["family"]]
        c["sites"] += 1
        c["resolved"] += int(v["c_resolved"])
        c["false"] += int(v["c_false_call"])
        if v["true_c"] != 1.0:
            c["off"] += 1
            c["off_called"] += int(v["c_call_correct"])
        drive["sites"] += 1
        drive["correct"] += int(v["drive_call_correct"])
ratio = np.array(ratio)
out = {"replicates": n, "verdicts": verdicts, "checks_passed": checks, "candidate_chi2_per_scored_launch_mean": dict(zip("RMN", ratio.mean(axis=0).tolist())),
       "candidate_chi2_per_scored_launch_max": dict(zip("RMN", ratio.max(axis=0).tolist())), "rule_inside_count": rule_inside, "c_calls": calls, "drive_calls": drive}
json.dump(out, open(out_path, "w"), indent=1)
print(json.dumps(out, indent=1))
