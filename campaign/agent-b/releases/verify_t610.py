"""Agent B · verify a pushed revision of T610 (PROBE-0027, B230) in a fresh partial clone.

Usage: python3 verify_t610.py <commit sha> <empty checkout dir> [--mode exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests, Agent A's
peer folder for this study and the canonical folders named in the B226 to B230 lane checksum lists.  Standard library
only.  Checks:
  the five lane checksum lists; the manifest row and archive hash; the study ZIP equals the study directory;
  every file frozen at the design freeze is the same blob now, and nothing sealed, issued, forecast, revealed or scored
    existed then;
  the staged release, commit by commit: world and seed commitments and escrow (nothing issued); the four part
    commitments (nothing opened); ladder, trips and survey opened (no report, no reunion); Agent B's report commitments
    (reports not yet shown); Agent B's reports and Agent A's five commitments (no reunion, no world, no score); the
    reveal and the score.  At each step the files are the blobs of that commit and the later files are absent;
  every commitment against the opened and revealed files, computed here: world, both seeds, joint seed, four parts,
    Agent B's three reports, and Agent A's five reports as opened on main; Agent A's three primary reports equal
    Agent B's byte for byte;
  the study's own replay, run from the extracted ZIP: the four parts issued again from the revealed world and joint
    seed (CSV content byte for byte; compressed bytes depend on the zlib build), both procedures, the comparison, the
    scorer and the tables made after the score (byte for byte on Python 3.12 or later; every call and count equal and
    every number within 1e-9 on earlier interpreters);
  the registered verdict and counts in score.json;
  the fourteen rehearsal worlds are reproduced; with --mode exact, also the first 100 draws of the coverage study;
  every relative link of the new pages resolves.
"""
import csv, gzip, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
exact = "--mode" in sys.argv and sys.argv[sys.argv.index("--mode") + 1] == "exact"
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1", OPENBLAS_NUM_THREADS="1")
PY, LANE, CID = sys.executable, "PROBE-0027", "T610"
BASE = "campaign/agent-b/probes/" + LANE
PEER = "campaign/agent-a/peer/" + LANE
FREEZE, SEALING, PARTS, OPENED, COMMITTED, REPORTS, SCORED = (
    "ec9909cf888697586fc4f5264d5fc620635eded0", "20dc4c19f28d86aea84a0204e5e6d65831c2f427", "c7e55b69411c24bce70bdba6195c34f86f5aa03c",
    "3417e02edb3aa9c1420f83161f31e40d085ae15a", "56a7329b62eeb97cc2dc85feed4d99921a121369", "ebe8244ad5dd15e3873a4be6c9f594c2b762345f",
    "1cb1213f483741155f5693c559c5ec93434e2e03")
GROUPS = ("B226", "B227", "B228", "B229", "B230")


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode:
        sys.exit("FAILED %s\n%s" % (" ".join(map(str, cmd)), r.stdout))
    return r.stdout


def digest(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def salted(salt, path):
    return hashlib.sha256(salt.encode() + pathlib.Path(path).read_bytes()).hexdigest()


def blobs(rev, paths):
    out = {}
    for l in run(["git", "ls-tree", "-r", rev, "--"] + paths, checkout).splitlines():
        meta, name = l.split("\t", 1)
        out[name] = meta.split()[2]
    return out


def fetch(rev):
    run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", rev], checkout)


def same(now, then, names):
    return all(then.get(BASE + "/" + n) is not None and then.get(BASE + "/" + n) == now.get(BASE + "/" + n) for n in names)


def absent(then, prefixes):
    return not any(k.startswith(BASE + "/" + p) for k in then for p in prefixes)


def close(a, b, tol=1e-9):
    if isinstance(a, dict):
        return isinstance(b, dict) and a.keys() == b.keys() and all(close(a[k], b[k], tol) for k in a)
    if isinstance(a, list):
        return isinstance(b, list) and len(a) == len(b) and all(close(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, bool) or isinstance(b, bool) or a is None or b is None or isinstance(a, str) or isinstance(b, str):
        return a == b
    if isinstance(a, float) or isinstance(b, float):
        return abs(a - b) <= tol * max(1.0, abs(a), abs(b))
    return a == b


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases", PEER], checkout)
fetch(sha)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "mode": "exact" if exact else "default", "checks": {}, "study": {}}
assert out["commit"] == sha
c, s = out["checks"], out["study"]
lines = []
for g in GROUPS:
    lines += [l.split(None, 1) for l in (checkout / ("campaign/agent-b/releases/%s.sha256" % g)).read_text().splitlines() if l.strip()]
canonical = sorted({"/".join(name.strip().split("/")[:2]) for _, name in lines if name.strip().startswith("experiments/")})
run(["git", "sparse-checkout", "add"] + canonical, checkout)
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
c["new_files_are_listed"] = all(any(name.strip() == n for _, name in lines) for n in (
    "campaign/agent-b/archives/%s.zip" % LANE, "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_t610.py",
    "campaign/agent-b/releases/B230-open-group.md", "campaign/agent-b/reviews/central-rule-candidate.md", "campaign/agent-b/reviews/unified-map.md",
    "campaign/agent-b/reviews/sector-review.md", "campaign/agent-b/corrections/PROBE-0026-source-correction/README.md"))
rows = []
for g in GROUPS:
    rows += list(csv.DictReader(open(checkout / ("campaign/releases/%s.csv" % g))))
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["manifest_archive_hashes_of_agent_b_rows"] = all(digest(checkout / r["archive"]) == r["archive_sha256"] for r in rows if r["owner"] == "Agent B" and r["archive"].endswith(".zip"))
row = {r["lane_id"]: r for r in rows}[LANE]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
S = checkout / BASE
s["manifest_row"] = (row["canonical_id"], row["batch"], row["owner"], row["kind"], row["scoped_freeze"], row["public_forecast"], row["scoped_score"]) == (
    CID, "B230", "Agent B", "executed simulation", FREEZE, REPORTS, SCORED)
s["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
now = blobs("HEAD", [BASE])
for rev in (FREEZE, SEALING, PARTS, OPENED, COMMITTED, REPORTS, SCORED):
    fetch(rev)
LATER = ["sealing/", "escrow/", "issued/", "forecasts/", "reveal/", "score.json", "post-score/", "result.md", "figure.svg"]
at = blobs(FREEZE, [BASE])
s["unchanged_since_design_freeze"], s["files_frozen"] = bool(at) and all(now.get(k) == v for k, v in at.items()), len(at)
s["nothing_sealed_issued_forecast_or_scored_at_the_freeze"] = absent(at, LATER)
at = blobs(SEALING, [BASE])
s["world_and_seed_commitments_and_escrow_are_the_blobs_of_the_sealing_commit"] = same(now, at, ["sealing/world-commitment.json", "sealing/seed-b-commitment.json", "sealing/reporting-addendum.md", "escrow/vault.tar.enc"])
s["nothing_issued_at_the_sealing"] = absent(at, ["sealing/part-commitments.json", "sealing/forecast-commitments", "issued/", "forecasts/", "reveal/", "score.json"])
at = blobs(PARTS, [BASE])
s["part_commitments_are_the_blob_of_their_commit"] = same(now, at, ["sealing/part-commitments.json"])
s["no_part_opened_when_the_parts_were_committed"] = absent(at, ["sealing/forecast-commitments", "issued/", "forecasts/", "reveal/", "score.json"])
at = blobs(OPENED, [BASE])
s["opened_parts_are_the_blobs_of_their_commit"] = same(now, at, ["issued/ladder.csv.gz", "issued/trips.csv", "issued/survey.csv.gz", "issued/salts.json"])
s["no_report_or_reunion_when_the_parts_were_opened"] = absent(at, ["sealing/forecast-commitments", "forecasts/", "reveal/", "score.json"])
at = blobs(COMMITTED, [BASE])
s["report_commitments_are_the_blob_of_their_commit"] = same(now, at, ["sealing/forecast-commitments-agent-b.json"])
s["no_report_shown_when_they_were_committed"] = absent(at, ["forecasts/", "reveal/", "score.json"])
at = blobs(REPORTS, [BASE])
s["reports_and_agent_a_commitments_are_the_blobs_of_their_commit"] = same(now, at, ["forecasts/agent-b/energy.json", "forecasts/agent-b/count.json", "forecasts/agent-b/calls.json",
                                                                              "forecasts/agent-b/salts.json", "forecasts/agent-a-commitments.json"])
s["no_reunion_world_or_score_when_the_reports_were_opened"] = absent(at, ["reveal/", "score.json"])
at = blobs(SCORED, [BASE])
s["reveal_and_score_are_the_blobs_of_the_scoring_commit"] = same(now, at, ["score.json", "reveal/reunion.csv", "reveal/reunion-salt.json", "reveal/hidden.json", "reveal/hidden.salt",
                                                                       "reveal/seed-b.txt", "reveal/seed-a.txt", "reveal/joint-seed.txt", "reveal/escrow-key.txt"])

# commitments, computed here
J = lambda p: json.load(open(S / p))
T = lambda p: (S / p).read_text().strip()
s["world_matches_its_commitment"] = salted(T("reveal/hidden.salt"), S / "reveal/hidden.json") == J("sealing/world-commitment.json")["sha256"]
s["seed_b_matches_its_commitment"] = hashlib.sha256(T("reveal/seed-b.txt").encode()).hexdigest() == J("sealing/seed-b-commitment.json")["sha256"]
s["seed_a_sha256"] = hashlib.sha256(T("reveal/seed-a.txt").encode()).hexdigest()
s["seed_a_matches_the_hash_agent_a_posted"] = s["seed_a_sha256"].startswith("aee2cf87") and s["seed_a_sha256"].endswith("8b9f")
s["joint_seed_is_b_then_a"] = hashlib.sha256((T("reveal/seed-b.txt") + T("reveal/seed-a.txt")).encode()).hexdigest() == T("reveal/joint-seed.txt")
pc, ps = J("sealing/part-commitments.json"), dict(J("issued/salts.json")["salts"], **J("reveal/reunion-salt.json"))
part = dict(ladder="issued/ladder.csv.gz", trips="issued/trips.csv", survey="issued/survey.csv.gz", reunion="reveal/reunion.csv")
s["four_parts_match_their_commitments"] = all(salted(ps[k], S / v) == pc[k]["sha256"] for k, v in part.items())
fc, fs = J("sealing/forecast-commitments-agent-b.json"), J("forecasts/agent-b/salts.json")["salts"]
s["agent_b_reports_match_their_commitments"] = all(salted(fs[k], S / ("forecasts/agent-b/%s.json" % k)) == fc[k]["sha256"] for k in ("energy", "count", "calls"))
ac, asalt = J("forecasts/agent-a-commitments.json")["commitments"], json.load(open(checkout / PEER / "opening/salts.json"))
asalt = asalt.get("salts", asalt)
s["agent_a_reports_on_main_match_the_commitments_recorded_before_the_reveal"] = len(ac) == 5 and all(
    salted(asalt[k[:-5]], checkout / PEER / "opening" / k) == v for k, v in ac.items())
s["agent_a_primary_reports_equal_agent_b_byte_for_byte"] = all(
    (checkout / PEER / "opening" / ("%s.json" % k)).read_bytes() == (S / ("forecasts/agent-b/%s.json" % k)).read_bytes() for k in ("energy", "count", "calls"))
s["escrow_file_hash"] = digest(S / "escrow/vault.tar.enc") == "556b1a2bcbdefb2279a67da78a2813cb0020e618d7036e66823a4afb2321afa9"

# the study's own replay, from the ZIP
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / LANE
s["archive_equals_study_directory"] = all((S / n[len(LANE) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist()) and len(archive.namelist()) == len(now)
log = run([PY, "post-score/replay.py", str(work / "replay")], z)
s["study_replay_all_hold"] = log.strip().endswith("ALL HOLD") and "FAILS" not in log and "DIFFERENT" not in log
s["study_replay_lines"] = len(log.splitlines())
s["reissued_csv_content_identical"] = all(
    (gzip.decompress((work / "replay" / d / pathlib.Path(v).name).read_bytes()) == gzip.decompress((z / v).read_bytes())) if v.endswith(".gz")
    else (work / "replay" / d / pathlib.Path(v).name).read_bytes() == (z / v).read_bytes()
    for v, d in ((part["ladder"], "public"), (part["trips"], "public"), (part["survey"], "public"), (part["reunion"], "sealed")))
s["reissued_compressed_bytes_identical"] = all((work / "replay/public" / pathlib.Path(part[k]).name).read_bytes() == (z / part[k]).read_bytes() for k in ("ladder", "survey"))
score, kept = json.load(open(work / "replay/score.json")), json.load(open(z / "score.json"))
s["score_reproduced"] = close(score, kept)
s["score_identical_bytes"] = (work / "replay/score.json").read_bytes() == (z / "score.json").read_bytes() if sys.version_info >= (3, 12) else "not expected before Python 3.12"
f = score["forecast_checks"]
s["verdict"] = score["verdict"]
s["verdict_and_counts_as_registered"] = (score["verdict"] == "PASS" and score["calls_right"] and len(score["graded"]) == 13 and all(g["right"] for g in score["graded"].values())
                                         and (f["issued"], f["missing"], f["no_count_forecast"], f["count_right"], f["count_wrong_late"], f["count_wrong_other"], f["ledger_due"]) == (80, 0, 0, 65, 15, 0, 0))
s["bridge_called_fails_and_fails_in_the_sealed_world"] = all(score["graded"]["bridge_%s_%s" % (r, x)] == dict(called="FAILS", truth="FAILS", right=True) for r in ("grouped", "split") for x in "XY")
s["sealed_exponent"] = json.load(open(z / "reveal/hidden.json"))["lam"]

# rehearsal
run([PY, "rehearsal/run_worlds.py", str(work / "reh-inputs"), str(work / "reh")], z)
s["fourteen_rehearsal_worlds_reproduced"] = close(json.load(open(work / "reh/summary.json")), json.load(open(z / "rehearsal/worlds/summary.json")))
if exact:
    run([PY, "rehearsal/coverage.py", "100", "20000", str(work / "coverage.json")], z)
    cov, ref = json.load(open(work / "coverage.json")), json.load(open(z / "rehearsal/coverage-study.json"))
    s["coverage_first_100_draws"] = {"draws": cov["draws"], "all_calls_right": cov["all_calls_right"], "failures": [x["seed"] for x in cov["failures"]]}
    s["coverage_first_100_draws_agree_with_the_study_of_1000"] = [x["seed"] for x in cov["failures"]] == [x["seed"] for x in ref["failures"] if x["seed"] < 20100]

bad = []
pages = ["campaign/agent-b/releases/B230-open-group.md", "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md",
         BASE + "/first-design/README.md", "campaign/agent-b/reviews/central-rule-candidate.md", "campaign/agent-b/reviews/unified-map.md", "campaign/agent-b/reviews/sector-review.md",
         "campaign/agent-b/corrections/PROBE-0026-source-correction/README.md", "campaign/agent-b/verification/G653-partial-replay/README.md"]
for page in pages:
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"], c["pages_checked"] = bad, len(pages)
ok = all(v for v in c.values() if isinstance(v, bool)) and not bad and all(v for k, v in s.items() if isinstance(v, bool) and k != "reissued_compressed_bytes_identical")
out["environment"] = {"python": sys.version.split()[0], "zlib": __import__("zlib").ZLIB_RUNTIME_VERSION}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
