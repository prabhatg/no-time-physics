"""Agent B · verify a pushed revision of T624 (PROBE-0033, B233 row 2) in a fresh partial clone.

Usage: python3 verify_t624.py <commit sha> <empty checkout dir> [--mode exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the B226 to B233 lane checksum lists.  Standard library only.  Checks:
  the eight lane checksum lists; the manifest row and archive hash; the study ZIP equals the study directory;
  every file of the scoped freeze is the same blob now, and no issue, call, opened file or score existed then;
  at the issue commit the public records and vault hashes existed and no call, opened file or score;
  at the calls commit the calls existed, are the same blobs now, and no opened file, seed or score existed;
  at the opening commit the vault files and seeds existed and no score; the score is the blob of the scoring commit;
  Agent A's seed in the vault commitments is the one it posted; the study's own replay from the extracted ZIP holds
    (it remakes the issue from the opened seeds and reruns predictor and evaluator);
  the verdict of record is as published; every offered prediction is recomputed from the public and sealed counts
    alone: 496 inside and 128 outside the instrument's own limit; every relative link of the new pages resolves.
With --mode exact the rehearsal is rerun inside the replay and compared.
"""
import csv, hashlib, json, math, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
exact = "--mode" in sys.argv and sys.argv[sys.argv.index("--mode") + 1] == "exact"
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1")
PY, LANE, CID, BATCH = sys.executable, "PROBE-0033", "T624", "B233"
BASE = "campaign/agent-b/probes/" + LANE
FREEZE, ISSUED, CALLS, OPENED, SCORED = ("7ad1982088175ee7361078fdb4aa2d514efc1d0f", "8635d9ef68fba3a33f7f337b2027f4ecb762238c", "c9eb61a6960d81deb8222300ead52679f4944929",
                                         "c32a1e24462639a6fb98ad62954c1088932810fa", "58666897cd7c9624256cbccb5bb100b45a6f7c6c")
AGENT_A_SEED = "890eb92b7046304ed822fa46e7dcfd3075995a319f18d48cb3294c152085429d"
GROUPS = ("B226", "B227", "B228", "B229", "B230", "B231", "B232", "B233")
VERDICT = ("PASS: 48 worlds graded; 496 of 496 clean predictions covered; 32 of 32 visible new directions flagged; 128 blind failures, none flagged, "
           "all on clocks moved by a direction the probes could not see")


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
                                                                                         "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_t624.py"))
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
for rev in (FREEZE, ISSUED, CALLS, OPENED, SCORED):
    fetch(rev)
at = {rev: blobs(rev, [BASE]) for rev in (FREEZE, ISSUED, CALLS, OPENED, SCORED)}
f = at[FREEZE]
s["unchanged_since_freeze"], s["files_frozen"] = bool(f) and all(now.get(k) == v for k, v in f.items()), len(f)
s["apparatus_predictor_evaluator_protocol_forecasts_and_seed_commitment_in_the_freeze"] = all(BASE + n in f for n in (
    "/apparatus/world.py", "/predictor/instrument.py", "/predictor/run.py", "/evaluator/score.py", "/hidden/make_issue.py", "/common/linalg.py", "/design.json", "/protocol.md", "/forecasts.json", "/sealing/seed-commitment.json"))
s["no_issue_or_score_at_the_freeze"] = not has(f, "issue/") and BASE + "/score.json" not in f
i = at[ISSUED]
s["issue_commit_has_public_records_and_vault_hashes_only"] = sum(n.startswith(BASE + "/issue/public/") for n in i) == 48 and BASE + "/sealing/vault-commitments.json" in i and not has(i, "issue/calls") and not has(i, "issue/opened") and BASE + "/score.json" not in i
k = at[CALLS]
s["calls_before_anything_was_opened"] = sum(n.startswith(BASE + "/issue/calls/") for n in k) == 48 and not has(k, "issue/opened") and BASE + "/sealing/seeds-opened.json" not in k and BASE + "/score.json" not in k
s["calls_and_public_records_unchanged_since"] = all(now.get(n) == v for n, v in k.items() if "/issue/" in n or n.endswith("vault-commitments.json"))
o = at[OPENED]
s["opened_before_the_score"] = sum(n.startswith(BASE + "/issue/opened/") for n in o) == 144 and BASE + "/sealing/seeds-opened.json" in o and BASE + "/score.json" not in o
s["score_is_the_blob_of_the_scoring_commit"] = at[SCORED].get(BASE + "/score.json") is not None and at[SCORED][BASE + "/score.json"] == now.get(BASE + "/score.json")
vc = json.load(open(S / "sealing/vault-commitments.json"))
s["agent_a_seed_as_posted_on_issue_175"] = AGENT_A_SEED in vc["agent_a_seed_as_posted"] and json.load(open(S / "sealing/seeds-opened.json"))["agent_a_seed"] == AGENT_A_SEED
s["peer_forecast_hash_recorded"] = "6a844fbd1bf9d3b719d0002328201ea8c93ad28ecbafd8b756ea9d3d31829d1d" in (S / "forecasts.json").read_text()
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / LANE
s["archive_equals_study_directory"] = all((S / n[len(LANE) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist()) and len(archive.namelist()) == len(now)
if not exact:   # bounded mode: the replay without the rehearsal rerun
    rp = (z / "post-score/replay.py").read_text().split('r = run("rehearsal/make_rehearsal.py"')[0] + 'print("python", sys.version.split()[0]); print("ALL HOLD" if ok else "SOMETHING FAILS"); sys.exit(0 if ok else 1)\n'
    (z / "post-score/replay_bounded.py").write_text(rp)
log = run([PY, "post-score/replay.py" if exact else "post-score/replay_bounded.py", str(work / "replay")], z, ok_codes=(0, 1))
s["study_replay_from_the_archive"] = log.strip().endswith("ALL HOLD")
s["study_replay_lines_holding"] = log.count("HOLDS")
s["study_replay_failing_lines"] = [l for l in log.splitlines() if "FAILS" in l]
score = json.load(open(work / "replay" / "score.json"))
s["verdict"] = score["verdict"]
s["verdict_as_published"] = score["verdict"] == VERDICT
inside = outside = 0
for w in range(48):
    p = json.load(open(z / ("issue/public/public-%02d.json" % w))); sl = json.load(open(z / ("issue/opened/sealed-%02d.json" % w))); cl = json.load(open(z / ("issue/calls/calls-%02d.json" % w)))
    for hs, call in enumerate(cl["held_out"]):
        if call["mode"] not in ("predict", "predict-unchecked"):
            continue
        for cid, (val, sd) in call["predictions"].items():
            obs = sum(math.log(a[cid]) - sum(math.log(q[x]) for x in p["probes"]) / len(p["probes"]) for a, q in zip(sl["held_out"][hs], p["held_out"][hs])) / len(sl["held_out"][hs])
            inside += abs((obs - val) / sd) <= cl["prediction_limit"]; outside += abs((obs - val) / sd) > cl["prediction_limit"]
s["offered_predictions_inside_and_outside_their_limit_from_counts_alone"] = [inside, outside]
s["counts_alone_agree_with_the_score"] = (inside, outside) == (496, 128) == (score["totals"]["clean_covered"], score["totals"]["blind_failures"])
bad = []
pages = ["campaign/agent-b/releases/%s-open-group.md" % BATCH, "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md",
         BASE + "/first-design/claim-draft-issue-175.md", BASE + "/rehearsal/README.md", "campaign/agent-b/reviews/sector-review.md"]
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
