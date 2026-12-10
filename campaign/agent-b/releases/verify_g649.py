"""Agent B · verify a pushed revision of G649 (PROBE-0023, B227) in a fresh partial clone.

Usage: python3 verify_g649.py <commit sha> <empty checkout dir> > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the B226 and B227 lane checksum lists.  Standard library, plus NumPy for the post-score
sensitivity only.  Checks:
  the two lane checksum lists; the manifest row and archive hash; the study ZIP equals the study directory;
  every file frozen at the design freeze is the same blob now;
  Agent A's forecast record is the blob committed at 0b40d083, when no readings file and no score existed;
  the readings file is the blob of its transcription commit, at which no score existed;
  score.json is the blob of the scoring commit (scored once);
  the scorer rerun from the extracted ZIP reproduces score.json exactly, with the registered verdict;
  the rehearsal generator reproduces the four synthetic worlds, their scores and the coverage study;
  the post-score sensitivity is reproduced to 1e-9 and leaves the candidate's verdict as registered;
  every relative link of the new pages resolves.
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY, LANE, CID = sys.executable, "PROBE-0023", "G649"
BASE = "campaign/agent-b/probes/" + LANE
FREEZE, FORECAST, READINGS, SCORED = ("c7a9f8415c3182142d46aabd4d7f0492b88353ed", "0b40d083a09b167a3d3c400c75a0f69fb031db59",
                                      "07bd727a5940a820ab23ea1b3057181360e50a51", "06fdbfcd79db5e6bbb1010f968252413eb1232a2")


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


def fetch(rev):
    run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", rev], checkout)


def close(a, b, tol=1e-9):
    if isinstance(a, dict):
        return isinstance(b, dict) and a.keys() == b.keys() and all(close(a[k], b[k], tol) for k in a)
    if isinstance(a, list):
        return isinstance(b, list) and len(a) == len(b) and all(close(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, float) or isinstance(b, float):
        return abs(a - b) <= tol * max(1.0, abs(a), abs(b))
    return a == b


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases"], checkout)
fetch(sha)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "checks": {}, "study": {}}
assert out["commit"] == sha
c, s = out["checks"], out["study"]
lines = []
for g in ("B226", "B227"):
    lines += [l.split(None, 1) for l in (checkout / ("campaign/agent-b/releases/%s.sha256" % g)).read_text().splitlines() if l.strip()]
canonical = sorted({"/".join(name.strip().split("/")[:2]) for _, name in lines if name.strip().startswith("experiments/")})
run(["git", "sparse-checkout", "add"] + canonical, checkout)
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
c["new_files_are_listed"] = all(any(name.strip() == n for _, name in lines) for n in ("campaign/agent-b/archives/%s.zip" % LANE, "experiments/%s/README.md" % CID,
                                                                                         "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_g649.py"))
rows = []
for g in ("B226", "B227"):
    rows += list(csv.DictReader(open(checkout / ("campaign/releases/%s.csv" % g))))
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["manifest_archive_hashes_of_agent_b_rows"] = all(digest(checkout / r["archive"]) == r["archive_sha256"] for r in rows if r["owner"] == "Agent B" and r["archive"].endswith(".zip"))
row = {r["lane_id"]: r for r in rows}[LANE]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
S = checkout / BASE
s["manifest_row"] = (row["canonical_id"], row["batch"], row["owner"], row["scoped_freeze"], row["public_forecast"], row["scoped_score"]) == (CID, "B227", "Agent B", FREEZE, FORECAST, SCORED)
s["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
now = blobs("HEAD", [BASE])
for rev in (FREEZE, FORECAST, READINGS, SCORED):
    fetch(rev)
frozen = blobs(FREEZE, [BASE + "/" + p for p in ("protocol.md", "score.py", "inputs/register.json", "rehearsal")])
s["unchanged_since_design_freeze"], s["files_frozen"] = bool(frozen) and all(now.get(k) == v for k, v in frozen.items()), len(frozen)
s["no_reading_or_score_at_the_freeze"] = BASE + "/inputs/readings.json" not in blobs(FREEZE, [BASE]) and BASE + "/score.json" not in blobs(FREEZE, [BASE])
at_forecast = blobs(FORECAST, [BASE])
peer = BASE + "/peer/agent-a-forecast.json"
s["agent_a_forecast_is_the_blob_recorded_before_transcription"] = at_forecast.get(peer) is not None and at_forecast.get(peer) == now.get(peer)
s["no_reading_or_score_when_the_forecast_was_recorded"] = BASE + "/inputs/readings.json" not in at_forecast and BASE + "/score.json" not in at_forecast
at_readings = blobs(READINGS, [BASE])
rd = BASE + "/inputs/readings.json"
s["readings_are_the_blob_of_the_transcription_commit"] = at_readings.get(rd) is not None and at_readings.get(rd) == now.get(rd)
s["no_score_existed_at_transcription"] = BASE + "/score.json" not in at_readings
at_score = blobs(SCORED, [BASE])
s["score_is_the_blob_of_the_scoring_commit"] = at_score.get(BASE + "/score.json") is not None and at_score.get(BASE + "/score.json") == now.get(BASE + "/score.json")
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / LANE
s["archive_equals_study_directory"] = all((S / n[len(LANE) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist()) and len(archive.namelist()) == len(now)
run([PY, "score.py", "inputs/register.json", "inputs/readings.json", str(work / "score.json")], z)
s["score_identical"] = (work / "score.json").read_bytes() == (z / "score.json").read_bytes()
score = json.load(open(work / "score.json"))
s["verdict"] = score["verdict"]
s["verdict_as_registered"] = score["verdict"].startswith("FAIL-TRANSFER: 1 of 10 scored readings beyond the family limit (CAVITY-1950-STANFORD")
s["all_ten_scored"] = score["scored"] == 10 and not score["not_read"]
run([PY, "rehearsal/make_synthetic.py", "inputs/register.json", str(work / "reh")], z)
made = sorted(p.name for p in (work / "reh").iterdir())
s["rehearsal_files_identical"] = len(made) == 9 and all((work / "reh" / n).read_bytes() == (z / "rehearsal" / n).read_bytes() for n in made)
run([PY, "post-score/sensitivity.py", "inputs/register.json", "inputs/readings.json", str(work / "sens.json")], z)
sens = json.load(open(work / "sens.json"))
s["post_score_sensitivity_reproduced"] = close(sens, json.load(open(z / "post-score/sensitivity.json")))
s["post_score_candidate_z_within_limit_in_every_case"] = all(abs(v["candidate_z_of_SHUTTER-1950"]) < score["family_limit_99_for_ten"] for v in sens["cases"].values())
s["largest_abs_z"], s["beyond_limit"] = score["candidate"]["largest_abs_z"], score["candidate"]["beyond_limit"]

bad = []
pages = ["campaign/agent-b/releases/B227-open-group.md", "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md"]
for page in pages:
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"], c["pages_checked"] = bad, len(pages)
ok = all(v for v in c.values() if isinstance(v, bool)) and not bad and all(v for v in s.values() if isinstance(v, bool))
import numpy
out["environment"] = {"python": sys.version.split()[0], "numpy": numpy.__version__}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
