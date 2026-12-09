"""Agent B · verify a pushed revision of the B221 release in a fresh partial clone.

Usage: python3 verify_public.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Fetches the single commit from GitHub with a blob filter, checks out only Agent B's lane, the shared
manifest, the group pages and the two canonical folders, then
  1. verifies the committed bytes: release checksums, manifest and archive hashes, sealed-file commitments
  2. validates every relative link against the full tree
  3. extracts each study ZIP into a new directory and reruns the frozen scorers from the ZIP contents

--mode exact    regenerated JSON must equal the committed JSON (supported runtime in environment.txt)
--mode bounded  (default) verdicts, inside/outside decisions, registered checks and pair decisions must be
                identical; scored statistics must agree within the tolerances in TOL below
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

TOL = {"probe1_chi2_relative": 0.05, "probe1_observed_absolute": 1e-9,
       "probe2_span_absolute_W_I": 1e-6, "probe2_se_relative_W_I": 1e-4,
       "probe2_chi2_relative_W_I": 1e-4, "probe2_chi2_relative_Z": 5e-2}
args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY = sys.executable


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode:
        raise RuntimeError("%s\n%s" % (cmd, r.stdout[-2000:]))
    return r.stdout.strip()


def close(a, b, rel=0.0, absolute=0.0):
    return abs(a - b) <= absolute + rel * abs(b)


git = lambda *a: run(["git", *a], checkout)
git("init", "-q")
git("remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git")
git("config", "remote.origin.promisor", "true")
git("config", "remote.origin.partialclonefilter", "blob:none")
git("fetch", "--depth=1", "--filter=blob:none", "origin", sha)
git("sparse-checkout", "init", "--no-cone")
git("sparse-checkout", "set", "--no-cone", "/campaign/agent-b/", "/campaign/releases/", "/docs/evidence.md", "/docs/evidence_B221.md",
    "/docs/B221.md", "/docs/theory-after-B221.md", "/experiments/T578/", "/experiments/G640/")
git("checkout", "--detach", "FETCH_HEAD")
assert git("rev-parse", "HEAD") == sha
tree = set(git("ls-tree", "-r", "--name-only", "HEAD").splitlines())
import numpy, scipy
out = {"revision": sha, "mode": mode, "runtime": {"python": sys.version.split()[0], "numpy": numpy.__version__, "scipy": scipy.__version__},
       "tolerances": TOL if mode == "bounded" else "exact JSON equality", "checks": {}}
dig = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

# 1. committed bytes
run(["sha256sum", "-c", "campaign/agent-b/releases/B221.sha256"], checkout)
out["checks"]["release_checksums"] = True
rows = list(csv.DictReader((checkout / "campaign/releases/B221.csv").open()))
for row in rows:
    assert dig(checkout / row["archive"]) == row["archive_sha256"], row["lane_id"]
    for name in ("result.md", "README.md"):
        assert (checkout / "experiments" / row["canonical_id"] / name).exists()
    assert (checkout / "campaign/agent-b/probes" / row["lane_id"] / "figure.svg").exists()
out["checks"]["manifest_rows"] = {r["lane_id"]: r["canonical_id"] for r in rows}

# 2. relative links against the complete tree
bad = []
for rel_path in ("docs/evidence.md", "docs/evidence_B221.md", "docs/B221.md", "docs/theory-after-B221.md", "experiments/T578/result.md",
                 "experiments/G640/result.md", "campaign/agent-b/RESUME.md", "campaign/agent-b/coordination.md",
                 "campaign/agent-b/probes/PROBE-0001/result.md", "campaign/agent-b/probes/PROBE-0002/result.md"):
    path = checkout / rel_path
    for value in re.findall(r"\]\(([^ )]+)\)", path.read_text()):
        if value.startswith(("http://", "https://", "#", "mailto:")):
            continue
        rel = os.path.normpath(os.path.join(path.parent.relative_to(checkout), value.split("#", 1)[0]))
        if rel not in tree and not any(k.startswith(rel.rstrip("/") + "/") for k in tree):
            bad.append("%s -> %s" % (rel_path, value))
assert not bad, bad
out["checks"]["relative_links"] = True

# 3. replay each study from its ZIP in a new directory
work = pathlib.Path(tempfile.mkdtemp(prefix="agent-b-replay-"))
for row in rows:
    zipfile.ZipFile(checkout / row["archive"]).extractall(work)

p1 = work / "PROBE-0001"
c = json.load(open(p1 / "commitments.json"))
assert dig(p1 / "reveal/sealed-source.tar.gz") == c["stage_1_design_freeze"]["sealed_source_tar_gz"]["sha256"]
for name, key in (("hidden-settings.json", "hidden_settings_json"), ("forecast.json", "forecast_json"), ("outcomes.json", "outcomes_json"), ("ledger.npz", "ledger_npz")):
    assert dig(p1 / "reveal" / name) == c["stage_2_after_acquisition"][key]["sha256"], name
run([PY, "score.py", "--raw", "../prediction-inputs/raw-counts.json", "--derived", "../prediction-inputs/derived-inputs.json",
     "--draws", "../prediction-inputs/derived-draws.npz", "--design", "../design.json", "--outcomes", "../reveal/outcomes.json",
     "--hidden", "../reveal/hidden-settings.json", "--out", str(work / "p1-score.json"), "../reveal/forecast.json",
     "../reveal/agent-a/primary-forecast.json", "../reveal/agent-a/sublevel-forecast.json"], p1 / "evaluator")
new, old = json.load(open(work / "p1-score.json")), json.load(open(p1 / "score.json"))
if mode == "exact":
    assert new == old
    worst = 0.0
else:
    assert new["verdict"] == old["verdict"] and new["member_of_label"] == old["member_of_label"]
    worst = 0.0
    for key, ref in old["forecasts"].items():
        got = new["forecasts"][key]
        assert got["inside_joint_99"] == ref["inside_joint_99"] and got["uncertainty_target_met"] == ref["uncertainty_target_met"], key
        assert close(got["joint_chi2"], ref["joint_chi2"], rel=TOL["probe1_chi2_relative"]), key
        worst = max(worst, abs(got["joint_chi2"] / ref["joint_chi2"] - 1))
        if "quadrature" in ref:
            assert got["quadrature"]["inside_joint_99"] == ref["quadrature"]["inside_joint_99"], key
            assert close(got["quadrature"]["joint_chi2"], ref["quadrature"]["joint_chi2"], rel=TOL["probe1_chi2_relative"]), key
            worst = max(worst, abs(got["quadrature"]["joint_chi2"] / ref["quadrature"]["joint_chi2"] - 1))
    for lab in old["labels"]:
        for field in ("dark", "one_recoil", "dark_and_one", "dark_quadrature"):
            assert close(new["observed"][lab][field], old["observed"][lab][field], absolute=TOL["probe1_observed_absolute"]), (lab, field)
    for name, ref in old["challenge"].items():
        if "pass" in ref:
            assert new["challenge"][name]["pass"] == ref["pass"], name
out["checks"]["PROBE-0001"] = {"commitments": True, "verdict": new["verdict"], "decisions_identical": True,
                               "largest_relative_chi2_difference": worst,
                               "registered_chi2": {k: round(v["joint_chi2"], 2) for k, v in new["forecasts"].items()}}

p2 = work / "PROBE-0002"
c2 = json.load(open(p2 / "commitments.json"))
assert dig(p2 / "reveal/sealed-truth-and-stage.json") == c2["stage_2_after_issue"]["sealed_truth_and_stage_json"]["sha256"]
assert dig(p2 / "forecasts.json") == c2["stage_2_after_issue"]["public"]["forecasts.json"]
run([PY, "rules.py", "design.json", "inputs/optical-records.json", str(work / "p2-forecasts.json")], p2)
run([PY, "score.py", "design.json", "forecasts.json", "reveal/sealed-truth-and-stage.json", str(work / "p2-score-committed-forecasts.json")], p2)
run([PY, "score.py", "design.json", str(work / "p2-forecasts.json"), "reveal/sealed-truth-and-stage.json", str(work / "p2-score-regenerated.json")], p2)
f_new, f_old = json.load(open(work / "p2-forecasts.json")), json.load(open(p2 / "forecasts.json"))
s_old = json.load(open(p2 / "score.json"))
s_a, s_b = json.load(open(work / "p2-score-committed-forecasts.json")), json.load(open(work / "p2-score-regenerated.json"))
span_diff = {}
if mode == "exact":
    assert f_new == f_old and s_a == s_old and s_b == s_old
else:
    for fam in "WIZ":
        worst_span = 0.0
        for bench, ref in f_old["families"][fam].items():
            got = f_new["families"][fam][bench]
            for name in ("candidate_conditioned", "rank3_timing_only", "diag_index"):
                assert got["rules"][name]["absolute_span_resolved"] == ref["rules"][name]["absolute_span_resolved"], (bench, name)
                if fam != "Z":
                    for a, b in zip(got["rules"][name]["span"], ref["rules"][name]["span"]):
                        assert close(a, b, absolute=TOL["probe2_span_absolute_W_I"]), (bench, name)
                    for a, b in zip(got["rules"][name]["se"], ref["rules"][name]["se"]):
                        assert close(a, b, rel=TOL["probe2_se_relative_W_I"]), (bench, name)
            worst_span = max(worst_span, max(abs(a - b) for a, b in zip(got["rules"]["candidate_conditioned"]["span"], ref["rules"]["candidate_conditioned"]["span"])))
        span_diff[fam] = worst_span
    for s in (s_a, s_b):
        assert s["verdict"] == s_old["verdict"] and s["candidate_checks"] == s_old["candidate_checks"]
        for fam in "WIZ":
            for name, ref in s_old["families"][fam]["rules"].items():
                got = s["families"][fam]["rules"][name]
                for field in ("inside_joint_99", "benches_resolved", "pairs_called", "pairs_called_wrong"):
                    assert got[field] == ref[field], (fam, name, field)
                rel = TOL["probe2_chi2_relative_Z"] if fam == "Z" else TOL["probe2_chi2_relative_W_I"]
                assert close(got["joint_chi2"], ref["joint_chi2"], rel=rel), (fam, name)
            g, g_ref = s["families"][fam]["g597_two_colour"], s_old["families"][fam]["g597_two_colour"]
            assert g["misses_above_tolerance"] == g_ref["misses_above_tolerance"] and g["benches_identified"] == g_ref["benches_identified"]
            assert s["families"][fam]["positivity_bracket_contains_stage"] == s_old["families"][fam]["positivity_bracket_contains_stage"]
out["checks"]["PROBE-0002"] = {"commitments": True, "verdict": s_b["verdict"], "checks_and_pair_decisions_identical": True,
                               "largest_candidate_span_difference": span_diff,
                               "candidate_chi2": {f: round(s_b["families"][f]["rules"]["candidate_conditioned"]["joint_chi2"], 1) for f in "WIZ"}}
out["all_passed"] = True
print(json.dumps(out, indent=1))
