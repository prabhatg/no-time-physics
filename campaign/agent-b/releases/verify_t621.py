"""Agent B · verify a pushed revision of T621 (PROBE-0030, B232) in a fresh partial clone.

Usage: python3 verify_t621.py <commit sha> <empty checkout dir> [--mode exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the B226 to B232 lane checksum lists.  Standard library only.  Checks:
  the seven lane checksum lists; the manifest row and archive hash; the study ZIP equals the study directory;
  every file frozen at the design freeze, with the forecast file, is the same blob now, and no admission,
    transcription, reading or score existed then;
  at the commit that closed stage 1 the admissions existed and no transcription, helper or reading did, and the
    admissions are the same blob now;
  the transcriptions, the helper and both reading files are the blobs of the stage 2 commit, at which no score existed;
  both scores are the blobs of the scoring commit (scored once);
  the study's own replay from the extracted ZIP holds;
  the verdict, the states and the counts are as published; the two extreme variants are redone with decimal
    arithmetic from the transcriptions; every relative link of the new pages resolves.
With --mode exact the rehearsal is rerun and its tallies compared.
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
exact = "--mode" in sys.argv and sys.argv[sys.argv.index("--mode") + 1] == "exact"
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY, LANE, CID, BATCH = sys.executable, "PROBE-0030", "T621", "B232"
BASE = "campaign/agent-b/probes/" + LANE
FREEZE, STAGE1, READINGS, SCORED = ("52ef9be4ddc4844b83f784dd14a12b503cd3b08b", "8f415a26dcf53a851c46407d44099ddbe77c6015",
                                    "729ca8490d9d99913da940c10b8c73be8b094f0d", "3e529d4622f2692923c80fd0f3baf4d4210eca99")
GROUPS = ("B226", "B227", "B228", "B229", "B230", "B231", "B232")


def run(cmd, cwd, ok_codes=(0,)):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode not in ok_codes:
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
for g in GROUPS:
    lines += [l.split(None, 1) for l in (checkout / ("campaign/agent-b/releases/%s.sha256" % g)).read_text().splitlines() if l.strip()]
canonical = sorted({"/".join(name.strip().split("/")[:2]) for _, name in lines if name.strip().startswith("experiments/")})
run(["git", "sparse-checkout", "add"] + canonical, checkout)
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
c["new_files_are_listed"] = all(any(name.strip() == n for _, name in lines) for n in ("campaign/agent-b/archives/%s.zip" % LANE, "experiments/%s/README.md" % CID,
                                                                                         "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_t621.py"))
rows = []
for g in GROUPS:
    rows += list(csv.DictReader(open(checkout / ("campaign/releases/%s.csv" % g))))
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["manifest_archive_hashes_of_agent_b_rows"] = all(digest(checkout / r["archive"]) == r["archive_sha256"] for r in rows if r["owner"] == "Agent B" and r["archive"].endswith(".zip"))
row = {r["lane_id"]: r for r in rows}[LANE]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
S = checkout / BASE
s["manifest_row"] = (row["canonical_id"], row["batch"], row["owner"], row["scoped_freeze"], row["public_forecast"], row["scoped_score"]) == (CID, BATCH, "Agent B", FREEZE, FREEZE, SCORED)
s["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
now = blobs("HEAD", [BASE])
for rev in (FREEZE, STAGE1, READINGS, SCORED):
    fetch(rev)
at_freeze = blobs(FREEZE, [BASE])
s["unchanged_since_design_freeze"], s["files_frozen"] = bool(at_freeze) and all(now.get(k) == v for k, v in at_freeze.items()), len(at_freeze)
s["scorer_design_register_protocol_and_forecasts_in_the_freeze"] = all(BASE + n in at_freeze for n in ("/score.py", "/design.json", "/inputs/register.json", "/protocol.md", "/forecasts.json"))
later = ["/inputs/admissions.json", "/inputs/transcriptions.json", "/transcribe.py", "/inputs/readings.json", "/inputs/readings-s3-main-only.json", "/score.json", "/score-s3-main-only.json"]
s["no_admission_reading_or_score_at_the_freeze"] = not any(BASE + n in at_freeze for n in later)
at_stage1 = blobs(STAGE1, [BASE])
s["admissions_before_any_transcription"] = BASE + later[0] in at_stage1 and not any(BASE + n in at_stage1 for n in later[1:])
s["admissions_unchanged_since_stage_1"] = at_stage1.get(BASE + later[0]) == now.get(BASE + later[0])
at_readings = blobs(READINGS, [BASE])
s["transcriptions_helper_and_readings_are_the_blobs_of_stage_2"] = all(at_readings.get(BASE + n) is not None and at_readings.get(BASE + n) == now.get(BASE + n) for n in later[1:5])
s["no_score_existed_at_stage_2"] = not any(BASE + n in at_readings for n in later[5:])
at_score = blobs(SCORED, [BASE])
s["scores_are_the_blobs_of_the_scoring_commit"] = all(at_score.get(BASE + n) is not None and at_score.get(BASE + n) == now.get(BASE + n) for n in later[5:])
s["peer_forecast_hash_recorded"] = "7d9015174450de9ec15517a6ceb19e2970f3453da3e7af267bdc7058e40d8d68" in (S / "post-freeze-notes.md").read_text()
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / LANE
s["archive_equals_study_directory"] = all((S / n[len(LANE) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist()) and len(archive.namelist()) == len(now)
log = run([PY, "post-score/replay.py", str(work / "replay")], z, ok_codes=(0, 1))
s["study_replay_from_the_archive"] = log.strip().endswith("ALL HOLD")
s["study_replay_lines_holding"] = log.count("HOLDS")
score = json.load(open(work / "replay" / "score.json")); kept = json.load(open(z / "score.json"))
s["score_reproduced"] = close(score, kept)
s["verdict"] = score["verdict"]
s["verdict_as_published"] = score["verdict"] == "UNRESOLVED-MODEL: 2 of 6 primary studies neither robustly inside nor outside"
s["states_as_published"] = ({k: v["state"] for k, v in score["studies"].items() if v["role"] == "primary" and v["scoreable"]}
                            == {"S1": "inside", "S2": "inside", "S3": "model-unresolved", "S4": "model-unresolved", "S5": "inside", "S8": "inside"})
s["none_robustly_outside_four_groups_one_unscoreable"] = score["robustly_outside"] == [] and len(score["groups"]) == 4 and score["unscoreable"] == ["S6"] and score["primary_registered"] == 7
s["other_reading_of_S3"] = json.load(open(work / "replay" / "score-s3-main-only.json"))["verdict"]
s["other_reading_is_also_unresolved_model"] = s["other_reading_of_S3"].startswith("UNRESOLVED-MODEL: 1 of 6")
from decimal import Decimal as D, getcontext
getcontext().prec = 50
tr = json.load(open(z / "inputs/transcriptions.json")); dz = json.load(open(z / "design.json"))["delta_myr"]
tm = D(str(tr["meteoritic"]["t_gyr"])); sm = (D(str(tr["meteoritic"]["sigma_measurement_gyr"])) ** 2 + (D(str(tr["meteoritic"]["half_life_term_2sigma_gyr"])) / 2) ** 2).sqrt()
def zdec(t, sig, cls):
    t, sig = D(str(t)), D(str(sig)); d, sd = D(str(dz[cls][0])) / 1000, D(str(dz[cls][1])) / 1000
    f = (t + d - tm) / tm; sf = (sig * sig + sd * sd + (sm * (t + d) / tm) ** 2).sqrt() / tm
    return float(f), float(f / sf)
hi = max(tr["S4"]["variants"], key=lambda v: v[1]); lo = min(tr["S3"]["variants"], key=lambda v: v[1])
s["highest_variant_f_and_z_decimal"], s["lowest_variant_f_and_z_decimal"] = zdec(hi[1], hi[2], "P"), zdec(lo[1], lo[2], "Z")
s["arithmetic_matches_the_score"] = (abs(s["highest_variant_f_and_z_decimal"][1] - score["studies"]["S4"]["z_range"][1]) < 1e-6
                                     and abs(s["lowest_variant_f_and_z_decimal"][1] - score["studies"]["S3"]["z_range"][0]) < 1e-6)
if exact:
    run([PY, "rehearsal/make_synthetic.py", str(work / "reh")], z)
    made, old = json.load(open(work / "reh" / "summary.json")), json.load(open(z / "rehearsal/out/summary.json"))
    s["rehearsal_reproduced"] = close(made, old, 1e-9)
bad = []
pages = ["campaign/agent-b/releases/%s-open-group.md" % BATCH, "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md",
         BASE + "/first-design/README.md", BASE + "/rehearsal/README.md", "campaign/agent-b/reviews/sector-review.md", "campaign/agent-b/reviews/ringdown-width-sketch.md"]
for page in pages:
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"], c["pages_checked"] = bad, len(pages)
ok = all(v for v in c.values() if isinstance(v, bool)) and not bad and all(v for v in s.values() if isinstance(v, bool))
out["environment"] = {"python": sys.version.split()[0], "mode": "exact" if exact else "bounded"}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
