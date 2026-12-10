"""Agent B · verify a pushed revision of T606 (PROBE-0025, B229) in a fresh partial clone.

Usage: python3 verify_t606.py <commit sha> <empty checkout dir> [--mode exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the B226 to B229 lane checksum lists.  Standard library only.  Checks:
  the four lane checksum lists; the manifest row and archive hash; the study ZIP equals the study directory;
  every file frozen at the design freeze is the same blob now, and no commissioning, commitment, held unit or score
    existed then;
  the commitments, escrow, commissioning units, certification and forecasts are the blobs of the sealing commit, at
    which no held unit, reveal or score existed;
  the held public file, the readers' calls and their hashes are the blobs of the held-issue commit, at which no reveal
    or score existed;
  score.json is the blob of the scoring commit (scored once);
  every commitment against the revealed configuration, seed and ledger;
  commissioning and held units reissued from the revealed seeds, the certification, the calls, the score, the
    construction check and the witnesses, rerun from the extracted ZIP, are identical byte for byte;
  the six rehearsal worlds are reproduced; with --mode exact, also the coverage study of 44 worlds;
  every relative link of the new pages resolves.
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
exact = "--mode" in sys.argv and sys.argv[sys.argv.index("--mode") + 1] == "exact"
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1")
PY, LANE, CID = sys.executable, "PROBE-0025", "T606"
BASE = "campaign/agent-b/probes/" + LANE
FREEZE, SEALING, HELD, SCORED = ("286db79475e16fa48925a17737e6be2cb8dfcfe2", "14bbaccf433ef98f7ea8de1ae8b20bb7f5baf76a",
                                 "62c0cebd458cdda0a7fb9ae1ba8eb162ad0ab008", "800a2eae81729872f75e3b9723843a16d8be04a0")
GROUPS = ("B226", "B227", "B228", "B229")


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


def same(now, then, names):
    return all(then.get(BASE + "/" + n) is not None and then.get(BASE + "/" + n) == now.get(BASE + "/" + n) for n in names)


def absent(then, prefixes):
    return not any(k.startswith(BASE + "/" + p) for k in then for p in prefixes)


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases"], checkout)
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
c["new_files_are_listed"] = all(any(name.strip() == n for _, name in lines) for n in ("campaign/agent-b/archives/%s.zip" % LANE, "experiments/%s/README.md" % CID,
                                                                                         "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_t606.py"))
rows = []
for g in GROUPS:
    rows += list(csv.DictReader(open(checkout / ("campaign/releases/%s.csv" % g))))
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["manifest_archive_hashes_of_agent_b_rows"] = all(digest(checkout / r["archive"]) == r["archive_sha256"] for r in rows if r["owner"] == "Agent B" and r["archive"].endswith(".zip"))
row = {r["lane_id"]: r for r in rows}[LANE]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
S = checkout / BASE
s["manifest_row"] = (row["canonical_id"], row["batch"], row["owner"], row["scoped_freeze"], row["public_forecast"], row["scoped_score"]) == (CID, "B229", "Agent B", FREEZE, SEALING, SCORED)
s["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
now = blobs("HEAD", [BASE])
for rev in (FREEZE, SEALING, HELD, SCORED):
    fetch(rev)
at_freeze = blobs(FREEZE, [BASE])
s["unchanged_since_design_freeze"], s["files_frozen"] = bool(at_freeze) and all(now.get(k) == v for k, v in at_freeze.items()), len(at_freeze)
s["nothing_sealed_or_issued_at_the_freeze"] = absent(at_freeze, ["commissioning/", "commitment.json", "seed-commitment.json", "escrow/", "forecasts.json", "held/", "reveal/", "score.json"])
at_seal = blobs(SEALING, [BASE])
sealed = ["commitment.json", "seed-commitment.json", "escrow/sealed-escrow.tar.enc", "commissioning/units.csv", "commissioning/certification.json", "commissioning/r1-table.json", "forecasts.json"]
s["sealing_files_are_the_blobs_of_the_sealing_commit"] = same(now, at_seal, sealed)
s["no_held_unit_reveal_or_score_at_the_sealing"] = absent(at_seal, ["held/", "reveal/", "score.json"])
at_held = blobs(HELD, [BASE])
s["held_issue_and_calls_are_the_blobs_of_their_commit"] = same(now, at_held, ["held/public.csv", "held/calls.csv", "held/calls-summary.json", "held/held-hashes.json", "held/seeds.json", "peer/agent-a-seed-and-forecast.json"])
s["no_reveal_or_score_at_the_held_issue"] = absent(at_held, ["reveal/", "score.json"])
at_score = blobs(SCORED, [BASE])
s["score_and_reveal_are_the_blobs_of_the_scoring_commit"] = same(now, at_score, ["score.json", "reveal/hidden.json", "reveal/ledger.csv", "reveal/seed-b.txt", "post-score/construction-check.json"])
# commitments
commit = json.load(open(S / "commitment.json")); seedc = json.load(open(S / "seed-commitment.json")); hh = json.load(open(S / "held/held-hashes.json"))["sha256"]
seeds = json.load(open(S / "held/seeds.json")); seed_b = (S / "reveal/seed-b.txt").read_text().strip()
joint = hashlib.sha256(bytes.fromhex(seed_b) + bytes.fromhex(seeds["agent_a_seed_hex"])).hexdigest()
s["configuration_matches_its_commitment"] = digest(S / "reveal/hidden.json") == commit["sealed_configuration_sha256"]
s["seed_matches_its_commitment"] = hashlib.sha256(bytes.fromhex(seed_b)).hexdigest() == seedc["agent_b_seed_sha256_of_the_32_decoded_bytes"]
s["joint_seed_is_b_then_a"] = joint == seeds["joint_seed_hex"]
s["ledger_public_file_and_calls_match_the_hashes_posted_before_opening"] = (
    digest(S / "reveal/ledger.csv") == hh["sealed ledger (ledger.csv, outside the repository until the reveal)"]
    and digest(S / "held/public.csv") == hh["held/public.csv"] and digest(S / "held/calls.csv") == hh["held/calls.csv"])
s["escrow_file_matches_its_commitment"] = digest(S / "escrow/sealed-escrow.tar.enc") == commit["escrow"]["sha256"]
# rerun from the ZIP
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / LANE
s["archive_equals_study_directory"] = all((S / n[len(LANE) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist()) and len(archive.namelist()) == len(now)
o = work / "out"
o.mkdir()
run([PY, "apparatus/issue.py", "commissioning", "design.json", "reveal/hidden.json", seed_b, str(o / "units.csv")], z)
run([PY, "readers/commission.py", "design.json", str(o / "units.csv"), str(o / "certification.json"), str(o / "r1-table.json")], z)
run([PY, "apparatus/issue.py", "held", "design.json", "reveal/hidden.json", joint, str(o / "public.csv"), str(o / "ledger.csv")], z)
run([PY, "readers/read_held.py", str(o / "public.csv"), str(o / "certification.json"), str(o / "r1-table.json"), str(o / "calls.csv"), str(o / "calls-summary.json")], z)
run([PY, "evaluator/score.py", "design.json", "reveal/hidden.json", str(o / "certification.json"), str(o / "public.csv"), str(o / "calls.csv"), str(o / "ledger.csv"), str(o / "score.json")], z)
run([PY, "post-score/construction_check.py", "design.json", "reveal/hidden.json", str(o / "public.csv"), str(o / "ledger.csv"), str(o / "construction-check.json")], z)
run([PY, "adversarial/witness.py", str(o / "witness.json")], z)
run([PY, "post-score/witness_w4.py", str(o / "witness-w4.json")], z)
pairs = {"units.csv": "commissioning/units.csv", "certification.json": "commissioning/certification.json", "r1-table.json": "commissioning/r1-table.json",
         "public.csv": "held/public.csv", "ledger.csv": "reveal/ledger.csv", "calls.csv": "held/calls.csv", "calls-summary.json": "held/calls-summary.json",
         "score.json": "score.json", "construction-check.json": "post-score/construction-check.json", "witness.json": "adversarial/witness.json",
         "witness-w4.json": "post-score/witness-w4.json"}
diff = [a for a, b in pairs.items() if (o / a).read_bytes() != (z / b).read_bytes()]
s["reissued_and_rerun_files_identical"], s["files_compared"], s["files_different"] = not diff, len(pairs), diff
score = json.load(open(o / "score.json")); check = json.load(open(o / "construction-check.json")); wit = json.load(open(o / "witness.json"))
s["study_result"], s["sealed_law"] = score["study_result"], score["sealed_law"]
s["result_as_registered"] = score["study_result"] == "PASS" and score["class_call"]["right"] and score["forecast_check"]["passes"]
s["no_wrong_call"] = all(score["instruments"][x][a]["wrong"] == 0 for x in ("V", "VF") for a in ("primary", "shifted"))
s["called_primary"] = {x: score["instruments"][x]["primary"]["called"] for x in ("V", "VF")}
s["construction_check"] = check["result"] == "PASS"
s["witnesses_fool_the_instruments_as_stated"] = (wit["witnesses"][0]["V_wrong_in_first"] and wit["witnesses"][0]["VF_wrong_in_first"] and wit["witnesses"][0]["every_final_label_identical"]
                                                  and wit["witnesses"][1]["V_wrong_in_first"] and not wit["witnesses"][1]["VF_wrong_in_first"]
                                                  and wit["witnesses"][2]["V_wrong_in_first"] and wit["witnesses"][2]["VF_wrong_in_first"])
bad_worlds = []
for n, law in enumerate(("ideal", "independent", "common", "burst", "locked", "slip")):
    d = work / ("w-" + law)
    run([PY, "rehearsal/run_world.py", law, "a%d" % (n + 1), str(d)], z)
    if any((d / f).read_bytes() != (z / "rehearsal/worlds" / law / f).read_bytes() for f in ("hidden.json", "certification.json", "held-summary.json", "score.json")):
        bad_worlds.append(law)
s["six_rehearsal_worlds_reproduced"] = not bad_worlds
if exact:
    run([PY, "rehearsal/coverage.py", str(work / "cov"), str(work / "coverage.json"), "2"], z)
    s["coverage_study_reproduced"] = (work / "coverage.json").read_bytes() == (z / "rehearsal/coverage-study.json").read_bytes()

bad = []
pages = ["campaign/agent-b/releases/B229-open-group.md", "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md",
         BASE + "/rehearsal/README.md", BASE + "/first-design/README.md", BASE + "/reveal/README.md", "campaign/agent-b/reviews/LAW-0039-vernier/README.md"]
for page in pages:
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"], c["pages_checked"] = bad, len(pages)
ok = all(v for v in c.values() if isinstance(v, bool)) and not bad and all(v for v in s.values() if isinstance(v, bool))
out["environment"] = {"python": sys.version.split()[0]}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
