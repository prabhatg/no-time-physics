"""Verify the B222 Agent A original collection in isolation, optionally rerun each study."""
import argparse
import csv
import hashlib
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true")
    parser.add_argument("--collection", type=Path, default=Path(__file__).with_name("B222-Agent-A-originals.zip"))
    args = parser.parse_args()
    release = args.collection.parent
    with (release / "B222.csv").open(newline="") as stream:
        rows = [r for r in csv.DictReader(stream) if r["owner"] == "Agent A"]
    require(len(rows) == len({r["canonical_id"] for r in rows}) == len({r["lane_id"] for r in rows}), "duplicate IDs")
    expected_collection_hash = (release / "B222-Agent-A-originals.sha256").read_text().split()[0]
    require(digest(args.collection.read_bytes()) == expected_collection_hash, "collection checksum")
    with zipfile.ZipFile(args.collection) as collection, tempfile.TemporaryDirectory(prefix="b222-originals-") as work:
        stage = Path(work)
        expected_names = {Path(row["archive"]).name for row in rows}
        require(set(collection.namelist()) == expected_names and len(collection.namelist()) == len(rows), "original inventory")
        for row in rows:
            lane = row["lane_id"]
            payload = collection.read(Path(row["archive"]).name)
            require(digest(payload) == row["archive_sha256"], lane + " original")
            with zipfile.ZipFile(io.BytesIO(payload)) as original:
                require(original.testzip() is None, lane + " CRC")
                for name in original.namelist():
                    require(not Path(name).is_absolute() and ".." not in Path(name).parts and Path(name).parts[0] == lane, "unexpected ZIP member")
                original.extractall(stage)
            folder = stage / lane
            manifest = next((p for p in (folder / "SHA256SUMS", folder / "manifest.sha256") if p.exists()), None)
            if manifest is not None:
                for line in manifest.read_text().splitlines():
                    sha, name = line.split(maxsplit=1)
                    selected=folder / name.strip().lstrip("*")
                    require(selected.resolve().is_relative_to(folder) and digest(selected.read_bytes()) == sha, lane + " " + name)
            history = stage / (lane + "-history")
            subprocess.run(["git", "clone", "--quiet", "--no-checkout", str(folder / "history.bundle"), str(history)], check=True)
            for col in ("scoped_freeze", "scoped_score"):
                subprocess.run(["git", "-C",str(history),"cat-file","-e",row[col]+"^{commit}"], check=True)
            subprocess.run(["git","-C",str(history),"merge-base","--is-ancestor",row["scoped_freeze"],row["scoped_score"]],check=True)
            if args.replay:
                if (folder / "replay.py").is_file():
                    cmd = [sys.executable, "replay.py"]
                else:
                    cmd = ["bash", "replay.sh"]
                subprocess.run(cmd, cwd=folder,check=True)
            print(f"PASS {row['canonical_id']} / {lane} original {digest(payload)}, scoped forecast precedes score",flush=True)


if __name__ == "__main__":
    main()
