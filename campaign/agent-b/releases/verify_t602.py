"""Agent B · verify a pushed revision of T602 (PROBE-0022, B227) in a fresh partial clone.

Usage: python3 verify_t602.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Needs NumPy and SciPy.  Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the
shared manifests and the canonical folders named in the B226 and B227 lane checksum lists.  Checks:
  the lane checksum lists, the manifest row and archive hash, and that the study ZIP equals the study directory;
  the sealed configuration, the outcomes and the ledger carry the hashes committed or posted before the reveal; the
  public file and the forecast file carry the hashes posted on issue 110 before the reveal; both seeds and the joint
  seed check; the escrow decrypts to the configuration and the seed when openssl is present;
  every file frozen at the design freeze, at the sealing commit, at the pre-issue commits of the construction check
  and the figure script, and at the held-issue commit is the same blob now; nothing revealed existed at the
  held-issue commit; the reused apparatus, derivation and predictor are byte-identical to PROBE-0021's;
  the held issue rerun from the revealed configuration and the joint seed reproduces the public file, the outcomes
  and the ledger; the derivation, the predictor and the scorer are rerun; the construction check is rerun.
--mode exact    regenerated derived inputs, forecast and score must equal the committed ones (runtime in environment.txt)
--mode bounded  (default) issued counts, the call, every gate, every decision, the grading and the count-only
                statistics identical; bootstrap-dependent statistics within 5e-2 relative
"""
import csv, hashlib, io, json, os, pathlib, re, shutil, subprocess, sys, tarfile, tempfile, zipfile

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY, PROBES, LANE, CID = sys.executable, "campaign/agent-b/probes/", "PROBE-0022", "T602"
FREEZE, SEALED = "a5d78aba0abd40f59aaf1da8ddb0a782e239eda7", "4bd5032005cfe55d7336df60bdb00db2b15a97ba"
PRE_ISSUE = {"post-score/construction_check.py": "5434c7390a7e6a05834501fd19df704b4ea21fe0", "figure.py": "90fcfbffaad74d3d86a7b34e094af95cfe75a9bd"}
HELD = "5b932754f5be193fcf6c0c9c7d052c2b862d77ca"
POSTED = {"raw": "530d932454761dd429d977ad8a472261ab1d0a9fbcf4788ef20928519bf61470", "outcomes": "2d8625b1af304b214f74b7347e92c69522cb2e76ea78e2c1bfd6e614a0864614", "ledger": "10b378cbca4571ed4916a82731a96c7101a33431c5eda7ab2a03897f07fc21d7", "forecast": "6692d4ba418f894fae1faef1e6807761a5e13989893b617263ff80d4e2fcd5e8", "agent_a_seed": "cfbe23981568a1acfcc91a0c9971a4fc93d7c7ee00ac5600f8cd9357bf36b037"}   # issue 110, before the reveal
EXPECT_CALL, EXPECT_STUDY = "ORDER-DEPENDENT", "PASS"


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode:
        sys.exit("FAILED %s\n%s" % (" ".join(map(str, cmd)), r.stdout))
    return r.stdout


def digest(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def blobs(rev, paths):
    """Path -> blob id for every file under the given paths at a revision (trees only; no blob is downloaded)."""
    out = {}
    for l in run(["git", "ls-tree", "-r", rev, "--"] + paths, checkout).splitlines():
        meta, name = l.split("\t", 1)
        out[name] = meta.split()[2]
    return out


def fetch(rev):
    run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", rev], checkout)


def kept(rev, base, paths):
    """Every file that existed under the paths at rev is the same blob at HEAD."""
    then, now = blobs(rev, [base + "/" + p for p in paths]), blobs("HEAD", [base + "/" + p for p in paths])
    return bool(then) and all(now.get(k) == v for k, v in then.items()), len(then)


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases"], checkout)
fetch(sha)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "mode": mode, "checks": {}, "study": {}}
assert out["commit"] == sha
c, s = out["checks"], out["study"]
lines = []
for g in ("B226", "B227", "B228"):
    f = checkout / ("campaign/agent-b/releases/%s.sha256" % g)
    if f.exists():
        lines += [l.split(None, 1) for l in f.read_text().splitlines() if l.strip()]
canonical = sorted({"/".join(name.strip().split("/")[:2]) for _, name in lines if name.strip().startswith("experiments/")})
run(["git", "sparse-checkout", "add"] + canonical, checkout)
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
c["new_files_are_listed"] = all(any(name.strip() == n for _, name in lines) for n in ("campaign/agent-b/archives/%s.zip" % LANE, "experiments/%s/README.md" % CID,
                                                                                         "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_t602.py"))
rows = list(csv.DictReader(open(checkout / "campaign/releases/B227.csv")))
c["B227_complete_five_rows_unique"] = len(rows) == 5 and len({r["canonical_id"] for r in rows}) == 5 and len({r["lane_id"] for r in rows}) == 5
row = {r["lane_id"]: r for r in rows}[LANE]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
S, BASE = checkout / (PROBES + LANE), PROBES + LANE
s["manifest_row"] = (row["canonical_id"], row["batch"], row["owner"], row["scoped_freeze"], row["public_forecast"]) == (CID, "B227", "Agent B", FREEZE, HELD)
s["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
com, seeds, hh = json.load(open(S / "commitment.json")), json.load(open(S / "held/seeds.json")), json.load(open(S / "held/held-hashes.json"))
s["sealed_configuration_commitment"] = digest(S / "reveal/hidden.json") == com["hidden_configuration_sha256"]
s["hashes_as_posted_before_reveal"] = (digest(S / "held/raw.json") == POSTED["raw"] == hh["public_file"]["sha256"]
                                       and digest(S / "reveal/outcomes.json") == POSTED["outcomes"] == hh["sealed_outcomes_sha256"]
                                       and digest(S / "reveal/ledger.npz") == POSTED["ledger"] == hh["sealed_ledger_sha256"]
                                       and digest(S / "held/forecast.json") == POSTED["forecast"] == hh["agent_b_forecast"]["sha256"])
peer = json.load(open(S / "peer/agent-a-seed-and-forecast.json"))
s["agent_a_seed_as_posted"] = peer["seed"] == POSTED["agent_a_seed"] == seeds["agent_a_seed"]
seed_b = (S / "reveal/seed-b.txt").read_text().strip()
joint = hashlib.sha256(bytes.fromhex(seed_b) + bytes.fromhex(POSTED["agent_a_seed"])).hexdigest()
s["seed_commitment"] = hashlib.sha256(bytes.fromhex(seed_b)).hexdigest() == json.load(open(S / "seed-commitment.json"))["agent_b_seed_sha256"] and seed_b == seeds["agent_b_seed"]
s["joint_seed"] = joint == seeds["joint_seed_sha256_hex"] == json.load(open(S / "held/raw.json"))["joint_seed_sha256_hex"]
s["escrow_file_commitment"] = digest(S / "escrow/sealed-escrow.tar.enc") == com["escrow"]["sha256"]
if shutil.which("openssl"):
    r = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-in", str(S / "escrow/sealed-escrow.tar.enc"), "-pass", "file:" + str(S / "reveal/escrow-key.txt")],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    good = False
    if r.returncode == 0:
        t = tarfile.open(fileobj=io.BytesIO(r.stdout))
        good = (t.extractfile("hidden.json").read() == (S / "reveal/hidden.json").read_bytes() and t.extractfile("seed-b.txt").read().decode().strip() == seed_b
                and hashlib.sha256(r.stdout).hexdigest() == com["escrow"]["plain_tar_sha256"])
    s["escrow_decrypts_to_configuration_and_seed"] = good
else:
    s["escrow_decrypts_to_configuration_and_seed"] = None       # openssl not available; not counted
for name, rev, paths in (("design_freeze", FREEZE, ["protocol.md", "design.json", "apparatus", "hidden", "predictor", "evaluator", "schema", "rehearsal/README.md", "rehearsal/coverage-study.json", "first-design"]),
                         ("sealing_commit", SEALED, ["commitment.json", "seed-commitment.json", "commissioning", "forecasts.json", "escrow/sealed-escrow.tar.enc"]),
                         ("construction_check_commit", PRE_ISSUE["post-score/construction_check.py"], ["post-score/construction_check.py"]),
                         ("figure_script_commit", PRE_ISSUE["figure.py"], ["figure.py"]),
                         ("held_issue_commit", HELD, ["held"])):
    fetch(rev)
    s["unchanged_since_" + name], s["files_frozen_at_" + name] = kept(rev, BASE, paths)
s["nothing_revealed_or_scored_at_held_issue_commit"] = not blobs(HELD, [BASE + "/reveal", BASE + "/score.json", BASE + "/post-score/construction-check.json"])
s["nothing_issued_at_the_pre_issue_commits"] = not blobs(PRE_ISSUE["figure.py"], [BASE + "/held"]) and not blobs(SEALED, [BASE + "/held"])
P21 = checkout / (PROBES + "PROBE-0021")
REUSED = ["apparatus/acquire.py", "apparatus/acquire_pair.py", "apparatus/readers.py", "apparatus/spinmodel.py", "predictor/predict_base.py", "predictor/predict_hold.py", "evaluator/derive_hold.py",
          "evaluator/derive_inputs.py", "evaluator/instrument.py", "evaluator/score_base.py", "schema/prediction.schema.json", "hidden/make_hidden.py"]
s["reused_files_identical_to_PROBE-0021"] = all((S / f).read_bytes() == (P21 / f).read_bytes() for f in REUSED)
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / LANE
s["archive_equals_study_directory"] = (all((S / n[len(LANE) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist())
                                       and len(archive.namelist()) == len(blobs("HEAD", [BASE])))
(work / "sealed").mkdir()
run([PY, "apparatus/acquire_pair.py", "held", "reveal/hidden.json", "design.json", "commissioning/commissioning.json", joint, str(work / "raw.json"), str(work / "sealed")], z)
s["held_issue_public_file_identical"] = digest(work / "raw.json") == POSTED["raw"]
s["held_issue_outcomes_identical"] = digest(work / "sealed/outcomes.json") == POSTED["outcomes"]
s["held_issue_ledger_identical"] = digest(work / "sealed/ledger.npz") == POSTED["ledger"]
run([PY, "evaluator/derive_hold.py", str(work / "raw.json"), "design.json", str(work / "derived.json"), str(work / "draws.npz")], z)
run([PY, "predictor/predict_hold.py", str(work / "derived.json"), str(work / "draws.npz"), str(work / "raw.json"), str(work / "forecast.json")], z)
run([PY, "evaluator/score_group.py", "--raw", str(work / "raw.json"), "--derived", str(work / "derived.json"), "--draws", str(work / "draws.npz"), "--design", "design.json",
     "--outcomes", str(work / "sealed/outcomes.json"), "--hidden", "reveal/hidden.json", "--out", str(work / "score.json"), str(work / "forecast.json")], z)
new, old = json.load(open(work / "score.json")), json.load(open(z / "score.json"))
s["derived_identical"] = (work / "derived.json").read_bytes() == (z / "held/derived.json").read_bytes()
s["forecast_identical"] = digest(work / "forecast.json") == POSTED["forecast"]
s["score_json_identical"] = new == old
s["call_gates_decision_contrasts_and_grading_identical"] = all(new[k] == old[k] for k in ("call", "gates", "decision", "contrasts", "graded_against_hidden_law"))
s["count_only_port_statistics_identical"] = all(new["pairs"][p][port] == old["pairs"][p][port] for p in old["pairs"] for port in ("registered", "quadrature"))
fpairs = [(new["forecasts"][m][p], old["forecasts"][m][p]) for m in old["forecasts"] for p in ("registered", "quadrature")]
s["forecast_decisions_identical"] = all(n["inside"] == o["inside"] for n, o in fpairs)
rel = [abs(n["chi2"] / o["chi2"] - 1) for n, o in fpairs] + [abs(new["ramsey_totals"]["chi2"] / old["ramsey_totals"]["chi2"] - 1)]
s["bootstrap_statistics_max_relative_difference"] = max(rel)
run([PY, "post-score/construction_check.py", "reveal/hidden.json", str(work / "sealed/ledger.npz"), str(work / "sealed/outcomes.json"), "design.json", str(work / "cc.json")], z)
cc = json.load(open(work / "cc.json"))
s["construction_check_identical"] = cc == json.load(open(z / "post-score/construction-check.json"))
s["construction_check_passes"] = cc["passes"]
s["call"], s["study"], s["sealed_law"] = new["call"], new["graded_against_hidden_law"]["study"], new["graded_against_hidden_law"]["hidden_law"]
s["K_order"], s["K_size"], s["K_count"] = (new["contrasts"][k]["chi2"] for k in ("order", "size", "count"))
required = ["manifest_row", "manifest_archive_hash", "sealed_configuration_commitment", "hashes_as_posted_before_reveal", "agent_a_seed_as_posted", "seed_commitment", "joint_seed",
            "escrow_file_commitment", "unchanged_since_design_freeze", "unchanged_since_sealing_commit", "unchanged_since_construction_check_commit", "unchanged_since_figure_script_commit",
            "unchanged_since_held_issue_commit", "nothing_revealed_or_scored_at_held_issue_commit", "nothing_issued_at_the_pre_issue_commits", "reused_files_identical_to_PROBE-0021",
            "archive_equals_study_directory", "held_issue_public_file_identical", "held_issue_outcomes_identical", "held_issue_ledger_identical",
            "call_gates_decision_contrasts_and_grading_identical", "count_only_port_statistics_identical", "forecast_decisions_identical", "construction_check_identical", "construction_check_passes"]
if mode == "exact":
    required += ["derived_identical", "forecast_identical", "score_json_identical"]
ok = (all(s[k] for k in required) and s["escrow_decrypts_to_configuration_and_seed"] is not False
      and s["bootstrap_statistics_max_relative_difference"] <= (0.0 if mode == "exact" else 5e-2) and s["call"] == EXPECT_CALL and s["study"] == EXPECT_STUDY)
bad = []
pages = ["campaign/agent-b/releases/B227-open-group.md", "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md",
         BASE + "/rehearsal/README.md", BASE + "/first-design/README.md", BASE + "/reveal/README.md"]
for page in pages:
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"], c["pages_checked"] = bad, len(pages)
ok = ok and c["release_checksums"] and c["new_files_are_listed"] and c["B227_complete_five_rows_unique"] and not bad
import numpy, scipy
out["environment"] = {"python": sys.version.split()[0], "numpy": numpy.__version__, "scipy": scipy.__version__}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
