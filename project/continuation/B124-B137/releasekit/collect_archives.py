#!/usr/bin/env python3
"""Collect the 100 original experiment ZIPs from one Git commit after checking each SHA-256."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import zipfile


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def collect(repo, rev, output):
    commit = git(repo, "rev-parse", "--verify", rev + "^{commit}").decode().strip()
    def blob(path):
        return git(repo, "cat-file", "blob", f"{commit}:{path}")

    manifest = blob("docs/B118-B137_originals.sha256")
    expected = {f"project/T{i}_experiment.zip" for i in range(320,370)}
    expected |= {f"project/G{i}_experiment.zip" for i in range(383,433)}
    seen = set()
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as scratch:
        temporary = Path(scratch)/"originals.zip"
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_STORED) as bundle:
            for line in manifest.decode().splitlines():
                match = re.fullmatch(r"([a-f0-9]{64})  (project/[TG][0-9]+_experiment\.zip)",line)
                if not match:
                    raise ValueError(f"unexpected checksum row: {line!r}")
                digest, name = match.groups()
                if name not in expected or name in seen:
                    raise ValueError(f"unexpected or duplicate archive: {name}")
                payload = blob(name)
                if hashlib.sha256(payload).hexdigest() != digest:
                    raise ValueError(f"archive hash mismatch: {name}")
                bundle.writestr(name, payload)
                seen.add(name)
            if expected != seen:
                raise ValueError(f"missing {len(expected-seen)} original archives")
            bundle.writestr("docs/B118-B137_originals.sha256",manifest)
            bundle.writestr("docs/replay/verify_archive.py",blob("docs/replay/verify_archive.py"))
            for batch in range(118,138):
                name = f"docs/replay/B{batch}.jsonl"
                bundle.writestr(name,blob(name))
            bundle.writestr("README.md", f"# Original archives from commit {commit}\n\n"
                            "From this extracted directory, run `sha256sum -c docs/B118-B137_originals.sha256`. "
                            "Each original ZIP contains source, protocol, frozen history, data, environment and "
                            "replay command. To replay an archive use `python3 docs/replay/verify_archive.py "
                            "project/T320_experiment.zip` with the listed dependencies.\n")
        # Atomic creation also refuses to overwrite an existing download.
        os.link(temporary, output)
    print(f"Verified and collected {len(seen)} source archives from {commit} into {output}")


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path,help="new local ZIP file")
    parser.add_argument("--repo",type=Path,default=Path("."),help="Git checkout (default: current directory)")
    parser.add_argument("--ref",default="HEAD",help="release commit, ref, or tag")
    args=parser.parse_args()
    collect(args.repo.resolve(),args.ref,args.output.resolve())
