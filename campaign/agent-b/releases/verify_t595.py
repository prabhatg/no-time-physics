"""Agent B · verify a pushed revision of T595 (PROBE-0013) in a fresh partial clone.  Standard library only.

Usage: python3 verify_t595.py <commit sha> <empty checkout dir> [--mode bounded|exact] > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifests, the
canonical folders named in the lane checksum list and the earlier supplement that holds the same table.  Verifies the
lane checksums and the manifest's archive hash; checks that every file frozen at the design freeze is the same blob
now, that no measured ratio existed in the study at the freeze, and that the transcribed ratios were committed
before the score existed; checks the 38 registered identifiers and the seven author-flagged ones; compares the
transcription, value for value, and the frozen clock pairs, label for label, with
supplements/B162-optical-network/ratios.csv; recomputes Agent A's salted commitment; validates relative links;
extracts the study ZIP into a new directory and reruns the scorer on the published ratios and on the three synthetic
rehearsal files, and the post-score sensitivity added after the merge.
--mode exact    regenerated score files must equal the committed ones as JSON
--mode bounded  (default) verdict and set decisions identical, every number within 1e-9 relative or 1e-12 absolute
"""
import csv, hashlib, json, math, os, pathlib, re, subprocess, sys, tempfile, zipfile
from decimal import Decimal

args = [a for a in sys.argv[1:] if not a.startswith("--")]
mode = "exact" if "exact" in " ".join(sys.argv) else "bounded"
sha, checkout = args[0], pathlib.Path(args[1]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1")
PY, P13, B162 = sys.executable, "campaign/agent-b/probes/PROBE-0013", "supplements/B162-optical-network"
TRANSCRIPTION = "19c40faeed38f6ecf74493aeafe031b736f6e452"          # ratios committed; the scorer had not been run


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


def decisions(s):
    return {k: (v["all_inside"], v["beyond_family_limit"], v["beyond_2.576"], v["n"]) for k, v in s["sets"].items()}


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases", B162], checkout)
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
row = [r for r in rows if r["canonical_id"] == "T595"][0]
c["manifest_ids_unique"] = len({r["canonical_id"] for r in rows}) == len(rows) and len({r["lane_id"] for r in rows}) == len(rows)
c["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
c["manifest_row_discloses_the_reused_dataset"] = "B162" in row["peer_review"]
S = checkout / P13
frozen = [P13 + "/" + p for p in ("protocol.md", "score.py", "inputs/calibration.json", "rehearsal")]
for rev in (row["scoped_freeze"], TRANSCRIPTION, row["scoped_score"]):
    run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", rev], checkout)
then = blobs(row["scoped_freeze"], frozen)
c["unchanged_since_design_freeze"] = bool(then) and then == blobs("HEAD", frozen)
c["files_frozen_at_design_freeze"] = len(then)
R, SC = P13 + "/inputs/readings.json", P13 + "/score.json"
c["no_measured_ratio_at_the_freeze"] = R not in blobs(row["scoped_freeze"], [P13])
at_t, at_s, now = blobs(TRANSCRIPTION, [P13]), blobs(row["scoped_score"], [P13]), blobs("HEAD", [P13])
c["ratios_committed_before_any_score"] = R in at_t and SC not in at_t and at_t[R] == at_s[R] == now[R]
c["score_unchanged_since_scoring_commit"] = at_s[SC] == now[SC]
cal, readings = json.load(open(S / "inputs/calibration.json")), json.load(open(S / "inputs/readings.json"))
held = readings["ratios"]
c["thirty_eight_registered_identifiers"] = [h["id"] for h in held] == [t["id"] for t in cal["table_2_rows"]] == list(range(1, 39))
flagged = cal["flagged_unreliable_by_the_authors"]["ids"]
c["primary_set_is_all_but_the_author_flagged"] = cal["sets"]["primary_31"] == [i for i in range(1, 39) if i not in flagged] and len(flagged) == 7
norm = lambda s: s.replace(" ", "").lower()
earlier = list(csv.DictReader(open(checkout / B162 / "ratios.csv")))
c["values_equal_the_earlier_extraction"] = len(earlier) == 38 and all(
    int(b["id"]) == h["id"] and b["ratio"] == h["value"] and int(b["uncertainty_last_digits"]) == int(h["uncertainty_last_digits"])
    and Decimal(b["fractional_u"]) == Decimal(str(h["u_frac"])) for b, h in zip(earlier, held))
c["frozen_pairs_equal_the_earlier_extraction"] = all(
    norm(b["numerator"]) == norm(t["clock_1"]) and norm(b["denominator"]) == norm(t["clock_2"]) and norm(b["method"]) == norm(t["link"])
    for b, t in zip(earlier, cal["table_2_rows"]))
rec = json.load(open(S / "peer/agent-a-forecast-record.json"))
c["peer_commitment_recomputed"] = hashlib.sha256(bytes.fromhex(rec["salt"]) + (S / "peer/agent-a-forecast.json").read_bytes()).hexdigest() == rec["sha256"]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
bad = []
for page in ("experiments/T595/README.md", "experiments/T595/result.md", P13 + "/result.md", P13 + "/protocol.md", P13 + "/rehearsal/README.md",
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
z = work / "PROBE-0013"
c["archive_equals_study_directory"] = (all((S / n[len("PROBE-0013/"):]).read_bytes() == archive.read(n) for n in archive.namelist())
                                       and len(archive.namelist()) == len(now))
for name, src, ref in (("score", "inputs/readings.json", "score.json"),
                       ("rehearsal_consistent", "rehearsal/synthetic-consistent.json", "rehearsal/synthetic-consistent-score.json"),
                       ("rehearsal_one_clock_off", "rehearsal/synthetic-one-clock-off.json", "rehearsal/synthetic-one-clock-off-score.json"),
                       ("rehearsal_understated", "rehearsal/synthetic-understated.json", "rehearsal/synthetic-understated-score.json")):
    run([PY, "-I", "score.py", "inputs/calibration.json", src, str(work / (name + ".json"))], z)
    new, old = json.load(open(work / (name + ".json"))), json.load(open(z / ref))
    c[name + "_verdict_and_decisions_identical"] = new["verdict"] == old["verdict"] and decisions(new) == decisions(old)
    c[name + "_numbers_agree"] = close(new, old)
run([PY, "-I", "sensitivity.py", "inputs/calibration.json", "score.json", str(work / "sensitivity.json")], z)       # post-score, not registered
sens = json.load(open(work / "sensitivity.json"))
c["post_score_sensitivity_reproduced"] = close(sens, json.load(open(z / "sensitivity.json")))
c["only_clock_whose_removal_clears_the_primary_set"] = sens["clocks_whose_removal_leaves_no_ratio_beyond_the_family_limit"]
s = json.load(open(work / "score.json"))
p = s["sets"]["primary_31"]
c["verdict"] = s["verdict"].split(":")[0]
c["missing_ids"] = s["missing_ids"]
c["primary_beyond_family_limit"] = p["beyond_family_limit"]
c["primary_beyond_2.576"] = p["beyond_2.576"]
c["primary_largest_abs_z"] = p["largest_abs_z"]
c["primary_family_limit_99"] = p["family_limit_99"]
c["rehearsal_verdicts"] = [json.load(open(work / (n + ".json")))["verdict"].split(":")[0]
                           for n in ("rehearsal_consistent", "rehearsal_one_clock_off", "rehearsal_understated")]
ok = (all(v for k, v in c.items() if isinstance(v, bool)) and not bad and c["verdict"] == "FAIL-TRANSFER" and c["missing_ids"] == []
      and c["primary_beyond_family_limit"] == [9, 12] and c["rehearsal_verdicts"] == ["PASS", "FAIL-TRANSFER", "FAIL-TRANSFER"])
out["environment"] = {"python": sys.version.split()[0]}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
