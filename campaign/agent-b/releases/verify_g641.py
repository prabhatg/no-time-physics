"""Agent B · verify a pushed revision of G641 (PROBE-0004) in a fresh partial clone.

Usage: python3 verify_g641.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifest
and experiments/G641.  Then
  1. verifies release checksums, the manifest's archive hash and the sealed-file commitments
  2. checks Agent A's salted commitment against the revealed bytes, when they are present
  3. validates relative links of the pages added for G641
  4. extracts the study ZIP into a new directory and reruns generator (from the revealed seed), forecast rules
     and scorer from the ZIP contents
--mode exact    every regenerated file must equal the committed one (supported runtime in environment.txt)
--mode bounded  (default) verdict, checks, region decisions and additivity calls must be identical; chi-square
                statistics must agree within 1e-6 on W and I and 1e-3 on Z
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY = sys.executable
P4 = "campaign/agent-b/probes/PROBE-0004"
DOMAIN = b"no-time-physics/PROBE-0004/Agent-A/stage-forecast/v1\x00"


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
row = [r for r in csv.DictReader(open(checkout / "campaign/releases/B222.csv")) if r["canonical_id"] == "G641"][0]
c["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
com = json.load(open(checkout / P4 / "commitments.json"))
s2 = com["stage_2_after_acquisition"]
c["sealed_commitments"] = (digest(checkout / P4 / "reveal/sealed-source.tar.gz") == com["stage_1_design_freeze"]["sealed_source_tar_gz"]["sha256"]
                           and digest(checkout / P4 / "reveal/sealed-truth-and-stage.json") == s2["sealed_truth_and_stage_json"]["sha256"]
                           and all(digest(checkout / P4 / k) == v for k, v in s2["public_inputs"].items()))
peer_path = checkout / P4 / "peer/agent-a-score.json"
peers = []
if peer_path.exists():
    peer = json.load(open(peer_path))
    a = checkout / P4 / "reveal/agent-a"
    c["agent_a_commitment"] = hashlib.sha256(DOMAIN + (a / peer["salt_file"]).read_bytes() + (a / peer["forecast_file"]).read_bytes()).hexdigest() == peer["commitment"]
    peers = ["reveal/agent-a/" + peer["scored_file"]]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
bad = []
for page in ("experiments/G641/README.md", "experiments/G641/result.md", P4 + "/result.md", P4 + "/protocol.md", P4 + "/inputs/README.md", "campaign/agent-b/releases/B222-open-group.md"):
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"] = bad
work = pathlib.Path(tempfile.mkdtemp())
zipfile.ZipFile(checkout / row["archive"]).extractall(work)
z = work / "PROBE-0004"
seed = json.load(open(z / "reveal/sealed-truth-and-stage.json"))["seed"]
run([PY, "reveal/sealed-source/make_launches.py", "design.json", str(work / "pub.json"), str(work / "sealed.json"), "--seed", seed], z)
s_new, s_old = json.load(open(work / "sealed.json")), json.load(open(z / "reveal/sealed-truth-and-stage.json"))
c["generator_reproduces_inputs"] = json.load(open(work / "pub.json")) == json.load(open(z / "inputs/optical-and-launch-records.json"))
c["generator_reproduces_stage_ledger"] = s_new["families"] == s_old["families"] and s_new["stage"] == s_old["stage"]
run([PY, "forecast.py", "design.json", str(work / "pub.json"), str(work / "fc.json")], z)
if mode == "exact":
    c["forecasts_identical"] = json.load(open(work / "fc.json")) == json.load(open(z / "forecasts.json"))
run([PY, "score.py", "design.json", str(work / "pub.json"), str(work / "fc.json"), str(work / "sealed.json"), str(work / "score.json")] + peers, z)
new, old = json.load(open(work / "score.json")), json.load(open(z / "score.json"))
rules = ("candidate_conditioned", "rank3_timing_only", "diag_index")
c["verdict_and_checks_identical"] = new["verdict"] == old["verdict"] and new["checks"] == old["checks"]
c["decisions_identical"] = all(new["families"][f][r]["inside"] == old["families"][f][r]["inside"] for f in "WIZ" for r in rules)
c["calls_identical"] = [x["call"] for x in new["additivity_calls"]] == [x["call"] for x in old["additivity_calls"]]
rel = {f: max(abs(new["families"][f][r]["chi2"] / old["families"][f][r]["chi2"] - 1) for r in rules) for f in "WIZ"}
c["chi2_max_relative_difference"] = rel
if peers:
    c["peer_score_identical" if mode == "exact" else "peer_decisions_identical"] = all(
        (new["peers"][n][f] == v[f]) if mode == "exact" else (new["peers"][n][f]["inside"] == v[f]["inside"]) for n, v in peer["peers"].items() for f in v)
if mode == "exact":
    c["score_json_identical"] = all(new[k] == old[k] for k in old if k != "peers")
ok = (c["release_checksums"] and c["manifest_archive_hash"] and c["sealed_commitments"] and c.get("agent_a_commitment", True) and not bad
      and c["generator_reproduces_inputs"] and c["generator_reproduces_stage_ledger"] and c["verdict_and_checks_identical"] and c["decisions_identical"] and c["calls_identical"]
      and (max(rel.values()) == 0.0 if mode == "exact" else (max(rel["W"], rel["I"]) <= 1e-6 and rel["Z"] <= 1e-3))
      and all(v for k, v in c.items() if k.endswith("identical")))
import numpy, scipy
out["environment"] = {"python": sys.version.split()[0], "numpy": numpy.__version__, "scipy": scipy.__version__}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
