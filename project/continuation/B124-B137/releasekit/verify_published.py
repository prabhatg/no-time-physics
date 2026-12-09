#!/usr/bin/env python3
"""Compare a fetched release commit with an independently replayed local release overlay."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit

import release


def entries(repo, revision):
    data = {}
    for row in release.git(repo,"ls-tree","-r","-z",revision).split(b"\0"):
        if row:
            meta, name = row.split(b"\t",1)
            mode, typ, oid = meta.decode().split()
            data[name.decode()] = (mode,oid)
    return data


def link_targets(path, content):
    block = False
    for line in content.splitlines():
        if line.lstrip().startswith(("```","~~~")):
            block = not block
        if block:
            continue
        for target in re.findall(r"!?(?:\[[^\]\n]*\])\((?:<([^>]+)>|([^\s)]+))(?:\s+[\"'][^\"']*[\"'])?\)",line):
            value = unquote(target[0] or target[1])
            url = urlsplit(value)
            if not url.path or url.scheme or url.netloc or value.startswith("mailto:"):
                continue
            if url.path.startswith("/"):
                yield url.path.lstrip("/")
            else:
                yield posixpath.normpath(posixpath.join(str(PurePosixPath(path).parent), url.path))


def verify(repo, ref, overlay, batch, remote=False):
    tip = release.git(repo,"rev-parse",ref+"^{commit}").decode().strip()
    if remote:
        line = release.git(repo,"ls-remote","origin","refs/heads/main").decode().split()
        release.require(line and line[0]==tip,f"fetched commit {tip} differs from advertised main {line}")
    tree = entries(repo,tip)
    own = release.files_in(overlay)
    for name,p in own.items():
        contents = p.read_bytes()
        oid = hashlib.sha1(f"blob {len(contents)}\0".encode()+contents).hexdigest()
        release.require(name in tree and tree[name][1]==oid,f"published blob differs from replayed file: {name}")
    prev = release.git(repo,"rev-parse",tip+"^").decode().strip()
    changed = set(release.git(repo,"diff","--name-only",prev,tip).decode().splitlines())
    release.require(not changed-set(own),f"release includes unrelated paths {changed-set(own)}")
    release.require(f"docs/evidence_B{batch}.md" in changed, f"missing versioned index in B{batch}")
    release.require(own["docs/evidence.md"].read_bytes()==own[f"docs/evidence_B{batch}.md"].read_bytes(),
                    "live index differs from its release snapshot")
    previous = entries(repo,prev)
    old_broken = set()
    directories = {str(parent) for filename in tree for parent in PurePosixPath(filename).parents}
    count = 0
    for name,p in own.items():
        if not name.endswith(".md"):
            continue
        old = set()
        if name in previous:
            old = set(link_targets(name,release.commit_file(repo,name,prev).decode()))
        for target in link_targets(name,p.read_text()):
            if target not in tree and target not in directories:
                if target in old:
                    old_broken.add((name,target))
                    continue
                raise ValueError(f"unresolved public tree link {name} -> {target}")
            count += 1
    # Re-read the original ZIP blobs from the fetched commit, using the per-batch
    # SHA-256 recorded by the independent clean-replay process.
    manifest = release.commit_file(repo,f"docs/B{batch}_checksums.sha256",tip).decode()
    sums = {}
    for line in manifest.splitlines():
        digest,name = line.split(maxsplit=1)
        actual = hashlib.sha256(release.commit_file(repo,name,tip)).hexdigest()
        release.require(actual==digest and actual==release.sha(own[name]),f"archive mismatch at {name}")
        sums[name]=actual
    release.require(len(sums)==5, "release needs exactly five original study ZIPs")
    if batch==137:
        manifest=release.commit_file(repo,"docs/B118-B137_originals.sha256",tip).decode().splitlines()
        release.require(len(manifest)==100,"expected 100 original archive hashes")
        for item in manifest:
            digest,filename=item.split(maxsplit=1)
            release.require(hashlib.sha256(release.commit_file(repo,filename,tip)).hexdigest()==digest,
                            f"cumulative original ZIP hash changed at {filename}")
    if batch==137 and "project/B118-B137.zip" in own:
        name="project/B118-B137.zip"
        download = release.commit_file(repo,"docs/B118-B137_download.sha256",tip).decode().split()[0]
        release.require(hashlib.sha256(release.commit_file(repo,name,tip)).hexdigest()==download,"aggregate hash changed")
    return {"batch":batch,"commit":tip, "verified_files":len(own), "resolved_internal_links":count,
            "previously_unresolved_links":sorted(old_broken), "original_archives":sums}


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch",type=int)
    parser.add_argument("overlay",type=Path)
    parser.add_argument("repo",type=Path)
    parser.add_argument("ref")
    parser.add_argument("--remote",action="store_true",help="also compare read-only public main advertisement")
    args=parser.parse_args()
    print(json.dumps(verify(args.repo,args.ref,args.overlay,args.batch,args.remote),indent=2))
