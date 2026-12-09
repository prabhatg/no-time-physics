"""Assemble every published B222 original from this checkout and the common manifest."""
from pathlib import Path
import argparse
import csv
import hashlib
import io
import zipfile


release = Path(__file__).resolve().parent
repo = release.parent.parent
options = argparse.ArgumentParser(description=__doc__)
options.add_argument("output", nargs="?", type=Path, default=Path("B222-originals.zip"))
options.add_argument("--manifest", type=Path, default=release / "B222.csv", help="use a dated immutable manifest to reconstruct a previous partial group")
args = options.parse_args()
manifest = args.manifest.read_bytes()
rows = list(csv.DictReader(io.StringIO(manifest.decode("utf-8"))))
target = args.output
if target.exists():
    raise SystemExit(f"Choose a fresh output path: {target}")
verified = {}
for row in rows:
    name = row["lane_id"] + ".zip"
    data = (repo / row["archive"]).read_bytes()
    if name in verified or hashlib.sha256(data).hexdigest() != row["archive_sha256"]:
        raise ValueError(f"Duplicate or checksum mismatch: {name}")
    verified[name] = data

with zipfile.ZipFile(target, "x", compression=zipfile.ZIP_STORED) as output:
    for name, data in {"B222.csv": manifest, **verified}.items():
        info = zipfile.ZipInfo(name, (2026, 12, 9, 0, 0, 0))
        info.external_attr = 0o644 << 16
        output.writestr(info, data)
print(hashlib.sha256(target.read_bytes()).hexdigest(), target)
