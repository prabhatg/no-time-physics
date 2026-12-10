"""Agent B · verify a pushed revision of T593 (PROBE-0011) in a fresh partial clone.  Standard library only.

Usage: python3 verify_t593.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane and the shared manifests, then
the canonical folders named in the lane checksum list.  Verifies the lane checksums and the manifest's archive hash;
checks that every file frozen at the design freeze is the same blob now, that no held-out reading existed in the
study at the freeze, and that the transcribed readings were committed before the score existed; checks the six
registered identifiers, the single reading from outside Gran Sasso, and the sign of the entered readings against two
papers' own limits; validates relative links; extracts the study ZIP into a new directory and reruns the scorer on
the published readings and on the three synthetic rehearsal files.
--mode exact    regenerated score files must equal the committed ones as JSON
--mode bounded  (default) verdict and checks identical, every number within 1e-9 relative or 1e-12 absolute
"""
import csv, hashlib, json, math, os, pathlib, re, subprocess, sys, tempfile, zipfile

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1")
PY, P11 = sys.executable, "campaign/agent-b/probes/PROBE-0011"
TRANSCRIPTION = "4040f1175c1cd708251e2c9b1bfe5029eae39d5a"          # readings committed; the scorer had not been run
C = 299792458.0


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


def close(a, b):
    """True when two parsed JSON values agree; numbers to 1e-9 relative or 1e-12 absolute in bounded mode."""
    if isinstance(a, dict) and isinstance(b, dict):
        return set(a) == set(b) and all(close(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
    if isinstance(a, float) and isinstance(b, float) and mode == "bounded":
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)
    return a == b


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases"], checkout)
run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", sha], checkout)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "mode": mode, "checks": {}}
assert out["commit"] == sha
c = out["checks"]
lines = [l.split(None, 1) for l in (checkout / "campaign/agent-b/releases/B225.sha256").read_text().splitlines() if l.strip()]
canonical = sorted({"/".join(name.strip().split("/")[:2]) for _, name in lines if name.strip().startswith("experiments/")})
run(["git", "sparse-checkout", "add"] + canonical, checkout)
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
rows = list(csv.DictReader(open(checkout / "campaign/releases/B225.csv")))
row = [r for r in rows if r["canonical_id"] == "T593"][0]
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
S = checkout / P11
frozen = [P11 + "/" + p for p in ("protocol.md", "score.py", "inputs/calibration.json", "rehearsal")]
for rev in (row["scoped_freeze"], TRANSCRIPTION, row["scoped_score"]):
    run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", rev], checkout)
then = blobs(row["scoped_freeze"], frozen)
c["unchanged_since_design_freeze"] = bool(then) and then == blobs("HEAD", frozen)
c["files_frozen_at_design_freeze"] = len(then)
c["no_held_out_reading_at_the_freeze"] = P11 + "/inputs/readings.json" not in blobs(row["scoped_freeze"], [P11])
at_t, at_s, now = blobs(TRANSCRIPTION, [P11]), blobs(row["scoped_score"], [P11]), blobs("HEAD", [P11])
c["readings_committed_before_any_score"] = (P11 + "/inputs/readings.json" in at_t and P11 + "/score.json" not in at_t
                                            and at_t[P11 + "/inputs/readings.json"] == at_s[P11 + "/inputs/readings.json"] == now[P11 + "/inputs/readings.json"])
c["score_unchanged_since_scoring_commit"] = at_s[P11 + "/score.json"] == now[P11 + "/score.json"]
cal, readings = json.load(open(S / "inputs/calibration.json")), json.load(open(S / "inputs/readings.json"))
held = readings["held_out"]
c["six_registered_identifiers"] = [h["id"] for h in held] == [h["id"] for h in cal["held_out_sources"]] and len({h["id"] for h in held}) == 6
c["groups_as_registered"] = [h["shared_group"] for h in held] == [h["shared_group"] for h in cal["held_out_sources"]]
c["only_reading_outside_gran_sasso"] = [h["id"] for h in held if not h["shared_group"]]
by = {h["id"]: h for h in held}


def interval(h, dt, zq):
    k = C / h["baseline_m"] * 1e-9
    return (dt - zq * math.hypot(h["stat_ns"], h["sys_ns"])) * k, (dt + zq * math.hypot(h["stat_ns"], h["sys_ns"])) * k


lvd = interval(by["LVD-2012-bunched"], -by["LVD-2012-bunched"]["paper_value_main_text_ns"], 2.5758293035489004)       # paper: -3.8e-6 to 3.1e-6 at 99%
opera = interval(by["OPERA-2012-bunched-neutrino"], by["OPERA-2012-bunched-neutrino"]["dt_ns"], 1.6448536269514722)   # paper: -1.8e-6 to 2.3e-6 at 90%
c["signs_reproduce_the_papers_own_limits"] = (abs(lvd[0] + 3.8e-6) < 6e-8 and abs(lvd[1] - 3.1e-6) < 6e-8 and abs(opera[0] + 1.8e-6) < 6e-8 and abs(opera[1] - 2.3e-6) < 6e-8)
c["reversed_signs_entered"] = by["Borexino-2012-bunched"]["dt_ns"] == -by["Borexino-2012-bunched"]["paper_value_ns"] and by["LVD-2012-bunched"]["dt_ns"] == -by["LVD-2012-bunched"]["paper_value_ns"]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
bad = []
for page in ("experiments/T593/README.md", "experiments/T593/result.md", P11 + "/result.md", P11 + "/protocol.md", P11 + "/rehearsal/README.md",
             "campaign/agent-b/releases/B225-open-group.md"):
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
z = work / "PROBE-0011"
c["archive_equals_study_directory"] = (all((S / n[len("PROBE-0011/"):]).read_bytes() == archive.read(n) for n in archive.namelist())
                                       and len(archive.namelist()) == len(now))
for name, src, ref in (("score", "inputs/readings.json", "score.json"), ("rehearsal_one_speed", "rehearsal/synthetic-one-speed.json", "rehearsal/synthetic-one-speed-score.json"),
                       ("rehearsal_offset_2011", "rehearsal/synthetic-offset-2011.json", "rehearsal/synthetic-offset-2011-score.json"),
                       ("rehearsal_offset_3e-6", "rehearsal/synthetic-offset-3e-6.json", "rehearsal/synthetic-offset-3e-6-score.json")):
    run([PY, "score.py", "inputs/calibration.json", src, str(work / (name + ".json"))], z)
    new, old = json.load(open(work / (name + ".json"))), json.load(open(z / ref))
    c[name + "_verdict_and_checks_identical"] = new["verdict"] == old["verdict"] and new["checks"] == old["checks"]
    c[name + "_numbers_agree"] = close(new, old)
s = json.load(open(work / "score.json"))
c["verdict"] = s["verdict"]
c["pooled_eps"] = s["pooled_held_out"]["eps"]
c["candidate_z"] = s["candidate_one_speed"]["shared"]["z"]
c["rival_z"] = s["rival_carrier_offset"]["shared"]["z"]
ok = all(v for k, v in c.items() if isinstance(v, bool)) and not bad and c["only_reading_outside_gran_sasso"] == ["MINOS-2015"]
out["environment"] = {"python": sys.version.split()[0]}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
