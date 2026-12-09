"""Agent B · verify a pushed revision of G645 (PROBE-0007) in a fresh partial clone.

Usage: python3 verify_g645.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifest and
the canonical folders named in the lane checksum list (read after checkout, so a later row cannot be missed).  Verifies the lane checksums, the manifest's archive hash, the
sealed-file commitments and the hash of Agent A's forecast file; validates relative links; extracts the study
ZIP into a new directory and reruns the generator from the revealed seed, the forecast rules and the scorer.
--mode exact    regenerated inputs, forecasts and score must equal the committed ones (runtime in environment.txt)
--mode bounded  (default) verdict, checks, region decisions, calls, resolved flags and counts identical; chi-square
                within 2e-3, the bound used for G644.  Agent B measured a largest relative chi-square difference of
                2.9e-6 on NumPy 2.3.5, SciPy 1.17.1; the mechanical fit is the G644 fit, for which Agent A measured
                1.2e-4 on Python 3.12.16
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY = sys.executable
P5 = "campaign/agent-b/probes/PROBE-0007"


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode:
        sys.exit("FAILED %s\n%s" % (" ".join(map(str, cmd)), r.stdout))
    return r.stdout


def digest(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases"], checkout)
run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", sha], checkout)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "mode": mode, "checks": {}}
assert out["commit"] == sha
c = out["checks"]
lines = [l.split(None, 1) for l in (checkout / "campaign/agent-b/releases/B223.sha256").read_text().splitlines() if l.strip()]
# the checksum list names the canonical folders of every Agent B row in the group; check out exactly those
canonical = sorted({"/".join(name.strip().split("/")[:2]) for _, name in lines if name.strip().startswith("experiments/")})
run(["git", "sparse-checkout", "add"] + canonical, checkout)
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
row = [r for r in csv.DictReader(open(checkout / "campaign/releases/B223.csv")) if r["canonical_id"] == "G645"][0]
c["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
com = json.load(open(checkout / P5 / "commitments.json"))
s2 = com["stage_2_after_acquisition"]
c["sealed_commitments"] = (digest(checkout / P5 / "reveal/sealed-source.tar.gz") == com["stage_1_design_freeze"]["sealed_source_tar_gz"]["sha256"]
                           and digest(checkout / P5 / "reveal/sealed-truth-and-stage.json") == s2["sealed_truth_and_stage_json"]["sha256"]
                           and all(digest(checkout / P5 / k) == v for k, v in s2["public_inputs"].items()))
peer = json.load(open(checkout / P5 / "peer/agent-a-score.json"))
c["agent_a_forecast_hash"] = digest(checkout / P5 / "reveal/agent-a" / peer["forecast_file"]) == peer["sha256"]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
bad = []
for page in ("experiments/G645/README.md", "experiments/G645/result.md", P5 + "/result.md", P5 + "/protocol.md", P5 + "/inputs/README.md", "campaign/agent-b/releases/B223-open-group.md",
             "campaign/agent-b/verification/LAW-0025-routes/README.md", "campaign/agent-b/verification/LAW-0026-prereveal/README.md"):
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"] = bad
work = pathlib.Path(tempfile.mkdtemp())
zipfile.ZipFile(checkout / row["archive"]).extractall(work)
z = work / "PROBE-0007"
seed = json.load(open(z / "reveal/sealed-truth-and-stage.json"))["seed"]
run([PY, "reveal/sealed-source/make_sites.py", "design.json", str(work / "pub.json"), str(work / "sealed.json"), "--seed", seed], z)
s_new, s_old = json.load(open(work / "sealed.json")), json.load(open(z / "reveal/sealed-truth-and-stage.json"))
c["generator_reproduces_inputs"] = json.load(open(work / "pub.json")) == json.load(open(z / "inputs/site-records.json"))
c["generator_reproduces_stage_ledger"] = all(s_new[k] == s_old[k] for k in s_old if k != "salt") and set(s_new) == set(s_old)
run([PY, "forecast.py", "design.json", str(work / "pub.json"), str(work / "fc.json")], z)
if mode == "exact":
    c["forecasts_identical"] = json.load(open(work / "fc.json")) == json.load(open(z / "forecasts.json"))
run([PY, "score.py", "design.json", str(work / "pub.json"), str(work / "fc.json"), str(work / "sealed.json"), str(work / "score.json"), "reveal/agent-a/" + peer["forecast_file"]], z)
new, old = json.load(open(work / "score.json")), json.load(open(z / "score.json"))
c["verdict_and_checks_identical"] = new["verdict"] == old["verdict"] and new["checks"] == old["checks"]
SUB = ("all", "one_speed_sites", "two_speed_sites")
c["decisions_identical"] = all(new["families"][f][r]["inside"] == v["inside"] and new["families"][f][r]["n"] == v["n"] for f in "WIZ" for r, v in old["families"][f].items()) and all(
    new["peers"][n][f][s]["inside"] == v[f][s]["inside"] and new["peers"][n][f][s]["n"] == v[f][s]["n"] for n, v in old["peers"].items() for f in v for s in SUB)
c["calls_identical"] = all(new["sites"][k][q] == v[q] for k, v in old["sites"].items() for q in ("light_call", "resolved", "call_correct", "false_call")) and all(
    new["peers"][n][f]["calls"] == v[f]["calls"] for n, v in old["peers"].items() for f in v)
c["counts_identical"] = new["counts"] == old["counts"]
rel = max([abs(new["families"][f][r]["chi2"] / v["chi2"] - 1) for f in "WIZ" for r, v in old["families"][f].items() if v["chi2"] > 0]
          + [abs(new["peers"][n][f][s]["chi2"] / v[f][s]["chi2"] - 1) for n, v in old["peers"].items() for f in v for s in SUB])
c["chi2_max_relative_difference"] = rel
if mode == "exact":
    c["score_json_identical"] = new == old
ok = (c["release_checksums"] and c["manifest_archive_hash"] and c["sealed_commitments"] and c["agent_a_forecast_hash"] and not bad and c["generator_reproduces_inputs"]
      and c["generator_reproduces_stage_ledger"] and c["verdict_and_checks_identical"] and c["decisions_identical"] and c["calls_identical"]
      and rel <= (0.0 if mode == "exact" else 2e-3) and all(v for k, v in c.items() if k.endswith("identical")))
import numpy, scipy
out["environment"] = {"python": sys.version.split()[0], "numpy": numpy.__version__, "scipy": scipy.__version__}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
