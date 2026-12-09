"""Rebuild two portable study histories from their publicly committed subtree snapshots."""
import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile


PUBLIC = "https://github.com/prabhatg/no-time-physics"
MANIFEST_REV = "ff1846db72d733f1fda5feb2e9f2cab2ca9ce989"
STAGES = (("design", "scoped_freeze"), ("forecast", "public_forecast"), ("score", "scoped_score"))


def command(directory, *args, env=None, binary=False):
    result = subprocess.run(["git", *args], cwd=directory, env=env, capture_output=True)
    if result.returncode:
        raise RuntimeError(result.stderr.decode(errors="replace"))
    return result.stdout if binary else result.stdout.decode().strip()


def reconstruct(source, row, dest, stamp):
    lane = row["lane_id"]
    prefix = f"campaign/agent-b/probes/{lane}"
    stages = []
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        repo = folder / lane
        repo.mkdir()
        command(repo, "init", "-q", "-b", "reconstructed")
        author = "Agent A, post-score archive reconstruction"
        env = dict(os.environ, GIT_AUTHOR_NAME=author, GIT_COMMITTER_NAME=author,
                   GIT_AUTHOR_EMAIL="archive@users.noreply.github.com",
                   GIT_COMMITTER_EMAIL="archive@users.noreply.github.com",
                   GIT_AUTHOR_DATE=stamp, GIT_COMMITTER_DATE=stamp)
        parent = None
        for i, (stage, column) in enumerate(STAGES):
            original = row[column]
            upstream_tree = command(source, "rev-parse", f"{original}:{prefix}")
            snap = folder / f"snapshot-{i}"
            snap.mkdir()
            content = command(source, "archive", upstream_tree, binary=True)
            with tarfile.open(fileobj=io.BytesIO(content)) as archive:
                archive.extractall(snap, filter="data")
            index_env = dict(env, GIT_DIR=str(repo / ".git"), GIT_WORK_TREE=str(snap),
                             GIT_INDEX_FILE=str(folder / f"index-{i}"))
            command(snap, "-c", "core.autocrlf=false", "-c", "core.filemode=true",
                    "add", "--force", "--all", ".", env=index_env)
            tree = command(snap, "write-tree", env=index_env)
            assert tree == upstream_tree, f"subtree mismatch in {lane} {stage}"
            note = (f"Post-score reconstruction of {lane} {stage}\n\n"
                    f"Original-Public-Commit: {original}\nOriginal-Path: {prefix}\n"
                    f"Original-Subtree: {upstream_tree}\n")
            parents = ["-p", parent] if parent else []
            parent = command(repo, "commit-tree", tree, *parents, "-m", note, env=env)
            stages.append(dict(stage=stage, original_public_commit=original, original_subtree=tree,
                               reconstructed_commit=parent, file_count=len(
                                   command(repo, "ls-tree", "-r", "--name-only", parent).splitlines()),
                               source_url=f"{PUBLIC}/tree/{original}/{prefix}"))
        command(repo, "update-ref", "refs/heads/reconstructed", parent)
        bundle = dest / f"{lane}.bundle"
        command(repo, "bundle", "create", str(bundle), "refs/heads/reconstructed", "HEAD")
        command(repo, "bundle", "verify", str(bundle))
        restored = folder / "restored"
        command(folder, "clone", "-q", str(bundle), str(restored))
        command(restored, "fsck", "--full", "--strict")
        chain = command(restored, "rev-list", "--reverse", "HEAD").splitlines()
        assert chain == [s["reconstructed_commit"] for s in stages]
        for item in stages:
            assert command(restored, "rev-parse", item["reconstructed_commit"] + "^{tree}") == item["original_subtree"]
        return dict(lane=lane, canonical_id=row["canonical_id"], original_path=prefix, snapshots=stages,
                    bundle=bundle.name, sha256=hashlib.sha256(bundle.read_bytes()).hexdigest(),
                    bytes=bundle.stat().st_size)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path, help="repository containing the public revisions")
    ap.add_argument("destination", type=Path)
    args = ap.parse_args()
    source, dest = args.source.resolve(), args.destination.resolve()
    dest.mkdir(parents=True, exist_ok=True)
    manifest = command(source, "show", f"{MANIFEST_REV}:campaign/releases/B221.csv")
    rows = list(csv.DictReader(io.StringIO(manifest)))
    assert [r["lane_id"] for r in rows] == ["PROBE-0001", "PROBE-0002"]
    stamp = command(source, "show", "-s", "--format=%cI", MANIFEST_REV)
    record = dict(kind="Post-score reconstruction of three public per-study tree snapshots",
                  original_manifest_revision=MANIFEST_REV, fixed_reconstruction_timestamp=stamp,
                  studies=[reconstruct(source, row, dest, stamp) for row in rows])
    (dest / "provenance.json").write_text(json.dumps(record, indent=2) + "\n")
    print("Verified both three-snapshot bundles, all six original subtree IDs and clean-clone git fsck.")


if __name__ == "__main__":
    main()
