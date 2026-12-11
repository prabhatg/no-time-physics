"""Agent B · verify a pushed revision of T623 (PROBE-0032, B233) in a fresh partial clone.

Usage: python3 verify_t623.py <commit sha> <empty checkout dir> [--mode exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the B226 to B233 lane checksum lists.  Standard library only.  Checks:
  the eight lane checksum lists; the manifest row and archive hash; the study ZIP equals the study directory;
  every file frozen at the design freeze, with the forecast file, is the same blob now, and no admission,
    transcription, reading or score existed then;
  at the commit of the corrected stage 1 graph the admissions existed and no transcription, helper or reading did,
    and the admissions are the same blob now;
  the transcriptions, the helper and the reading file are the blobs of the stage 2 commit, at which no score existed;
  the score is the blob of the scoring commit (scored once);
  the study's own replay from the extracted ZIP holds;
  the verdict of record is as published and K is the structural count fixed in the admissions; one rubidium row is
    redone with decimal arithmetic from the transcriptions; every relative link of the new pages resolves.
With --mode exact the rehearsal is rerun and its tallies compared.
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
exact = "--mode" in sys.argv and sys.argv[sys.argv.index("--mode") + 1] == "exact"
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY, LANE, CID, BATCH = sys.executable, "PROBE-0032", "T623", "B233"
BASE = "campaign/agent-b/probes/" + LANE
FREEZE, STAGE1, READINGS, SCORED = ("d924fc1dfa89f2b8b7deb7525d546314fd96903a", "320b57331675c09c4121b7ac62c98b6a8dcb1197",
                                    "d14b3419c21efe079ddeec8ad438848ba59d3413", "46b28e7bc9cef5e053fe60232c28fa452f89c413")
GROUPS = ("B226", "B227", "B228", "B229", "B230", "B231", "B232", "B233")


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
                                                                                         "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_t623.py"))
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
later = ["/inputs/admissions.json", "/inputs/transcriptions.json", "/transcribe.py", "/inputs/readings.json", "/score.json"]
s["no_admission_reading_or_score_at_the_freeze"] = not any(BASE + n in at_freeze for n in later)
at_stage1 = blobs(STAGE1, [BASE])
s["admissions_before_any_transcription"] = BASE + later[0] in at_stage1 and not any(BASE + n in at_stage1 for n in later[1:])
s["admissions_unchanged_since_the_corrected_graph"] = at_stage1.get(BASE + later[0]) == now.get(BASE + later[0])
at_readings = blobs(READINGS, [BASE])
s["transcriptions_helper_and_readings_are_the_blobs_of_stage_2"] = all(at_readings.get(BASE + n) is not None and at_readings.get(BASE + n) == now.get(BASE + n) for n in later[1:4])
s["no_score_existed_at_stage_2"] = not any(BASE + n in at_readings for n in later[4:])
at_score = blobs(SCORED, [BASE])
s["scores_are_the_blobs_of_the_scoring_commit"] = all(at_score.get(BASE + n) is not None and at_score.get(BASE + n) == now.get(BASE + n) for n in later[4:])
s["peer_forecast_hash_recorded"] = "62982b3d9837dab68c6e933174155121084c6b92c83d298fd2fe4f8d1e57ea39" in (S / "forecasts.json").read_text()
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
s["verdict_as_published"] = score["verdict"] == "UNRESOLVED-INCOMPLETE: 3 identity rows in 1 interaction and 2 epoch classes; 0 cross-epoch pairs"
adm = json.load(open(z / "inputs/admissions.json"))
s["K_is_structural_and_as_admitted"] = score["K"] == 7 == adm["primary_graph"]["K"] and score["pairs"] == [] and adm["stage1_complete"] is True
s["three_rows_inside_four_without_a_value"] = (sorted(k for k, v in score["rows"].items() if v["identity"] == "inside") == ["K/Phalaborwa", "Rb/Kovdor", "Rb/Phalaborwa"]
                                               and sum(v["identity"] == "unscoreable" for v in score["rows"].values()) == 4)
from decimal import Decimal as D, getcontext
getcontext().prec = 50
tr = json.load(open(z / "inputs/transcriptions.json")); m = tr["rows"]["Rb/Phalaborwa"]["measurements"][0]
rock = D(str(m["constant_used_per_y"])) * D(str(m["age_My"][0])) / D(str(m["uranium_lead_age_My"][0]))          # implied constant per year
labs = [D(2).ln() / (D(str(e["half_life_Gy"][0])) * D(10) ** 9) if "half_life_Gy" in e else D(str(e["lambda_per_y"][0])) for e in tr["laboratory"]["Rb87"]]
f = sorted(float((rock / l).ln()) for l in labs); s["rubidium_phalaborwa_f_range_decimal"] = [f[0], f[-1]]
s["arithmetic_matches_the_score"] = abs(f[0] - score["rows"]["Rb/Phalaborwa"]["f_range"][0]) < 1e-9 and abs(f[-1] - score["rows"]["Rb/Phalaborwa"]["f_range"][1]) < 1e-9
ex = json.load(open(work / "replay" / "extras.json"))
s["sensitivities_as_published"] = ex["S2_uranium"]["all_ten_positive"] and ex["S2_uranium"]["contrasts_beyond_local_limit"] == [] and ex["S3_rhenium"]["all_variants_inside_local_limit"] == 55
if exact:
    run([PY, "rehearsal/make_synthetic.py", str(work / "reh")], z)
    made, old = json.load(open(work / "reh" / "summary.json")), json.load(open(z / "rehearsal/out/summary.json"))
    s["rehearsal_reproduced"] = close(made, old, 1e-9)
bad = []
pages = ["campaign/agent-b/releases/%s-open-group.md" % BATCH, "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md",
         BASE + "/first-design/claim-draft-issue-173.md", BASE + "/rehearsal/README.md", "campaign/agent-b/reviews/sector-review.md"]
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
