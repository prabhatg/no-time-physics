"""Agent B · verify a pushed revision of T591 (PROBE-0010) in a fresh partial clone.  Standard library only.

Usage: python3 verify_t591.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane and the shared manifests, then
the canonical folders named in the lane checksum list.  Verifies the lane checksums, the manifest's archive hash and
the salted commitment of Agent A's forecast; checks that every file frozen at the design freeze is unchanged and that
no held-out table existed in the study at the freeze; checks the transcription against the two differences the
reports state themselves; validates relative links; extracts the study ZIP into a new directory and reruns the
scorer on the published tables and on the three synthetic rehearsal files.
--mode exact    regenerated score files must equal the committed ones as JSON
--mode bounded  (default) verdict identical, every number within 1e-9 relative or 1e-12 absolute
"""
import csv, hashlib, json, math, os, pathlib, re, subprocess, sys, tempfile, zipfile

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1")
PY, P10 = sys.executable, "campaign/agent-b/probes/PROBE-0010"
REPORTED_NRC_MINUS_PTB = {"CCM.M-K8.2021": 0.050, "CCM.M-K8.2024": 0.028}        # mg, stated in the final reports


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode:
        sys.exit("FAILED %s\n%s" % (" ".join(map(str, cmd)), r.stdout))
    return r.stdout


def digest(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def blobs(rev, paths):
    out = {}
    for l in run(["git", "ls-tree", "-r", rev, "--"] + paths, checkout).splitlines():
        meta, name = l.split("\t", 1)
        out[name] = meta.split()[2]
    return out


def close(a, b):
    """True when two parsed JSON values agree; numbers to 1e-9 relative or 1e-12 absolute in bounded mode."""
    if isinstance(a, dict) and isinstance(b, dict):
        return set(a) == set(b) and all(close(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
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
row = [r for r in rows if r["canonical_id"] == "T591"][0]
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
S = checkout / P10
peer = json.load(open(S / "peer/agent-a-forecast-record.json"))
line = (S / "peer" / peer["forecast_file"]).read_bytes()
c["agent_a_forecast_commitment"] = hashlib.sha256(bytes.fromhex(peer["salt"]) + line).hexdigest() == peer["sha256"] and peer["sha256"].startswith("a2b56515")
c["agent_a_forecast_names_the_freeze"] = json.loads(line)["B_freeze"] == row["scoped_freeze"]
run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", row["scoped_freeze"]], checkout)
frozen = [P10 + "/" + p for p in ("protocol.md", "score.py", "inputs/calibration.json", "rehearsal")]
then = blobs(row["scoped_freeze"], frozen)
c["unchanged_since_design_freeze"] = bool(then) and then == blobs("HEAD", frozen)
c["files_frozen_at_design_freeze"] = len(then)
c["no_held_out_table_at_the_freeze"] = P10 + "/inputs/comparisons.json" not in blobs(row["scoped_freeze"], [P10])
comp = json.load(open(S / "inputs/comparisons.json"))["comparisons"]
c["transcription_matches_reported_differences"] = all(
    abs(comp[k]["participants"]["NRC"]["deviation_mg"] - comp[k]["participants"]["PTB"]["deviation_mg"] - v) < 0.0006 for k, v in REPORTED_NRC_MINUS_PTB.items())
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
bad = []
for page in ("experiments/T591/README.md", "experiments/T591/result.md", P10 + "/result.md", P10 + "/protocol.md", P10 + "/rehearsal/README.md",
             "campaign/agent-b/releases/B224-open-group.md"):
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"] = bad
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / "PROBE-0010"
c["archive_equals_study_directory"] = (all((S / n[len("PROBE-0010/"):]).read_bytes() == archive.read(n) for n in archive.namelist())
                                       and len(archive.namelist()) == len(blobs("HEAD", [P10])))
for name, src, ref in (("score", "inputs/comparisons.json", "score.json"), ("rehearsal_gap_persists", "rehearsal/synthetic-gap-persists.json", "rehearsal/synthetic-gap-persists-score.json"),
                       ("rehearsal_one_kilogram", "rehearsal/synthetic-one-kilogram.json", "rehearsal/synthetic-one-kilogram-score.json"),
                       ("rehearsal_half_gap", "rehearsal/synthetic-half-gap.json", "rehearsal/synthetic-half-gap-score.json")):
    run([PY, "score.py", "inputs/calibration.json", src, str(work / (name + ".json"))], z)
    new, old = json.load(open(work / (name + ".json"))), json.load(open(z / ref))
    c[name + "_verdict_identical"] = new["verdict"] == old["verdict"]
    c[name + "_numbers_agree"] = close(new, old)
c["verdict"] = json.load(open(work / "score.json"))["verdict"]
ok = all(v for k, v in c.items() if isinstance(v, bool)) and not bad
out["environment"] = {"python": sys.version.split()[0]}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
