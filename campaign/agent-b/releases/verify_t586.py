"""Agent B · verify a pushed revision of T586 (PROBE-0006) in a fresh partial clone.

Usage: python3 verify_t586.py <commit sha> <empty checkout dir> > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane, the shared manifest and
experiments/T586.  Verifies the lane's B223 checksums and the manifest's archive hash, validates relative links
of the pages added for T586, extracts the study ZIP into a new directory and reruns score.py from the ZIP.  The
scorer is pure decimal arithmetic, so the regenerated score must be byte-identical on any Python 3.
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1")
P6 = "campaign/agent-b/probes/PROBE-0006"


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode:
        sys.exit("FAILED %s\n%s" % (" ".join(map(str, cmd)), r.stdout))
    return r.stdout


def digest(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases", "experiments/T586", "experiments/G644"], checkout)
run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", sha], checkout)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "checks": {}}
assert out["commit"] == sha
c = out["checks"]
lines = [l.split(None, 1) for l in (checkout / "campaign/agent-b/releases/B223.sha256").read_text().splitlines() if l.strip()]
c["release_checksums"] = all(digest(checkout / name.strip()) == h for h, name in lines)
c["release_checksum_files"] = len(lines)
row = [r for r in csv.DictReader(open(checkout / "campaign/releases/B223.csv")) if r["canonical_id"] == "T586"][0]
c["manifest_archive_hash"] = digest(checkout / row["archive"]) == row["archive_sha256"]
tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
bad = []
for page in ("experiments/T586/README.md", "experiments/T586/result.md", P6 + "/result.md", P6 + "/protocol.md", "campaign/agent-b/releases/B223-open-group.md"):
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append("%s -> %s" % (page, target))
c["relative_links_broken"] = bad
work = pathlib.Path(tempfile.mkdtemp())
zipfile.ZipFile(checkout / row["archive"]).extractall(work)
z = work / "PROBE-0006"
run([sys.executable, "score.py", "inputs/source-values.json", str(work / "score.json")], z)
c["score_byte_identical"] = (work / "score.json").read_bytes() == (z / "score.json").read_bytes()
c["zip_score_equals_checkout_score"] = (z / "score.json").read_bytes() == (checkout / P6 / "score.json").read_bytes()
s = json.load(open(work / "score.json"))
c["verdict"] = s["verdict"]
c["extraction_audit"] = s["checks"]["A_extraction_audit"]
ok = c["release_checksums"] and c["manifest_archive_hash"] and not bad and c["score_byte_identical"] and c["zip_score_equals_checkout_score"] and c["extraction_audit"]
out["environment"] = {"python": sys.version.split()[0]}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1))
sys.exit(0 if ok else 1)
