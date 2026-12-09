"""Restore one offline study and verify the reassembled bytes and three public trees."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def git(directory, *arguments):
    return subprocess.check_output(["git", *arguments], cwd=directory, text=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lane", choices=("PROBE-0001", "PROBE-0002"))
    parser.add_argument("destination", type=Path, help="new directory for the bundle and its clone")
    args = parser.parse_args()
    source = Path(__file__).resolve().parent
    studies = json.loads((source / "provenance.json").read_text())["studies"]
    study = next(row for row in studies if row["lane"] == args.lane)
    if args.lane == "PROBE-0001":
        transport = json.loads((source / "bundle-parts.json").read_text())
        if (transport["output"], transport["bytes"], transport["sha256"]) != (
            study["bundle"], study["bytes"], study["sha256"]
        ):
            raise ValueError("Part manifest does not match the original T578 bundle receipt")
        parts = transport["parts"]
    else:
        parts = [dict(file=study["bundle"], bytes=study["bytes"], sha256=study["sha256"])]

    out = args.destination.resolve()
    out.mkdir(parents=True, exist_ok=False)
    bundled = out / study["bundle"]
    digest = hashlib.sha256()
    with bundled.open("xb") as writer:
        for row in parts:
            content = (source / row["file"]).read_bytes()
            if len(content) != row["bytes"] or hashlib.sha256(content).hexdigest() != row["sha256"]:
                raise ValueError(f"Size or SHA-256 mismatch for {row['file']}")
            writer.write(content)
            digest.update(content)
    if bundled.stat().st_size != study["bytes"] or digest.hexdigest() != study["sha256"]:
        raise ValueError("Restored bundle differs from the original receipt")
    checkout = out / "study"
    git(out, "clone", "-q", str(bundled), str(checkout))
    git(checkout, "bundle", "verify", str(bundled))
    git(checkout, "fsck", "--full", "--strict")
    chain = git(checkout, "rev-list", "--reverse", "HEAD").splitlines()
    if chain != [s["reconstructed_commit"] for s in study["snapshots"]]:
        raise ValueError("Restored commit chain differs from the three recorded snapshots")
    for commit, snapshot in zip(chain, study["snapshots"]):
        if git(checkout, "rev-parse", commit + "^{tree}") != snapshot["original_subtree"]:
            raise ValueError(f"Wrong {snapshot['stage']} tree in {commit}")
    print(f"{args.lane} {bundled.stat().st_size} bytes, SHA-256 {digest.hexdigest()}")
    print("Offline clone, strict fsck and all three original public tree IDs verified.")


if __name__ == "__main__":
    main()
