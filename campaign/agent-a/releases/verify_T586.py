"""Verify LAW-0025/T586 and the four-original B223 collection at a public commit.

Usage: python3 verify_T586.py <commit-sha> <new-empty-checkout>
"""
import csv
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile


def run(command, cwd):
    result = subprocess.run(command, cwd=cwd, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode:
        raise SystemExit("FAILED %s\n%s" % (" ".join(map(str, command)), result.stdout))
    return result.stdout


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


commit, checkout = sys.argv[1], Path(sys.argv[2]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-a", "campaign/agent-b/archives",
     "campaign/releases", "experiments/T586", "docs"], checkout)
run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", commit], checkout)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
assert run(["git", "rev-parse", "HEAD"], checkout).strip() == commit

rows = list(csv.DictReader(open(checkout / "campaign/releases/B223.csv")))
row = [entry for entry in rows if entry["canonical_id"] == "T586"]
assert len(row) == 1 and row[0]["lane_id"] == "LAW-0025"
archive = checkout / row[0]["archive"]
checks = {
    "manifest_has_four_unique_rows": len(rows) == 4 and len({r["lane_id"] for r in rows}) == 4,
    "archive_hash": sha(archive) == row[0]["archive_sha256"],
}
portfolio = list(csv.DictReader(open(checkout / "campaign/agent-a/releases/portfolio.csv")))
checks["portfolio_one_to_one"] = len([r for r in portfolio if r["lane_id"] == "LAW-0025" and r["canonical_experiment"] == "T586"]) == 1

work = Path(tempfile.mkdtemp())
with zipfile.ZipFile(archive) as package:
    assert all(not Path(name).is_absolute() and ".." not in Path(name).parts for name in package.namelist())
    package.extractall(work)
study = work / "LAW-0025"
run(["sha256sum", "-c", "SHA256SUMS"], study)
replay = run([sys.executable, "replay.py"], study)
checks["law25_replay"] = all(marker in replay for marker in (
    "PASS reveal commitment", "PASS commissioning counts and decompressed event stream",
    "PASS held counts and decompressed event stream", "PASS forecast.json",
    "PASS score.json", "PASS figure regenerated"))

collections = [
    (checkout / "campaign/releases/B223-first-two.zip", "3ea938cb867753d406891b6b4c8c08810424bebf972cd4846544e4984b400790"),
    (checkout / "campaign/releases/B223-third-fourth.zip", "111b34f3c4ad624ecf866701ad7270be5be82d367ad278d727435aac60b31565"),
]
checks["collection_hashes"] = all(sha(path) == digest for path, digest in collections)
expected = {
    "LAW-0023.zip": "a7829d94baba019597d895f54d8aad7d7bbcc2b31dfc28c1bb2b42d95364657b",
    "LAW-0024.zip": "9134c04c8c824de315bd312a8b4fc7557089f6cc60d5a8c77f89b87c7818497b",
    "PROBE-0005.zip": "e202ff406b7a6fa49c6944aa1c42ae3652f27b0d88898b0346569e4870573065",
    "LAW-0025.zip": "9653cb6031e58bf7395f236c9296e52f2158bf64e511e9f8fd455e2789a8c865",
}
seen = {}
for collection, _ in collections:
    with zipfile.ZipFile(collection) as package:
        for name in expected:
            if name in package.namelist():
                seen[name] = hashlib.sha256(package.read(name)).hexdigest()
checks["collection_members"] = seen == expected

checks["canonical_pages"] = all((checkout / path).is_file() for path in (
    "experiments/T586/README.md", "experiments/T586/result.md",
    "docs/B223-T586.md", "docs/evidence_B223-T586.md", "docs/theory-after-B223-T586.md"))
out = {"commit": commit, "checks": checks, "result": "PASS" if all(checks.values()) else "FAIL"}
print(json.dumps(out, indent=2))
raise SystemExit(0 if out["result"] == "PASS" else 1)
