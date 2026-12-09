"""Agent B · verify a pushed revision of T582 (PROBE-0003) in a fresh partial clone.

Usage: python3 verify_t582.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifest
and experiments/T582.  Then
  1. verifies release checksums, the manifest's archive hash and the sealed-file commitments
  2. checks Agent A's salted commitment against the revealed bytes
  3. validates relative links of the pages added for T582
  4. extracts the study ZIP into a new directory and reruns the chain from the ZIP contents
--mode exact    apparatus, derivation, predictor and scorer are rerun; every regenerated file must equal the
                committed one (supported runtime in environment.txt)
--mode bounded  (default) derivation and scorer are rerun; verdict, checks and every inside/outside decision
                must be identical and chi-square statistics must agree within 5 %
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY = sys.executable
P3 = "campaign/agent-b/probes/PROBE-0003"


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode:
        sys.exit("FAILED %s\n%s" % (" ".join(map(str, cmd)), r.stdout))
    return r.stdout


def digest(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases", "experiments/T582", "experiments/G641"], checkout)
run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", sha], checkout)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "mode": mode, "checks": {}}
assert out["commit"] == sha
c = out["checks"]
lines = [l.split(None, 1) for l in (checkout / "campaign/agent-b/releases/B222.sha256").read_text().splitlines() if l.strip()]
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
row = [r for r in csv.DictReader(open(checkout / "campaign/releases/B222.csv")) if r["canonical_id"] == "T582"][0]
c["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
com = json.load(open(checkout / P3 / "commitments.json"))
s2 = com["stage_2_after_acquisition"]
c["sealed_commitments"] = (digest(checkout / P3 / "reveal/sealed-source.tar.gz") == com["stage_1_design_freeze"]["sealed_source_tar_gz"]["sha256"]
                           and all(digest(checkout / P3 / "reveal" / f) == s2[k]["sha256"] for f, k in (("hidden-settings.json", "hidden_settings_json"), ("forecast.json", "forecast_json"),
                                                                                                    ("outcomes.json", "outcomes_json"), ("ledger.npz", "ledger_npz")))
                           and all(digest(checkout / P3 / "prediction-inputs" / k) == v for k, v in s2["public_inputs"].items()))
a = checkout / P3 / "reveal/agent-a"
peer = json.load(open(checkout / P3 / "peer/agent-a-score.json"))
c["agent_a_commitment"] = hashlib.sha256(b"no-time-physics/PROBE-0003/Agent-A/case-forecast/v1\x00" + (a / "salt-32.bin").read_bytes()
                                         + (a / "forecast.canonical.json").read_bytes()).hexdigest() == peer["commitment"]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
bad = []
for page in ("experiments/T582/README.md", "experiments/T582/result.md", P3 + "/result.md", P3 + "/protocol.md", "campaign/agent-b/releases/B222-open-group.md"):
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"] = bad
work = pathlib.Path(tempfile.mkdtemp())
zipfile.ZipFile(checkout / row["archive"]).extractall(work)
z = work / "PROBE-0003"
if mode == "exact":
    run([PY, "acquire_hold.py", "../../hidden-settings.json", "../../../design.json", str(work / "raw.json"), str(work / "sealed")], z / "reveal/sealed-source/apparatus")
    c["apparatus_reproduces_public_inputs"] = json.load(open(work / "raw.json")) == json.load(open(z / "prediction-inputs/raw-counts.json"))
    o1, o2 = json.load(open(work / "sealed/outcomes.json")), json.load(open(z / "reveal/outcomes.json"))
    c["apparatus_reproduces_outcomes"] = o1["settings"] == o2["settings"]
    raw = str(work / "raw.json")
else:
    raw = "../prediction-inputs/raw-counts.json"
run([PY, "derive_hold.py", raw, "../design.json", str(work / "derived.json"), str(work / "draws.npz")], z / "evaluator")
if mode == "exact":
    c["derived_inputs_identical"] = json.load(open(work / "derived.json")) == json.load(open(z / "prediction-inputs/derived-inputs.json"))
    run([PY, "predict_hold.py", str(work / "derived.json"), str(work / "draws.npz"), raw, str(work / "forecast.json")], z / "reveal/sealed-source/predictor")
    f1, f2 = json.load(open(work / "forecast.json")), json.load(open(z / "reveal/forecast.json"))
    c["forecast_identical_apart_from_salt"] = f1["models"] == f2["models"]
run([PY, "score_hold.py", "--raw", raw, "--derived", str(work / "derived.json"), "--draws", str(work / "draws.npz"), "--design", "../design.json",
     "--outcomes", "../reveal/outcomes.json", "--hidden", "../reveal/hidden-settings.json", "--out", str(work / "score.json"),
     "../reveal/forecast.json", "../reveal/agent-a/forecast.canonical.json"], z / "evaluator")
new, old = json.load(open(work / "score.json")), json.load(open(z / "score.json"))
both = dict(old["forecasts"], **peer["forecasts"])
c["verdict_and_checks_identical"] = new["verdict"] == old["verdict"] and new["checks"] == old["checks"]
c["decisions_identical"] = all(new["forecasts"][k][r]["inside"] == v[r]["inside"] for k, v in both.items() for r in v)
c["chi2_max_relative_difference"] = max(abs(new["forecasts"][k][r]["chi2"] / v[r]["chi2"] - 1) for k, v in both.items() for r in v)
if mode == "exact":
    c["score_json_identical"] = all(new[k] == old[k] for k in old if k != "forecasts") and all(new["forecasts"][k] == v for k, v in both.items())
ok = (c["release_checksums"] and c["manifest_archive_hash"] and c["sealed_commitments"] and c["agent_a_commitment"] and not bad
      and c["verdict_and_checks_identical"] and c["decisions_identical"] and c["chi2_max_relative_difference"] <= (0.0 if mode == "exact" else 0.05)
      and all(v for k, v in c.items() if k.endswith("identical") or k.startswith("apparatus") or k.startswith("forecast_identical")))
import numpy, scipy
out["environment"] = {"python": sys.version.split()[0], "numpy": numpy.__version__, "scipy": scipy.__version__}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
