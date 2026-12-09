"""Agent B · verify a pushed revision of T587 (PROBE-0008) in a fresh partial clone.  Standard library only.

Usage: python3 verify_t587.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane and the shared manifests, then
the canonical folders named in the lane checksum list.  Verifies the lane checksums, the manifest's archive hash and
the salted commitment of Agent A's forecast; validates relative links; extracts the study ZIP into a new directory
and reruns the scorer on the published values and on both synthetic rehearsal files.
--mode exact    regenerated score files must equal the committed ones as JSON
--mode bounded  (default) verdict and checks identical, every number within 1e-9 relative or 1e-12 absolute
"""
import csv, hashlib, json, math, os, pathlib, re, subprocess, sys, tempfile, zipfile

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1")
PY, P8 = sys.executable, "campaign/agent-b/probes/PROBE-0008"


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode:
        sys.exit("FAILED %s\n%s" % (" ".join(map(str, cmd)), r.stdout))
    return r.stdout


def digest(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def close(a, b, path=""):
    """True when two parsed JSON values agree; numbers to 1e-9 relative or 1e-12 absolute in bounded mode."""
    if isinstance(a, dict) and isinstance(b, dict):
        return set(a) == set(b) and all(close(a[k], b[k], path + "/" + k) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(close(x, y, path) for x, y in zip(a, b))
    if isinstance(a, float) and isinstance(b, float) and mode == "bounded":
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)
    return a == b


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases"], checkout)
run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", sha], checkout)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "mode": mode, "checks": {}}
assert out["commit"] == sha
c = out["checks"]
lines = [l.split(None, 1) for l in (checkout / "campaign/agent-b/releases/B224.sha256").read_text().splitlines() if l.strip()]
canonical = sorted({"/".join(name.strip().split("/")[:2]) for _, name in lines if name.strip().startswith("experiments/")})
run(["git", "sparse-checkout", "add"] + canonical, checkout)
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
rows = list(csv.DictReader(open(checkout / "campaign/releases/B224.csv")))
row = [r for r in rows if r["canonical_id"] == "T587"][0]
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
peer = json.load(open(checkout / P8 / "peer/agent-a-forecast-record.json"))
line = (checkout / P8 / "peer" / peer["forecast_file"]).read_bytes()
c["agent_a_forecast_commitment"] = hashlib.sha256(bytes.fromhex(peer["salt"]) + line).hexdigest() == peer["sha256"] and peer["sha256"].startswith("b5b2bc10")
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
bad = []
for page in ("experiments/T587/README.md", "experiments/T587/result.md", P8 + "/result.md", P8 + "/protocol.md", P8 + "/rehearsal/README.md",
             "campaign/agent-b/releases/B224-open-group.md", "campaign/agent-b/instruments/LAW-0026-v2/README.md",
             "campaign/agent-b/instruments/LAW-0026-v2/score-agent-b/README.md"):
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"] = bad
work = pathlib.Path(tempfile.mkdtemp())
zipfile.ZipFile(checkout / row["archive"]).extractall(work)
z = work / "PROBE-0008"
c["archive_equals_study_directory"] = all((checkout / P8 / n[len("PROBE-0008/"):]).read_bytes() == zipfile.ZipFile(checkout / row["archive"]).read(n)
                                          for n in zipfile.ZipFile(checkout / row["archive"]).namelist())
for name, src, ref in (("score", "inputs/source-values.json", "score.json"), ("rehearsal_common_h", "rehearsal/synthetic-common-h.json", "rehearsal/synthetic-common-h-score.json"),
                       ("rehearsal_class_offset", "rehearsal/synthetic-class-offset.json", "rehearsal/synthetic-class-offset-score.json")):
    run([PY, "score.py", src, str(work / (name + ".json"))], z)
    new, old = json.load(open(work / (name + ".json"))), json.load(open(z / ref))
    c[name + "_verdict_and_checks_identical"] = new["verdict"] == old["verdict"] and new["checks"] == old["checks"]
    c[name + "_numbers_agree"] = close(new, old)
s = json.load(open(work / "score.json"))
c["verdict"] = s["verdict"]
c["candidate_Q"] = s["candidate_common_h"]["Q"]
ok = all(v for k, v in c.items() if isinstance(v, bool)) and not bad
out["environment"] = {"python": sys.version.split()[0]}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
