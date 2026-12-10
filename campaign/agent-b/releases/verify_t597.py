"""Agent B · verify a pushed revision of T597 (PROBE-0014) in a fresh partial clone.

Usage: python3 verify_t597.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests and the
canonical folders named in the lane checksum list (read after checkout).  Verifies the lane checksums, the manifest's
archive hash, the sealed-configuration and instrument commitments, both seed commitments, that Agent A's forecast
file is the blob Agent A committed at 736de360 before the held run, and the hashes of the held records that were
posted on issue 72 before the reveal; checks that every file frozen at the design freeze and at the forecast commit
is unchanged; decrypts the escrow when openssl is present; validates relative links; extracts the study ZIP into a new
directory and reruns the instrument on the revealed configuration (commissioning and held records), the forecast
rules and the scorer with the peer file.
--mode exact    regenerated records, forecasts and score must equal the committed ones (runtime in environment.txt)
--mode bounded  (default) regenerated counts identical; forecast means identical to 1e-9; verdict, checks and every
                inside/outside decision identical; every Q within 1e-2 relative.  The 1,600-draw bootstrap draws a
                different multinomial stream on other NumPy versions: Agent B measured 9.9e-4 on NumPy 2.3.5,
                SciPy 1.17.1, with the three-route frequency part at 19.80 against the limit of 20.09
"""
import csv, gzip, hashlib, io, json, os, pathlib, re, shutil, subprocess, sys, tarfile, tempfile, zipfile

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
PY, P9 = sys.executable, "campaign/agent-b/probes/PROBE-0014"
DESIGN_FREEZE = "177f1f6d74fd8edc27337b7f9b0b9b9dbc48d999"
AGENT_A_FORECAST = ("736de360c1e384ec25bc4d62006d8ae7a5159ee8", "campaign/agent-a/peer/PROBE-0014/forecast.json")
POSTED = {"held.json": "02d909f3dceacde88af16fd70b84ddcd53ea6ed5f9fb1d609260a3b1ae596f39",          # issue 72, before the reveal
          "events": "3c041b13539590250718036f7255c136f24acff6287e67948038f3139c51d98c",
          "SEEDS.json": "f96fcfec632e6f82cb0c64c4ca9f797a883c2a4ec31c143c84046efecc37ad7a",
          "a_commitment": "f318a889bd3fd00caabe92041049b26b03da9be69d7f4721061d98e62e8a9088"}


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


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases"], checkout)
run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", sha], checkout)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "mode": mode, "checks": {}}
assert out["commit"] == sha
c = out["checks"]
lines = [l.split(None, 1) for l in (checkout / "campaign/agent-b/releases/B226.sha256").read_text().splitlines() if l.strip()]
canonical = sorted({"/".join(name.strip().split("/")[:2]) for _, name in lines if name.strip().startswith("experiments/")})
run(["git", "sparse-checkout", "add"] + canonical, checkout)
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
rows = list(csv.DictReader(open(checkout / "campaign/releases/B226.csv")))
row = [r for r in rows if r["canonical_id"] == "T597"][0]
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
S = checkout / P9
com, seeds = json.load(open(S / "commitment.json")), json.load(open(S / "reveal/SEEDS.json"))
c["sealed_configuration_commitment"] = digest(S / "reveal/config.json") == com["config_sha256"]
c["instrument_commitment"] = digest(S / "instrument.py") == com["instrument_sha256"]
c["seed_commitments"] = (all(hashlib.sha256(bytes.fromhex(seeds[w + "_salt"]) + bytes.fromhex(seeds[w + "_seed"])).hexdigest() == seeds[w + "_commitment"] for w in "ab")
                         and seeds["b_commitment"] == json.load(open(S / "seed-commitment.json"))["b_commitment"])
c["held_seed_bound_to_forecast_commit"] = seeds["forecast_commit"] == row["public_forecast"]
prov = json.load(open(S / "held/held-provenance.json"))
events = gzip.open(S / "held/held-events.tsv.gz").read()
c["held_hashes_as_posted_before_reveal"] = (digest(S / "held/held.json") == POSTED["held.json"] == prov["counts_sha256"]
                                            and hashlib.sha256(events).hexdigest() == POSTED["events"] == prov["events_uncompressed_sha256"]
                                            and digest(S / "reveal/SEEDS.json") == POSTED["SEEDS.json"] == prov["seeds_sha256"])
peer = json.load(open(S / "peer/agent-a-forecast-record.json"))
run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", AGENT_A_FORECAST[0]], checkout)
theirs = blobs(AGENT_A_FORECAST[0], [AGENT_A_FORECAST[1]]).get(AGENT_A_FORECAST[1])
c["agent_a_forecast_is_the_blob_it_committed_before_the_held_run"] = (theirs == run(["git", "hash-object", str(S / "peer/agent-a-forecast.json")], checkout).strip()
                                                                    and digest(S / "peer/agent-a-forecast.json") == peer["forecast_file_sha256"])
c["agent_a_seed"] = seeds["a_commitment"] == POSTED["a_commitment"] == peer["seed"]["commitment"]
PEERS = ["agent-a-forecast.json"]
# files frozen before the held run must be the same blobs now
for name, rev, paths in (("design_freeze", DESIGN_FREEZE, ["instrument.py", "forecast.py", "score.py", "protocol.md", "rehearsal"]),
                         ("forecast_commit", row["public_forecast"], ["commitment.json", "seed-commitment.json", "commissioning", "forecasts.json", "escrow/sealed-escrow.tar.enc"])):
    run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", rev], checkout)
    then, now = blobs(rev, [P9 + "/" + p for p in paths]), blobs("HEAD", [P9 + "/" + p for p in paths])
    c["unchanged_since_" + name] = bool(then) and then == now
    c["files_frozen_at_" + name] = len(then)
c["design_freeze_is_manifest_freeze"] = row["scoped_freeze"] == DESIGN_FREEZE
key = re.findall(r"^[0-9a-f]{64}$", (S / "escrow/README.md").read_text(), re.M)
if shutil.which("openssl") and len(key) == 1:
    kf = pathlib.Path(tempfile.mkdtemp()) / "KEYFILE"
    kf.write_text(key[0] + "\n")
    r = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-iter", "200000", "-in", str(S / "escrow/sealed-escrow.tar.enc"), "-pass", "file:" + str(kf)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    ok_escrow = False
    if r.returncode == 0:
        t = tarfile.open(fileobj=io.BytesIO(r.stdout))
        b = json.loads(t.extractfile("b-seed.json").read())
        ok_escrow = t.extractfile("config.json").read() == (S / "reveal/config.json").read_bytes() and b["b_seed"] == seeds["b_seed"] and b["b_salt"] == seeds["b_salt"]
    c["escrow_decrypts_to_configuration_and_seed"] = ok_escrow
else:
    c["escrow_decrypts_to_configuration_and_seed"] = None       # openssl not available; not counted
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
bad = []
for page in ("experiments/T597/README.md", "experiments/T597/result.md", P9 + "/result.md", P9 + "/protocol.md", P9 + "/rehearsal/README.md", P9 + "/escrow/README.md",
             "campaign/agent-b/releases/B226-open-group.md"):
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"] = bad
work = pathlib.Path(tempfile.mkdtemp())
archive = zipfile.ZipFile(checkout / row["archive"])
archive.extractall(work)
z = work / "PROBE-0014"
c["archive_equals_study_directory"] = (all((S / n[len("PROBE-0014/"):]).read_bytes() == archive.read(n) for n in archive.namelist())
                                       and len(archive.namelist()) == len(blobs("HEAD", [P9])))
run([PY, "instrument.py", "commission", "reveal/config.json", str(work / "comm")], z)
c["commissioning_counts_identical"] = json.load(open(work / "comm/commissioning.json")) == json.load(open(z / "commissioning/commissioning.json"))
c["commissioning_events_identical"] = gzip.open(work / "comm/commissioning-events.tsv.gz").read() == gzip.open(z / "commissioning/commissioning-events.tsv.gz").read()
run([PY, "forecast.py", str(work / "comm/commissioning.json"), str(work / "fc.json")], z)
fc_new, fc_old = json.load(open(work / "fc.json")), json.load(open(z / "forecasts.json"))
c["forecasts_identical"] = fc_new == fc_old
c["forecast_means_identical"] = all(max(abs(a - b) for a, b in zip(fc_new["models"][m]["mean"], fc_old["models"][m]["mean"])) <= 1e-9 for m in fc_old["models"])
run([PY, "instrument.py", "held", "reveal/config.json", "reveal/SEEDS.json", str(work / "held")], z)
c["held_counts_identical"] = json.load(open(work / "held/held.json")) == json.load(open(z / "held/held.json"))
c["held_events_identical"] = hashlib.sha256(gzip.open(work / "held/held-events.tsv.gz").read()).hexdigest() == POSTED["events"]
run([PY, "score.py", str(work / "fc.json"), str(work / "held/held.json"), str(work / "score.json")] + ["peer/" + n for n in PEERS], z)
new, old = json.load(open(work / "score.json")), json.load(open(z / "score.json"))
c["verdict_and_checks_identical"] = new["verdict"] == old["verdict"] and new["checks"] == old["checks"]
pairs = [(new["models"][k], v) for k, v in old["models"].items()] + [(new["peers"][k], v) for k, v in old["peers"].items()]
c["decisions_identical"] = all(n["inside"] == o["inside"] for n, o in pairs)
c["Q_max_relative_difference"] = max(abs(n["Q"] / o["Q"] - 1) for n, o in pairs)
c["score_json_identical"] = new == old
c["verdict"] = new["verdict"]
c["candidate_Q"] = new["models"]["four_pairs"]["Q"]
c["three_route_frequency_part"] = new["models"]["three_route"]["Q_frequencies"]
c["peer_Q"] = {n: new["peers"][n]["Q"] for n in PEERS}
required = ["release_checksums", "manifest_ids_unique", "manifest_archive_hash", "sealed_configuration_commitment", "instrument_commitment", "seed_commitments",
            "held_seed_bound_to_forecast_commit", "held_hashes_as_posted_before_reveal", "agent_a_forecast_is_the_blob_it_committed_before_the_held_run", "agent_a_seed",
            "unchanged_since_design_freeze", "unchanged_since_forecast_commit", "design_freeze_is_manifest_freeze", "archive_equals_study_directory",
            "commissioning_counts_identical", "held_counts_identical", "forecast_means_identical", "verdict_and_checks_identical", "decisions_identical"]
if mode == "exact":
    required += ["commissioning_events_identical", "forecasts_identical", "held_events_identical", "score_json_identical"]
ok = (all(c[k] for k in required) and not bad and c["escrow_decrypts_to_configuration_and_seed"] is not False
      and c["Q_max_relative_difference"] <= (0.0 if mode == "exact" else 1e-2))
import numpy, scipy
out["environment"] = {"python": sys.version.split()[0], "numpy": numpy.__version__, "scipy": scipy.__version__}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
