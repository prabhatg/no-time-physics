#!/usr/bin/env python3
"""Describe and recover exact standalone SHA-1 Git locks from their unchanged source files."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

FORMAT = "git-lock-objects-v1"


def git(directory, *args, data=None):
    return subprocess.check_output(["git", "-C", str(directory), *args], input=data)


def object_id(kind, data):
    return hashlib.sha1(f"{kind} {len(data)}\0".encode("ascii") + data).hexdigest()


def source_path(root, relative):
    path = (root / relative).resolve()
    if not path.is_relative_to(root) or Path(relative).is_absolute() or ".." in Path(relative).parts:
        raise ValueError(f"invalid source path {relative}")
    return path


def export(bundle, files):
    with TemporaryDirectory() as temp:
        git(temp, "clone", "-q", "--bare", str(bundle.resolve()), ".")
        refs = {name: oid for oid, name in (line.split() for line in
                git(temp, "bundle", "list-heads", str(bundle.resolve())).decode().splitlines())}
        heads = git(temp, "symbolic-ref", "HEAD").decode().strip()
        commits, trees, blobs = {}, {}, {}
        files = files.resolve()

        def visit_tree(tree, prefix):
            entries = []
            for row in git(temp, "ls-tree", "-z", tree).split(b"\0")[:-1]:
                meta, name = row.split(b"\t", 1)
                mode, kind, oid = meta.decode().split()
                name = name.decode()
                entries.append(dict(mode=mode, kind=kind, id=oid, name=name))
                relative = str(prefix / name)
                if kind == "tree":
                    visit_tree(oid, prefix / name)
                elif kind == "blob":
                    path = source_path(files, relative)
                    if path.is_file() and object_id("blob", path.read_bytes()) == oid:
                        blobs[oid] = relative
                else:
                    raise ValueError(f"unsupported object {kind} {relative}")
            trees[tree] = entries

        for commit in git(temp, "rev-list", "--topo-order", "--reverse", "--all").decode().splitlines():
            raw = git(temp, "cat-file", "commit", commit).decode()
            commits[commit] = raw
            visit_tree(raw.splitlines()[0].removeprefix("tree "), Path())
        missing = {e["id"] for entries in trees.values() for e in entries
                   if e["kind"] == "blob" and e["id"] not in blobs}
        if missing:
            raise ValueError(f"historic file versions missing from supplied source directory: {sorted(missing)}")
        return dict(format=FORMAT, head=heads, refs=refs, commits=commits, trees=trees, blobs=blobs)


def recover(manifest, files, dest):
    if manifest["format"] != FORMAT:
        raise ValueError("unknown manifest format")
    dest.mkdir(exist_ok=False)
    git(dest, "init", "--bare", "--quiet", "--object-format=sha1", ".")
    files = files.resolve()

    def put(kind, oid, data):
        reconstructed = git(dest, "hash-object", "-t", kind, "-w", "--stdin", data=data).decode().strip()
        if reconstructed != oid:
            raise ValueError(f"{kind} content does not match {oid} (received {reconstructed})")

    for oid, name in manifest["blobs"].items():
        put("blob", oid, source_path(files, name).read_bytes())
    for oid, entries in manifest["trees"].items():
        raw = b"".join(e["mode"].lstrip("0").encode("ascii") + b" " + e["name"].encode()
                       + b"\0" + bytes.fromhex(e["id"]) for e in entries)
        put("tree", oid, raw)
    for oid, raw in manifest["commits"].items():
        put("commit", oid, raw.encode())
    for name, oid in manifest["refs"].items():
        if name != "HEAD":
            git(dest, "check-ref-format", name)
            git(dest, "update-ref", name, oid)
    git(dest, "symbolic-ref", "HEAD", manifest["head"])
    if git(dest, "rev-parse", "HEAD").decode().strip() != manifest["refs"]["HEAD"]:
        raise ValueError("HEAD does not resolve to its recorded commit")
    git(dest, "fsck", "--full", "--strict")
    if set(git(dest, "rev-list", "--all").decode().splitlines()) != set(manifest["commits"]):
        raise ValueError("reachable commits differ from manifest")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    ex = sub.add_parser("export", help="build readable metadata without copying source bodies")
    ex.add_argument("--bundle", type=Path, required=True)
    ex.add_argument("--output", type=Path, required=True)
    ver = sub.add_parser("verify", help="reconstruct every Git object and run strict fsck")
    ver.add_argument("--manifest", type=Path, required=True)
    ver.add_argument("--recover", type=Path, help="retain a bare repository at a new path")
    for p in (ex, ver):
        p.add_argument("--files", type=Path, required=True)
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        dest = Path(temp) / "recovered.git"
        if args.action == "export":
            manifest = export(args.bundle, args.files)
            recover(manifest, args.files, dest)
            args.output.write_text(json.dumps(manifest, indent=2) + "\n")
        else:
            manifest = json.loads(args.manifest.read_text())
            recover(manifest, args.files, args.recover or dest)
        print(f"Verified {len(manifest['commits'])} commits, {len(manifest['trees'])} trees, "
              f"{len(manifest['blobs'])} source blobs, HEAD {manifest['refs']['HEAD']}")


if __name__ == "__main__":
    main()
