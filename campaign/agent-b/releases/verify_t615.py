"""Agent B · verify a pushed revision of T615 (PROBE-0028, B231) in a fresh partial clone.

Usage: python3 verify_t615.py <commit sha> <empty checkout dir> [--mode exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the B226 to B231 lane checksum lists.  Standard library only.  Checks:
  the six lane checksum lists; the manifest row and archive hash; the study ZIP equals the study directory;
  every file frozen at the design freeze, with both forecasts, is the same blob now, and no mapping, transcription,
    reading or score existed then;
  at the commit that closed stage 1 the helper and the mappings existed and no transcription or reading did, and the
    helper is the same blob now;
  the transcriptions and the three reading sets are the blobs of the stage 2 commit, at which no score existed;
  the three score files are the blobs of the scoring commit (scored once);
  the study's own replay from the extracted ZIP holds (byte for byte on Python 3.12 or later, value by value to
    1e-9 on earlier interpreters);
  the verdict, the counts and the closest reading are as published; that reading is redone with decimal arithmetic;
  every relative link of the new pages resolves.
With --mode exact the rehearsal (13 worlds, 400 draws each) is rerun and its tallies compared.
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
exact = "--mode" in sys.argv and sys.argv[sys.argv.index("--mode") + 1] == "exact"
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY, LANE, CID, BATCH = sys.executable, "PROBE-0028", "T615", "B231"
BASE = "campaign/agent-b/probes/" + LANE
FREEZE, STAGE1, READINGS, SCORED = ("a16390b70d1098d9b0f980f92b1da49a25b6d6d8", "cbd91eb1f97e7b9dbfbf6a8cf3998fdfe2ad9d1e",
                                    "11cdf40df0fe5c3aee1f48566ad0c9fea6231b8d", "c23debb623851dac9672999f2ead0b5e3ea5840c")
GROUPS = ("B226", "B227", "B228", "B229", "B230", "B231")
SETS = ("readings.json", "readings-provisional.json", "readings-silica-absolute.json")
SCORES = ("score.json", "score-provisional.json", "score-silica-absolute.json")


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
                                                                                         "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_t615.py"))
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
s["both_forecasts_and_the_peer_review_in_the_freeze"] = BASE + "/forecasts.json" in at_freeze and BASE + "/peer/agent-a-prefreeze.json" in at_freeze
later = ["/inputs/mappings.json", "/inputs/transcriptions.json", "/inputs/transcribe.py"] + ["/inputs/" + n for n in SETS] + ["/" + n for n in SCORES]
s["no_mapping_reading_or_score_at_the_freeze"] = not any(BASE + n in at_freeze for n in later)
at_stage1 = blobs(STAGE1, [BASE])
s["helper_and_mappings_before_any_transcription"] = (BASE + "/inputs/transcribe.py" in at_stage1 and BASE + "/inputs/mappings.json" in at_stage1
                                                     and not any(BASE + n in at_stage1 for n in later[1:2] + later[3:]))
s["helper_unchanged_since_stage_1"] = at_stage1.get(BASE + "/inputs/transcribe.py") == now.get(BASE + "/inputs/transcribe.py")
s["mappings_unchanged_since_stage_1"] = at_stage1.get(BASE + "/inputs/mappings.json") == now.get(BASE + "/inputs/mappings.json")
at_readings = blobs(READINGS, [BASE])
s["transcriptions_and_readings_are_the_blobs_of_stage_2"] = all(at_readings.get(BASE + "/inputs/" + n) is not None and at_readings.get(BASE + "/inputs/" + n) == now.get(BASE + "/inputs/" + n)
                                                                 for n in ("transcriptions.json",) + SETS)
s["no_score_existed_at_stage_2"] = not any(BASE + "/" + n in at_readings for n in SCORES)
at_score = blobs(SCORED, [BASE])
s["scores_are_the_blobs_of_the_scoring_commit"] = all(at_score.get(BASE + "/" + n) is not None and at_score.get(BASE + "/" + n) == now.get(BASE + "/" + n) for n in SCORES)
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / LANE
s["archive_equals_study_directory"] = all((S / n[len(LANE) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist()) and len(archive.namelist()) == len(now)
log = run([PY, "post-score/replay.py", str(work / "replay")], z, ok_codes=(0, 1))
s["study_replay_from_the_archive"] = log.strip().endswith("ALL HOLD")
s["study_replay_lines_holding"] = log.count("HOLDS")
s["study_replay_byte_identical_scores"] = log.count("(byte-identical)") if sys.version_info >= (3, 12) else "not expected before Python 3.12"
score = json.load(open(work / "replay" / "score.json")); kept = json.load(open(z / "score.json"))
s["score_reproduced"] = close(score, kept)
s["verdict"] = score["verdict"]
s["verdict_as_published"] = score["verdict"] == "PASS: none of 8 scoreable primary readings beyond the limit"
s["eight_scoreable_of_eleven_registered"] = score["primary_scoreable"] == 8 and score["primary_registered"] == 11 and sorted(score["unscoreable"]) == ["D1", "D4", "R1"]
s["two_classes_both_sensitive"] = score["classes"] == ["F", "R"] and score["classes_sensitive_to_both_controls"] == ["F", "R"]
s["closest_reading"] = max(((abs(v["z"]), k) for k, v in score["readings"].items() if v.get("primary") and v.get("scoreable")))[1]
s["closest_is_the_1977_ring"] = s["closest_reading"] == "D3"
s["one_kappa"] = [score["fits"]["one_kappa"]["kappa"], score["fits"]["one_kappa"]["sigma"]]
s["other_sets"] = {n: json.load(open(work / "replay" / n))["verdict"] for n in SCORES[1:]}
s["all_three_sets_pass"] = all(v.startswith("PASS") for v in s["other_sets"].values()) and s["verdict_as_published"]
s["without_the_rods_is_incomplete"] = score["sensitivity"]["leave_one_apparatus_out"]["rods-1920"]["verdict"].startswith("UNRESOLVED-INCOMPLETE")
from decimal import Decimal as D, getcontext
getcontext().prec = 50
def n_dec(lam):
    l2 = lam * lam
    v = (1 + D("0.6961663") * l2 / (l2 - D("0.0684043") ** 2) + D("0.4079426") * l2 / (l2 - D("0.1162414") ** 2) + D("0.8974794") * l2 / (l2 - D("9.896161") ** 2)).sqrt()
    s2 = 1 / l2
    air = 1 + D("1e-8") * (D("8342.13") + D("2406030") / (D(130) - s2) + D("15997") / (D("38.9") - s2)) * D("288.15") / D("293.15")
    return v * air
lam, h = D("0.6328"), D("0.0001")
n = n_dec(lam); d = lam * (n_dec(lam * (1 + h)) - n_dec(lam * (1 - h))) / (2 * h * lam)
A = n * n - 1 - n * d
tr = json.load(open(z / "inputs/transcriptions.json"))["D3"]
a_e, rms, a_lo = D(str(tr["alpha_e"])), D(str(tr["rms"])), D(str(tr["alpha_Lo"]))
sig = ((A * rms / a_lo) ** 2 + (D("1.05e-5") * 2 * n) ** 2).sqrt()
z_dec = (A * a_e / a_lo - A) / sig
s["closest_reading_z_decimal"], s["own_lorentz_value_from_the_calibration"] = float(z_dec), float(1 - 1 / (n * n) - d / n)
s["arithmetic_matches_the_score"] = abs(float(z_dec) - score["readings"]["D3"]["z"]) < 1e-6 and abs(float(z_dec) - 2.89) < 0.005
if exact:
    run([PY, "rehearsal/make_synthetic.py", str(work / "reh"), "400"], z)
    made, old = json.load(open(work / "reh" / "summary.json")), json.load(open(z / "rehearsal/out/summary.json"))
    s["rehearsal_reproduced"] = close(made, old, 1e-9)
bad = []
pages = ["campaign/agent-b/releases/%s-open-group.md" % BATCH, "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md",
         BASE + "/first-design/README.md", BASE + "/rehearsal/README.md", BASE + "/inputs/mapping-notes.md", "campaign/agent-b/reviews/first-principles-directions.md",
         "campaign/agent-b/reviews/sector-review.md"]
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
