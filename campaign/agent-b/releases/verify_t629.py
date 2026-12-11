"""Agent B · verify a pushed revision of T629 (PROBE-0038, B234 row 2) in a fresh partial clone.

Usage: python3 verify_t629.py <commit sha> <empty checkout dir> [--mode exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the B226 to B234 lane checksum lists.  Python 3 with numpy.  Checks:
  the nine lane checksum lists; the manifest row and archive hash; the study ZIP equals the study directory;
  every file of the scoped freeze is the same blob now, and no packet, call, opened file or score existed then;
  at the issue commit the public packet and vault hashes existed and no call, opened file or score;
  at the calls commit the calls existed, equal the file Agent A committed at 09217049, and nothing was opened;
  the opened seed and vault and the score appear together in the scoring commit, after the calls commit; the score is
    the blob of the scoring commit;
  the study's own replay from the extracted ZIP holds (it reissues the packet and vault from the opened seed and reruns
    Agent A's reader and the evaluator); the verdict is as published; F's gate-ratio and clock errors on the ten
    called runs are recomputed from the calls and the opened truth alone; every relative link of the new pages resolves.
With --mode exact the rehearsal is rerun inside the replay and compared. Needs numpy and scipy.
"""
import csv, hashlib, json, math, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
exact = "--mode" in sys.argv and sys.argv[sys.argv.index("--mode") + 1] == "exact"
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1")
PY, LANE, CID, BATCH = sys.executable, "PROBE-0038", "T629", "B234"
BASE = "campaign/agent-b/probes/" + LANE
FREEZE, ISSUED, CALLS, SCORED = ("9d24b44960ff39276649c4b083625c0f373a1d4d", "8b8a985fd7e758ecd4065a384037b68f8613c47d", "8b6084b3fae1d6098ec519e7389cb919683d6258",
                                 "a5775354192b166e9aab89c9189cbb1cb366d1fe")
AGENT_A_CALLS = ("092170499829e9dd87666d4f0e08e155f5d5c08a", "campaign/agent-a/studies/LAW-0058/independent/PROBE-0038/forecasts.json")
GROUPS = ("B226", "B227", "B228", "B229", "B230", "B231", "B232", "B233", "B234")
VERDICT = "PASS-HOLDOUT; GAIN-LAW-BROKEN; REFUSAL-AS-REGISTERED; COLLISIONS-EXACT; WITNESS-OK"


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
                                                                                         "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_t629.py"))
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
full = {}
for rev in (FREEZE, ISSUED, CALLS, SCORED, AGENT_A_CALLS[0]):
    fetch(rev); full[rev] = run(["git", "rev-parse", "FETCH_HEAD"], checkout).strip()
at = {rev: blobs(full[rev], [BASE]) for rev in (FREEZE, ISSUED, CALLS, SCORED)}
f = at[FREEZE]
s["unchanged_since_freeze"], s["files_frozen"] = bool(f) and all(now.get(k) == v for k, v in f.items()), len(f)
s["generator_evaluator_design_protocol_forecasts_and_seed_commitment_in_the_freeze"] = all(BASE + n in f for n in (
    "/apparatus/generator.py", "/evaluator/score.py", "/evaluator/fringe_fit.py", "/design.json", "/protocol.md", "/forecasts.json", "/sealing/seed-commitment.json", "/rehearsal/predict_agent_a_94d33b5c.py"))
s["no_packet_or_score_at_the_freeze"] = not has(f, "issue/") and BASE + "/score.json" not in f
i_ = at[ISSUED]
s["issue_commit_has_packet_and_vault_hashes_only"] = BASE + "/issue/public.json" in i_ and BASE + "/sealing/vault-commitments.json" in i_ and BASE + "/issue/calls.json" not in i_ and not has(i_, "issue/opened") and BASE + "/score.json" not in i_
c_ = at[CALLS]
a_blob = blobs(full[AGENT_A_CALLS[0]], [AGENT_A_CALLS[1]]).get(AGENT_A_CALLS[1])
s["calls_equal_agent_a_committed_file"] = c_.get(BASE + "/issue/calls.json") == a_blob and a_blob is not None
s["calls_before_anything_was_opened"] = BASE + "/issue/calls.json" in c_ and not has(c_, "issue/opened") and BASE + "/sealing/seed-opened.json" not in c_ and BASE + "/score.json" not in c_
s["packet_and_calls_unchanged_since"] = all(now.get(n) == v for n, v in c_.items() if "/issue/" in n or n.endswith("vault-commitments.json"))
o_ = at[SCORED]
s["opened_and_scored_after_the_calls_commit"] = BASE + "/issue/opened/truth.json" in o_ and BASE + "/sealing/seed-opened.json" in o_ and BASE + "/score.json" in o_ and int(run(["git", "show", "-s", "--format=%ct", full[CALLS]], checkout)) < int(run(["git", "show", "-s", "--format=%ct", full[SCORED]], checkout))
s["score_is_the_blob_of_the_scoring_commit"] = at[SCORED].get(BASE + "/score.json") is not None and at[SCORED][BASE + "/score.json"] == now.get(BASE + "/score.json")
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
T_ = json.load(open(z / "issue/opened/truth.json")); C_ = json.load(open(z / "issue/calls.json"))["calls"]; P_ = {r["id"]: r for r in json.load(open(z / "issue/public.json"))["routes"]}
gate_e, clock_e = [], []
for rid_, t_ in T_.items():
    if t_["case"] in ("primary", "gain_law", "stress", "drift"):
        h_ = -math.log(t_["survivors"] / P_[rid_]["trials"]); F_ = C_[rid_]["F"]
        clock_e.append(max(abs(F_["cycles"] - t_["cycles"]) / t_["cycles"], abs(F_["hazard"] - h_) / h_))
        gate_e.append(max(abs(a - b) / b for a, b in zip(F_["scales"], t_["scale_ratios"])))
s["F_max_gate_and_clock_error_recomputed"] = [max(gate_e), max(clock_e)]
s["F_within_1pc_in_10_of_10_recomputed"] = len(gate_e) == 10 and max(gate_e) < 0.01 and max(clock_e) < 0.01
bad = []
pages = ["campaign/agent-b/releases/%s-open-group.md" % BATCH, "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md",
         BASE + "/rehearsal/README.md", "campaign/agent-b/reviews/sector-review.md"]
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
