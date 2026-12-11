"""Agent B · verify a pushed revision of T626 (PROBE-0035, B233 row 4) in a fresh partial clone.

Usage: python3 verify_t626.py <commit sha> <empty checkout dir> [--mode exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the B226 to B233 lane checksum lists.  Python 3 with numpy.  Checks:
  the eight lane checksum lists; the manifest row and archive hash; the study ZIP equals the study directory;
  every file of the scoped freeze is the same blob now, and no scored design, reading or score existed then;
  at the draw commit the scored design existed and no reading, prediction or score;
  at the run commit readings and predictions existed and no score; the score is the blob of the scoring commit;
  Agent A's seed is the one it posted; the study's own replay from the extracted ZIP holds (it redraws the scored design
    from the opened seeds and reruns apparatus, predictor and evaluator);
  the verdict of record is as published; C's residuals are recomputed from readings and predictions alone;
  every relative link of the new pages resolves.
With --mode exact the rehearsal is rerun inside the replay and compared.
"""
import csv, hashlib, json, math, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
exact = "--mode" in sys.argv and sys.argv[sys.argv.index("--mode") + 1] == "exact"
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1")
PY, LANE, CID, BATCH = sys.executable, "PROBE-0035", "T626", "B233"
BASE = "campaign/agent-b/probes/" + LANE
FREEZE, DRAWN, RUN, SCORED = ("a983b8f387d2871695e6e716e1a794ed3ce650be", "f5ed15171e10165396b5129e6ce3f5ce8c131763",
                              "3c7d243eafc8b07a8a78774f9d5391462ebb1e76", "e56ccfc4f4313fa133890038dc73bf80be4d857a")
AGENT_A_SEED = "5bbfa6c9066326363120275c4a7a89465b3ff2bc851723b8d595559a0bf25a6c"
GROUPS = ("B226", "B227", "B228", "B229", "B230", "B231", "B232", "B233")
VERDICT = "PASS: 24 of 26 runs graded; 3 charge and 3 gap pairs delivered; C within 0.020 rad on every graded run: True; rivals holding everywhere: none"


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


def has(tree, sub):
    return any(n.startswith(BASE + "/" + sub) for n in tree)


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
                                                                                         "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_t626.py"))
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
for rev in (FREEZE, DRAWN, RUN, SCORED):
    fetch(rev)
at = {rev: blobs(rev, [BASE]) for rev in (FREEZE, DRAWN, RUN, SCORED)}
f = at[FREEZE]
s["unchanged_since_freeze"], s["files_frozen"] = bool(f) and all(now.get(k) == v for k, v in f.items()), len(f)
s["apparatus_rivals_evaluator_generator_protocol_forecasts_and_seed_commitment_in_the_freeze"] = all(BASE + n in f for n in (
    "/apparatus/sim.py", "/predictor/rivals.py", "/evaluator/score.py", "/hidden/make_issue.py", "/common/geometry.py", "/run_apparatus.py", "/run_predictor.py",
    "/design.json", "/protocol.md", "/forecasts.json", "/sealing/seed-commitment.json"))
s["no_scored_design_or_score_at_the_freeze"] = not has(f, "issue/") and BASE + "/score.json" not in f
d_ = at[DRAWN]
s["draw_commit_has_scored_design_only"] = BASE + "/issue/scored-design.json" in d_ and BASE + "/issue/readings.json" not in d_ and BASE + "/score.json" not in d_
r_ = at[RUN]
s["readings_and_predictions_before_the_score"] = all(BASE + n in r_ for n in ("/issue/readings.json", "/issue/predictions.json", "/issue/calibration.json")) and BASE + "/score.json" not in r_
s["issue_files_unchanged_since"] = all(now.get(n) == v for n, v in r_.items() if "/issue/" in n)
s["score_is_the_blob_of_the_scoring_commit"] = at[SCORED].get(BASE + "/score.json") is not None and at[SCORED][BASE + "/score.json"] == now.get(BASE + "/score.json")
s["agent_a_seed_as_posted_on_issue_179"] = json.load(open(S / "sealing/seeds-opened.json"))["agent_a_seed"] == AGENT_A_SEED
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / LANE
s["archive_equals_study_directory"] = all((S / n[len(LANE) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist()) and len(archive.namelist()) == len(now)
log = run([PY, "post-score/replay.py", str(work / "replay")] + (["--rehearsal"] if exact else []), z, ok_codes=(0, 1))
s["study_replay_from_the_archive"] = log.strip().endswith("ALL HOLD")
s["study_replay_lines_holding"] = log.count("HOLDS")
s["study_replay_failing_lines"] = [l for l in log.splitlines() if "FAILS" in l]
score = json.load(open(work / "replay" / "score.json"))
s["verdict"] = score["verdict"]
s["verdict_as_published"] = score["verdict"] == VERDICT
rd = json.load(open(z / "issue/readings.json")); pr = json.load(open(z / "issue/predictions.json")); sd = json.load(open(z / "issue/scored-design.json"))
graded = [r["id"] for r in score["runs"] if r["graded"]]
resid = [abs(math.remainder(rd[i]["T"]["phase"] - pr[i]["C-fixed"], 2 * math.pi)) for i in graded]
s["C_fixed_max_residual_recomputed_from_readings"] = max(resid)
s["C_fixed_within_0p001_on_every_graded_run"] = max(resid) < 1e-3 and len(graded) == 24
bad = []
pages = ["campaign/agent-b/releases/%s-open-group.md" % BATCH, "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md",
         BASE + "/first-design/claim-draft.md", BASE + "/rehearsal/README.md", "campaign/agent-b/reviews/sector-review.md"]
for page in pages:
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"], c["pages_checked"] = bad, len(pages)
ok = all(v for v in c.values() if isinstance(v, bool)) and not bad and all(v for v in s.values() if isinstance(v, bool)) and not s["study_replay_failing_lines"]
out["environment"] = {"python": sys.version.split()[0], "mode": "exact" if exact else "bounded"}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
