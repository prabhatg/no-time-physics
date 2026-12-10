"""Agent B · verify a pushed revision of G652 (PROBE-0026, B229) in a fresh partial clone.

Usage: python3 verify_g652.py <commit sha> <empty checkout dir> > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the B226 to B229 lane checksum lists.  Standard library only.  Checks:
  the four lane checksum lists; the manifest row and archive hash; the study ZIP equals the study directory;
  every file frozen at the design freeze, with both forecasts, is the same blob now, and no readings file or score
    existed then;
  the readings file is the blob of its transcription commit, at which no score existed;
  score.json is the blob of the scoring commit (scored once);
  the scorer rerun from the extracted ZIP reproduces score.json (byte for byte on Python 3.12 or later; every
    verdict and list identical and every number to 1e-9 on earlier interpreters, whose sum() rounds differently),
    with the registered verdict, the control flagged and no radar reading beyond the limit;
  the synthetic rehearsal and the checks after the score are reproduced the same way;
  the predicted parallax and the z of the gravitational reading are redone independently with decimal arithmetic;
  every relative link of the new pages resolves.
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY, LANE, CID = sys.executable, "PROBE-0026", "G652"
BASE = "campaign/agent-b/probes/" + LANE
FREEZE, READINGS, SCORED = ("bec99ca62b15351ca966bce2b691888ebfba1de5", "a051c9b5f78fa321aa2180669a54340a394d8f7a", "4058c6bdad6a0fbacddab6c807af312ec5da7ba6")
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
                                                                                         "experiments/%s/result.md" % CID, "campaign/agent-b/releases/verify_g652.py"))
rows = []
for g in GROUPS:
    rows += list(csv.DictReader(open(checkout / ("campaign/releases/%s.csv" % g))))
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["manifest_archive_hashes_of_agent_b_rows"] = all(digest(checkout / r["archive"]) == r["archive_sha256"] for r in rows if r["owner"] == "Agent B" and r["archive"].endswith(".zip"))
row = {r["lane_id"]: r for r in rows}[LANE]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
S = checkout / BASE
s["manifest_row"] = (row["canonical_id"], row["batch"], row["owner"], row["scoped_freeze"], row["public_forecast"], row["scoped_score"]) == (CID, "B229", "Agent B", FREEZE, FREEZE, SCORED)
s["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
now = blobs("HEAD", [BASE])
for rev in (FREEZE, READINGS, SCORED):
    fetch(rev)
at_freeze = blobs(FREEZE, [BASE])
s["unchanged_since_design_freeze"], s["files_frozen"] = bool(at_freeze) and all(now.get(k) == v for k, v in at_freeze.items()), len(at_freeze)
s["both_forecasts_in_the_freeze"] = BASE + "/peer/agent-a-review-and-forecast.json" in at_freeze and BASE + "/forecasts.json" in at_freeze
s["no_reading_or_score_at_the_freeze"] = BASE + "/inputs/readings.json" not in at_freeze and BASE + "/score.json" not in at_freeze
at_readings = blobs(READINGS, [BASE])
rd = BASE + "/inputs/readings.json"
s["readings_are_the_blob_of_the_transcription_commit"] = at_readings.get(rd) is not None and at_readings.get(rd) == now.get(rd)
s["no_score_existed_at_transcription"] = BASE + "/score.json" not in at_readings
at_score = blobs(SCORED, [BASE])
s["score_is_the_blob_of_the_scoring_commit"] = at_score.get(BASE + "/score.json") is not None and at_score.get(BASE + "/score.json") == now.get(BASE + "/score.json")
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / LANE
s["archive_equals_study_directory"] = all((S / n[len(LANE) + 1:]).read_bytes() == archive.read(n) for n in archive.namelist()) and len(archive.namelist()) == len(now)
exact_bytes = sys.version_info >= (3, 12)
run([PY, "score.py", "inputs/register.json", "inputs/readings.json", str(work / "score.json")], z)
score, kept = json.load(open(work / "score.json")), json.load(open(z / "score.json"))
s["score_reproduced"] = close(score, kept)
s["score_identical_bytes"] = (work / "score.json").read_bytes() == (z / "score.json").read_bytes() if exact_bytes else "not expected before Python 3.12"
s["verdict"] = score["verdict"]
s["verdict_as_registered"] = score["verdict"] == "FAIL-TRANSFER: 4 of 6 scored primary readings beyond the limit (triangulation 3, gravitational 1)"
s["primary_beyond"] = score["primary_beyond"]
s["campaigns_beyond"] = score["campaigns_with_a_primary_reading_beyond"]
s["control_flagged"] = score["control"]["flagged"]
s["no_radar_reading_beyond"] = score["reported_apart_from_the_verdict"]["R"]["beyond"] == [] and score["reported_apart_from_the_verdict"]["R"]["scored"] == 4
s["eleven_scored_four_kept_in_the_denominator"] = score["scored"] == 11 and len(score["not_read"]) == 4 and score["registered"] == 15
s["rival_standings"] = [score["rival_R1"]["standing"], score["rival_R1"]["standing_from_marginal_sum"]]
s["fail_transfer_under_every_registered_sensitivity"] = (score["sensitivity"]["unlabelled_uncertainties_widened_as_probable_errors"]["verdict"].startswith("FAIL-TRANSFER")
    and all(v["verdict"].startswith("FAIL-TRANSFER") for v in score["sensitivity"]["radius_grid"].values())
    and all(v["verdict"].startswith("FAIL-TRANSFER") for v in score["sensitivity"]["leave_one_campaign_out"].values()))
run([PY, "make_synthetic.py", "../inputs/register.json", str(work / "reh")], z / "rehearsal")
made = sorted(p.name for p in (work / "reh").iterdir())
s["rehearsal_reproduced"] = len(made) == 13 and all(close(json.load(open(work / "reh" / n)), json.load(open(z / "rehearsal" / n))) for n in made)
run([PY, "extras.py", "../inputs/register.json", "../inputs/readings.json", "../score.json", str(work / "extras.json")], z / "post-score")
s["checks_after_the_score_reproduced"] = close(json.load(open(work / "extras.json")), json.load(open(z / "post-score/extras.json")))
from decimal import Decimal as D, getcontext
getcontext().prec = 40
reg = json.load(open(z / "inputs/register.json")); rdg = {h["id"]: h for h in json.load(open(z / "inputs/readings.json"))["held_out"]}
tau, c, a = D(reg["calibration"]["light_seconds"]), D(reg["inputs"]["c_km_per_s"]), D(reg["inputs"]["primary_radius_km"])
x = a / (tau * c)
asin = x + x ** 3 / 6 + 3 * x ** 5 / 40
pi_arcsec = asin * D(648000) / D("3.14159265358979323846264338327950288")
sig_tau = D(reg["calibration"]["u_light_seconds"]) / D("0.6745")
sig_pi = pi_arcsec * sig_tau / tau
rabe = (D(rdg["D-RABE-1950"]["value"]) - pi_arcsec) / ((D(rdg["D-RABE-1950"]["u"]) / D("0.6745")) ** 2 + sig_pi ** 2).sqrt()
s["predicted_parallax_decimal"], s["z_rabe_decimal"] = float(pi_arcsec), float(rabe)
s["arithmetic_matches_the_score"] = abs(float(pi_arcsec) - score["prediction"]["parallax_arcsec"]) < 1e-10 and abs(float(rabe) - score["held_out"]["D-RABE-1950"]["z"]) < 1e-8

bad = []
pages = ["campaign/agent-b/releases/B229-open-group.md", "experiments/%s/README.md" % CID, "experiments/%s/result.md" % CID, BASE + "/result.md", BASE + "/protocol.md", BASE + "/first-design/README.md"]
for page in pages:
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c_, s_ = out["checks"], out["study"]
c_["relative_links_broken"], c_["pages_checked"] = bad, len(pages)
ok = all(v for v in c_.values() if isinstance(v, bool)) and not bad and all(v for v in s_.values() if isinstance(v, bool))
out["environment"] = {"python": sys.version.split()[0]}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
