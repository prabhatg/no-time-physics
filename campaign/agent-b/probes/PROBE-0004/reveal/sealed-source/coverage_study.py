"""Agent B · PROBE-0004 · pre-freeze coverage study with throwaway seeds (no scored data).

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
import make_launches
import score

tmp = pathlib.Path(tempfile.mkdtemp())
rows, checks, verdicts = [], {}, {}
det = {"W": [0, 0], "I": [0, 0], "Z": [0, 0]}
false_calls = 0
for rep in range(n):
    with contextlib.redirect_stdout(io.StringIO()):
        make_launches.main(design_path, tmp / "pub.json", tmp / "sealed.json", False, study_seed=910000 + rep)
        forecast.main(design_path, tmp / "pub.json", tmp / "fc.json")
        score.main(design_path, tmp / "pub.json", tmp / "fc.json", tmp / "sealed.json", tmp / "score.json")
    s = json.load(open(tmp / "score.json"))
    verdicts[s["verdict"][:19]] = verdicts.get(s["verdict"][:19], 0) + 1
    for k, v in s["checks"].items():
        checks[k] = checks.get(k, 0) + int(v)
    rows.append([s["families"][f][r]["chi2"] for f in ("W", "I", "Z") for r in ("candidate_conditioned", "rank3_timing_only", "diag_index")]
                + [s["records_additive"][k]["chi2"] for k in ("single_or_none", "double_additive", "double_compressed")])
    for c in s["additivity_calls"]:
        if c["gain"] < 1:
            det[c["family"]][1] += 1
            det[c["family"]][0] += int(c["call"] == "shorter")
        false_calls += int(c["false_call"])
rows = np.array(rows)
names = ["%s:%s" % (f, r) for f in ("W", "I", "Z") for r in ("candidate", "rank3", "diag")] + ["records:single_or_none", "records:double_additive", "records:double_compressed"]
out = {"replicates": n, "verdicts": verdicts, "checks_passed": checks,
       "chi2_mean": dict(zip(names, rows.mean(axis=0).tolist())), "chi2_q99": dict(zip(names, np.quantile(rows, 0.99, axis=0).tolist())),
       "chi2_min": dict(zip(names, rows.min(axis=0).tolist())),
       "compressed_benches_detected": {f: {"called": v[0], "of": v[1]} for f, v in det.items()}, "false_calls": false_calls, "benches_total": 18 * n}
json.dump(out, open(out_path, "w"), indent=1)
print(json.dumps(out, indent=1))
