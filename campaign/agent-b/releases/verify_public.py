"""Agent B · verify a pushed revision of the B221 release in a fresh partial clone.

Usage: python3 verify_public.py <commit sha> <empty checkout dir> > replay.json

Fetches the single commit from GitHub with a blob filter, checks out only Agent B's lane, the
group pages and the two canonical folders, then: checks the release checksums, validates every
relative link against the full tree, extracts each study ZIP into a new directory and reruns the
frozen scorers from the ZIP contents, and compares with the committed scores.
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")


def run(args, cwd):
    r = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode:
        raise RuntimeError("%s\n%s" % (args, r.stdout[-2000:]))
    return r.stdout.strip()


git = lambda *a: run(["git", *a], checkout)
git("init", "-q")
git("remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git")
git("config", "remote.origin.promisor", "true")
git("config", "remote.origin.partialclonefilter", "blob:none")
git("fetch", "--depth=1", "--filter=blob:none", "origin", sha)
git("sparse-checkout", "init", "--no-cone")
git("sparse-checkout", "set", "--no-cone", "/campaign/agent-b/", "/campaign/releases/", "/docs/evidence.md", "/docs/B221.md", "/docs/theory-after-B221.md",
    "/experiments/T578/", "/experiments/G640/")
git("checkout", "--detach", "FETCH_HEAD")
assert git("rev-parse", "HEAD") == sha
tree = set(git("ls-tree", "-r", "--name-only", "HEAD").splitlines())
out = {"revision": sha, "checks": {}}

# 1. checksums
run(["sha256sum", "-c", "campaign/agent-b/releases/B221.sha256"], checkout)
out["checks"]["release_checksums"] = True

# 2. manifest and archive hashes
rows = list(csv.DictReader((checkout / "campaign/releases/B221.csv").open()))
for row in rows:
    digest = hashlib.sha256((checkout / row["archive"]).read_bytes()).hexdigest()
    assert digest == row["archive_sha256"], row["lane_id"]
    assert (checkout / "experiments" / row["canonical_id"] / "result.md").exists()
out["checks"]["manifest_rows"] = {r["lane_id"]: r["canonical_id"] for r in rows}

# 3. relative links against the complete tree
bad = []
for path in [checkout / p for p in ("docs/evidence.md", "docs/B221.md", "docs/theory-after-B221.md", "experiments/T578/result.md",
                                     "experiments/G640/result.md", "campaign/agent-b/RESUME.md", "campaign/agent-b/coordination.md")]:
    for value in re.findall(r"\]\(([^ )]+)\)", path.read_text()):
        if value.startswith(("http://", "https://", "#", "mailto:")):
            continue
        rel = os.path.normpath(os.path.join(path.parent.relative_to(checkout), value.split("#", 1)[0]))
        if rel not in tree and not any(k.startswith(rel.rstrip("/") + "/") for k in tree):
            bad.append("%s -> %s" % (path.relative_to(checkout), value))
assert not bad, bad
out["checks"]["relative_links"] = True

# 4. replay each study from its ZIP in a new directory
work = pathlib.Path(tempfile.mkdtemp(prefix="agent-b-replay-"))
for row in rows:
    zipfile.ZipFile(checkout / row["archive"]).extractall(work)
p1 = work / "PROBE-0001"
run(["python3", "score.py", "--raw", "../prediction-inputs/raw-counts.json", "--derived", "../prediction-inputs/derived-inputs.json",
     "--draws", "../prediction-inputs/derived-draws.npz", "--design", "../design.json", "--outcomes", "../reveal/outcomes.json",
     "--hidden", "../reveal/hidden-settings.json", "--out", str(work / "p1-score.json"), "../reveal/forecast.json",
     "../reveal/agent-a/primary-forecast.json", "../reveal/agent-a/sublevel-forecast.json"], p1 / "evaluator")
a, b = json.load(open(work / "p1-score.json")), json.load(open(p1 / "score.json"))
assert a == b
out["checks"]["PROBE-0001"] = {"score_identical": True, "verdict": a["verdict"],
                               "registered_chi2": {k: round(v["joint_chi2"], 2) for k, v in a["forecasts"].items()}}
c = json.load(open(p1 / "commitments.json"))
dig = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
assert dig(p1 / "reveal/sealed-source.tar.gz") == c["stage_1_design_freeze"]["sealed_source_tar_gz"]["sha256"]
for name, key in (("hidden-settings.json", "hidden_settings_json"), ("forecast.json", "forecast_json"), ("outcomes.json", "outcomes_json"), ("ledger.npz", "ledger_npz")):
    assert dig(p1 / "reveal" / name) == c["stage_2_after_acquisition"][key]["sha256"], name
out["checks"]["PROBE-0001"]["commitments"] = True
p2 = work / "PROBE-0002"
run(["python3", "rules.py", "design.json", "inputs/optical-records.json", str(work / "p2-forecasts.json")], p2)
run(["python3", "score.py", "design.json", "forecasts.json", "reveal/sealed-truth-and-stage.json", str(work / "p2-score.json")], p2)
assert json.load(open(work / "p2-forecasts.json")) == json.load(open(p2 / "forecasts.json"))
s2 = json.load(open(work / "p2-score.json"))
assert s2 == json.load(open(p2 / "score.json"))
c2 = json.load(open(p2 / "commitments.json"))
assert dig(p2 / "reveal/sealed-truth-and-stage.json") == c2["stage_2_after_issue"]["sealed_truth_and_stage_json"]["sha256"]
out["checks"]["PROBE-0002"] = {"forecasts_identical": True, "score_identical": True, "verdict": s2["verdict"], "commitments": True,
                               "candidate_chi2": {f: round(s2["families"][f]["rules"]["candidate_conditioned"]["joint_chi2"], 1) for f in "WIZ"}}
out["all_passed"] = True
print(json.dumps(out, indent=1))
