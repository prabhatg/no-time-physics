"""Agent B · verify a pushed revision of T599, G646, G647 (B226) and T600, G648, T601 (B227) in a fresh partial clone.

Usage: python3 verify_t599_t601.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the two lane checksum lists.  Verifies the lane checksums, the manifest rows and archive
hashes, that each study ZIP equals its study directory, and every relative link of the new pages.

Five retrospective comparisons (PROBE-0016, 0018, 0020, 0017, 0015; standard library only):
  every file frozen at the design freeze is the same blob now; Agent A's forecast record is the blob committed at
  a23dc2f2, when no readings file existed for any of the five; the readings file is the blob of its transcription
  commit, at which no score file existed; the scorer rerun from the extracted ZIP reproduces score.json exactly; the
  rehearsal generator reproduces every committed synthetic file and the coverage study.
One executed simulation (PROBE-0021; needs NumPy and SciPy):
  the sealed configuration, the outcomes and the ledger carry the hashes committed or posted before the reveal; the
  public file and the forecast file carry the hashes posted on issue 99 before the reveal; both seeds and the joint
  seed check; the escrow decrypts to the configuration and the seed when openssl is present; every file frozen at the
  design freeze, at the sealing commit and at the held-issue commit is the same blob now, and nothing under reveal/
  existed at the held-issue commit; the held issue rerun from the revealed configuration and the joint seed
  reproduces the public file, the outcomes and the ledger; the derivation, the predictor and the scorer are rerun;
  the post-reveal construction check is rerun.
--mode exact    regenerated derived inputs, forecast and score must equal the committed ones (runtime in environment.txt)
--mode bounded  (default) issued counts, the call, every gate, every decision and the count-only statistics identical;
                bootstrap-dependent statistics within 5e-2 relative.  Agent B measured 2.2e-2 on NumPy 2.3.5, SciPy 1.17.1
"""
import csv, hashlib, io, json, os, pathlib, re, shutil, subprocess, sys, tarfile, tempfile, zipfile

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY, PROBES = sys.executable, "campaign/agent-b/probes/"
FORECASTS_RECORDED = "a23dc2f28d04269c4df93d8f9d7fdf4f74f089eb"
RETRO = {  # lane: (canonical, group, design freeze, transcription commit, verdict starts with, rehearsal files)
    "PROBE-0016": ("T599", "B226", "da993ad6fa7aa35544234a82e19257798f64eacf", "26013620fbb7e462e36e439cff91901100d73169", "PASS", 5),
    "PROBE-0018": ("G646", "B226", "35dc9891c5997274ae5cbb461c4193605b5b5061", "e946ba2e2442eda09dda277adc4e4ac3b561952b", "PASS", 5),
    "PROBE-0020": ("G647", "B226", "7f1ec2b8b8bb6788127a1d1ff00cce85d387b827", "b4f2842f8422932019b9409afe89d57190a566eb", "FAIL-TRANSFER", 5),
    "PROBE-0017": ("T600", "B227", "398cbef5c1f231530093da6c64888e6465c28699", "6e401f580bd1d98c234052aa965740d0df65d5f9", "PASS", 7),
    "PROBE-0015": ("G648", "B227", "e14295b40184376e8ba13e191114f5105917edec", "73e69d7c2942cbaec9e9497ea81dc7bb2dafa1df", "FAIL-TRANSFER", 7)}
P21, T601 = "PROBE-0021", ("T601", "B227")
FREEZE21, SEALED21, HELD21 = "621feae272e96cc1d673fadcbc81767e9bc61dcb", "99ef36c34ced0fb4e46581d6a7882329df808e19", "ae62fb96639a61c384509e5ac0d3d04335bfea2d"
POSTED = {"raw": "1932c88499cba0051275cd232e56db195b980e0a88bbabe3b210fbfdec2d1264",          # issue 99, before the reveal
          "outcomes": "e54e60b72ecb2308fccdb737484c5cac4edfba81650780634c1fbc234a359120",
          "ledger": "419795d4e50bd8dc80295c8739054a91f24066526b191325cc7b340790a11832",
          "forecast": "635aafc13fd41d66d04ea6bdd389e56bc1766349d1d941858277294ca08c3df2",  # the file both agents committed to
          "agent_a_seed": "19ca95b3065e1a005f2d9db5cef9fbcadddd8690e3cdaf3cfe51cf89120f535b"}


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
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "mode": mode, "checks": {}, "studies": {}}
assert out["commit"] == sha
c = out["checks"]
lines = []
for g in ("B226", "B227"):
    lines += [l.split(None, 1) for l in (checkout / ("campaign/agent-b/releases/%s.sha256" % g)).read_text().splitlines() if l.strip()]
canonical = sorted({"/".join(name.strip().split("/")[:2]) for _, name in lines if name.strip().startswith("experiments/")})
run(["git", "sparse-checkout", "add"] + canonical, checkout)
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
rows = []
for g in ("B226", "B227"):
    rows += list(csv.DictReader(open(checkout / ("campaign/releases/%s.csv" % g))))
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["B226_complete_five_rows"] = sum(r["batch"] == "B226" for r in rows) == 5
byl = {r["lane_id"]: r for r in rows}
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
fetch(FORECASTS_RECORDED)
at_record = blobs(FORECASTS_RECORDED, [PROBES + p for p in RETRO])
c["no_readings_existed_when_agent_a_forecasts_were_recorded"] = not any(n.endswith("inputs/readings.json") or n.endswith("score.json") and "/rehearsal/" not in n for n in at_record)
ok = True
for lane, (cid, group, freeze, transcribed, verdict, nreh) in RETRO.items():
    s, S, row = {}, checkout / (PROBES + lane), byl[lane]
    s["manifest_row"] = (row["canonical_id"], row["batch"], row["owner"], row["scoped_freeze"]) == (cid, group, "Agent B", freeze)
    s["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
    fetch(freeze)
    s["unchanged_since_design_freeze"], s["files_frozen"] = kept(freeze, PROBES + lane, ["protocol.md", "score.py", "inputs/calibration.json", "rehearsal"])
    now = blobs("HEAD", [PROBES + lane])
    peer = PROBES + lane + "/peer/agent-a-forecast.json"
    s["agent_a_forecast_is_the_blob_recorded_before_transcription"] = at_record.get(peer) is not None and at_record.get(peer) == now.get(peer)
    fetch(transcribed)
    then = blobs(transcribed, [PROBES + lane])
    rd = PROBES + lane + "/inputs/readings.json"
    s["readings_are_the_blob_of_the_transcription_commit"] = then.get(rd) is not None and then.get(rd) == now.get(rd)
    s["no_score_existed_at_transcription"] = PROBES + lane + "/score.json" not in then
    work = pathlib.Path(tempfile.mkdtemp())
    archive = zipfile.ZipFile(checkout / row["archive"])
    archive.extractall(work)
    z = work / lane
    s["archive_equals_study_directory"] = all((S / n[len(lane) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist()) and len(archive.namelist()) == len(now)
    run([PY, "score.py", "inputs/calibration.json", "inputs/readings.json", str(work / "score.json")], z)
    s["score_identical"] = (work / "score.json").read_bytes() == (z / "score.json").read_bytes()
    s["verdict"] = json.load(open(work / "score.json"))["verdict"]
    s["verdict_as_registered"] = s["verdict"].startswith(verdict)
    run([PY, "make_synthetic.py", "../inputs/calibration.json", str(work / "reh")], z / "rehearsal")
    made = sorted(p.name for p in (work / "reh").iterdir())
    s["rehearsal_files_identical"] = len(made) == nreh and all((work / "reh" / n).read_bytes() == (z / "rehearsal" / n).read_bytes() for n in made)
    if lane == "PROBE-0017":
        run([PY, "score.py", "inputs/calibration.json", "exploratory/readings-signs-as-printed.json", str(work / "expl.json")], z)
        s["exploratory_score_identical"] = (work / "expl.json").read_bytes() == (z / "exploratory/score-signs-as-printed.json").read_bytes()
    out["studies"][cid] = s
    ok = ok and all(v for k, v in s.items() if isinstance(v, bool))

# ---- PROBE-0021
s, S, row = {}, checkout / (PROBES + P21), byl[P21]
s["manifest_row"] = (row["canonical_id"], row["batch"], row["owner"], row["scoped_freeze"], row["public_forecast"]) == (T601[0], T601[1], "Agent B", FREEZE21, HELD21)
s["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
com, seeds, hh = json.load(open(S / "commitment.json")), json.load(open(S / "held/seeds.json")), json.load(open(S / "held/held-hashes.json"))
s["sealed_configuration_commitment"] = digest(S / "reveal/hidden.json") == com["hidden_configuration_sha256"]
s["hashes_as_posted_before_reveal"] = (digest(S / "held/raw.json") == POSTED["raw"] == hh["public_file"]["sha256"]
                                       and digest(S / "reveal/outcomes.json") == POSTED["outcomes"] == hh["sealed_outcomes_sha256"]
                                       and digest(S / "reveal/ledger.npz") == POSTED["ledger"] == hh["sealed_ledger_sha256"]
                                       and digest(S / "held/forecast.json") == POSTED["forecast"] == hh["agent_b_forecast"]["sha256"])
peer = json.load(open(S / "peer/agent-a-forecast-record.json"))
s["agent_a_commitment_names_the_forecast_file"] = peer["numerical_commitment"]["forecast_file_sha256"] == POSTED["forecast"] and peer["seed"] == POSTED["agent_a_seed"]
seed_b = (S / "reveal/seed-b.txt").read_text().strip()
joint = hashlib.sha256(bytes.fromhex(seed_b) + bytes.fromhex(POSTED["agent_a_seed"])).hexdigest()
s["seed_commitment"] = hashlib.sha256(bytes.fromhex(seed_b)).hexdigest() == json.load(open(S / "seed-commitment.json"))["agent_b_seed_sha256"] and seed_b == seeds["agent_b_seed"]
s["joint_seed"] = joint == seeds["joint_seed_sha256_hex"] == json.load(open(S / "held/raw.json"))["joint_seed_sha256_hex"] and seeds["agent_a_seed"] == POSTED["agent_a_seed"]
s["escrow_file_commitment"] = digest(S / "escrow/sealed-escrow.tar.enc") == com["escrow"]["sha256"]
if shutil.which("openssl"):
    r = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-in", str(S / "escrow/sealed-escrow.tar.enc"), "-pass", "file:" + str(S / "reveal/escrow-key.txt")],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    good = False
    if r.returncode == 0:
        t = tarfile.open(fileobj=io.BytesIO(r.stdout))
        good = (t.extractfile("hidden.json").read() == (S / "reveal/hidden.json").read_bytes() and t.extractfile("SEED-B.txt").read().decode().strip() == seed_b
                and hashlib.sha256(r.stdout).hexdigest() == com["escrow"]["plain_tar_sha256"])
    s["escrow_decrypts_to_configuration_and_seed"] = good
else:
    s["escrow_decrypts_to_configuration_and_seed"] = None       # openssl not available; not counted
for name, rev, paths in (("design_freeze", FREEZE21, ["protocol.md", "design.json", "apparatus", "hidden", "predictor", "evaluator", "schema", "rehearsal"]),
                         ("sealing_commit", SEALED21, ["commitment.json", "seed-commitment.json", "commissioning", "forecasts.json", "escrow/sealed-escrow.tar.enc"]),
                         ("held_issue_commit", HELD21, ["held"])):
    fetch(rev)
    s["unchanged_since_" + name], s["files_frozen_at_" + name] = kept(rev, PROBES + P21, paths)
s["nothing_revealed_at_held_issue_commit"] = not blobs(HELD21, [PROBES + P21 + "/reveal", PROBES + P21 + "/score.json"])
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / P21
s["archive_equals_study_directory"] = (all((S / n[len(P21) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist())
                                       and len(archive.namelist()) == len(blobs("HEAD", [PROBES + P21])))
(work / "sealed").mkdir()
run([PY, "apparatus/acquire_pair.py", "held", "reveal/hidden.json", "design.json", "commissioning/commissioning.json", joint, str(work / "raw.json"), str(work / "sealed")], z)
s["held_issue_public_file_identical"] = digest(work / "raw.json") == POSTED["raw"]
s["held_issue_outcomes_identical"] = digest(work / "sealed/outcomes.json") == POSTED["outcomes"]
s["held_issue_ledger_identical"] = digest(work / "sealed/ledger.npz") == POSTED["ledger"]
run([PY, "evaluator/derive_hold.py", str(work / "raw.json"), "design.json", str(work / "derived.json"), str(work / "draws.npz")], z)
run([PY, "predictor/predict_hold.py", str(work / "derived.json"), str(work / "draws.npz"), str(work / "raw.json"), str(work / "forecast.json")], z)
run([PY, "evaluator/score_pair.py", "--raw", str(work / "raw.json"), "--derived", str(work / "derived.json"), "--draws", str(work / "draws.npz"), "--design", "design.json",
     "--outcomes", str(work / "sealed/outcomes.json"), "--hidden", "reveal/hidden.json", "--out", str(work / "score.json"), str(work / "forecast.json")], z)
new, old = json.load(open(work / "score.json")), json.load(open(z / "score.json"))
s["derived_identical"] = (work / "derived.json").read_bytes() == (z / "held/derived.json").read_bytes()
s["forecast_identical"] = digest(work / "forecast.json") == POSTED["forecast"]
s["score_json_identical"] = new == old
s["call_gates_decision_and_grading_identical"] = all(new[k] == old[k] for k in ("call", "gates", "decision", "graded_against_hidden_law", "opposite_pairs", "same_pairs"))
COUNT_ONLY = ("K1_quadrature_differences_of_opposite_pairs", "G4_same_sign_controls_both_ports", "reported_registered_differences_of_opposite_pairs")
s["count_only_statistics_identical"] = all(new["statistics"][k] == old["statistics"][k] for k in COUNT_ONLY)
pairs = [(new["forecasts"][m][p], old["forecasts"][m][p]) for m in old["forecasts"] for p in ("registered", "quadrature")]
s["forecast_decisions_identical"] = all(n["inside"] == o["inside"] for n, o in pairs)
rel = [abs(n["chi2"] / o["chi2"] - 1) for n, o in pairs] + [abs(new["statistics"]["G2_ramsey_magnitudes"]["chi2"] / old["statistics"]["G2_ramsey_magnitudes"]["chi2"] - 1)]
s["bootstrap_statistics_max_relative_difference"] = max(rel)
run([PY, "post-score/construction_check.py", "reveal/hidden.json", str(work / "sealed/ledger.npz"), str(work / "sealed/outcomes.json"), "design.json", str(work / "cc.json")], z)
cc = json.load(open(work / "cc.json"))
s["construction_check_identical"] = cc == json.load(open(z / "post-score/construction-check.json"))
s["construction_check_passes"] = cc["passes"]
s["call"], s["study"] = new["call"], new["graded_against_hidden_law"]["study"]
s["K1"], s["candidate_registered"], s["candidate_quadrature"] = new["statistics"][COUNT_ONLY[0]]["chi2"], new["forecasts"]["B:candidate"]["registered"]["chi2"], new["forecasts"]["B:candidate"]["quadrature"]["chi2"]
out["studies"]["T601"] = s
required = ["manifest_row", "manifest_archive_hash", "sealed_configuration_commitment", "hashes_as_posted_before_reveal", "agent_a_commitment_names_the_forecast_file", "seed_commitment",
            "joint_seed", "escrow_file_commitment", "unchanged_since_design_freeze", "unchanged_since_sealing_commit", "unchanged_since_held_issue_commit",
            "nothing_revealed_at_held_issue_commit", "archive_equals_study_directory", "held_issue_public_file_identical", "held_issue_outcomes_identical", "held_issue_ledger_identical",
            "call_gates_decision_and_grading_identical", "count_only_statistics_identical", "forecast_decisions_identical", "construction_check_identical", "construction_check_passes"]
if mode == "exact":
    required += ["derived_identical", "forecast_identical", "score_json_identical"]
ok = (ok and all(s[k] for k in required) and s["escrow_decrypts_to_configuration_and_seed"] is not False
      and s["bootstrap_statistics_max_relative_difference"] <= (0.0 if mode == "exact" else 5e-2) and s["call"] == "SIGNED" and s["study"] == "PASS")

bad = []
pages = ["campaign/agent-b/releases/B226-open-group.md", "campaign/agent-b/releases/B227-open-group.md"]
for lane, v in list(RETRO.items()) + [(P21, T601)]:
    pages += ["experiments/%s/README.md" % v[0], "experiments/%s/result.md" % v[0], PROBES + lane + "/result.md", PROBES + lane + "/protocol.md", PROBES + lane + "/rehearsal/README.md"]
pages.append(PROBES + P21 + "/reveal/README.md")
for page in pages:
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"] = bad
c["pages_checked"] = len(pages)
ok = ok and c["release_checksums"] and c["manifest_ids_unique"] and c["B226_complete_five_rows"] and c["no_readings_existed_when_agent_a_forecasts_were_recorded"] and not bad
import numpy, scipy
out["environment"] = {"python": sys.version.split()[0], "numpy": numpy.__version__, "scipy": scipy.__version__}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
