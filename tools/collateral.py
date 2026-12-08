"""Verify the imported checkpoint or reconstruct an published project file."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

def copy_verified(entry, dest=None):
    digest = hashlib.sha256()
    size = 0
    for stored in entry["files"]:
        with (ROOT / stored).open("rb") as src:
            while block := src.read(1024 * 1024):
                digest.update(block)
                size += len(block)
                if dest is not None:
                    dest.write(block)
    if size != entry["size"] or digest.hexdigest() != entry["sha256"]:
        raise ValueError(f"Checksum or length mismatch: {entry['path']}")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("verify")
    restore = sub.add_parser("restore")
    restore.add_argument("project_path")
    restore.add_argument("output", type=Path)
    args = parser.parse_args()
    entries = json.loads((ROOT / "docs/import-manifest.json").read_text())["files"]
    if args.cmd == "verify":
        for entry in entries:
            copy_verified(entry)
        print(f"Verified {len(entries)} published project files.")
        return
    found = next((e for e in entries if e["path"] == args.project_path), None)
    if found is None:
        parser.error("Unknown project path")
    try:
        with args.output.open("xb") as dest:
            try:
                copy_verified(found, dest)
            except Exception:
                dest.close()
                args.output.unlink()
                raise
    except FileExistsError:
        parser.error("Choose a new output path")
    print(args.output)
if __name__ == "__main__":
    main()
