"""Verify one T- or G-series original ZIP and regenerate its declared outputs in a fresh directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.PIPE).decode().strip()


def replay(archive, archive_sha):
    if digest(archive) != archive_sha:
        raise ValueError(f"Invalid archive SHA-256: {archive.name}")
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp) / archive.name.split("_")[0]
        root.mkdir()
        with zipfile.ZipFile(archive) as z:
            for name in z.namelist():
                if Path(name).is_absolute() or ".." in Path(name).parts:
                    raise ValueError(name)
            z.extractall(root)
        manifest = dict(line.split("  ", 1)[::-1] for line in (root/"SHA256SUMS").read_text().splitlines())
        actual = {f.relative_to(root).as_posix() for f in root.rglob("*") if f.is_file()}
        if actual != set(manifest) | {"SHA256SUMS"}:
            raise ValueError("Manifest coverage")
        def check_manifest():
            for path, h in manifest.items():
                if digest(root/path) != h:
                    raise ValueError(f"{path} differs from manifest")
        check_manifest()
        record = json.loads((root/"archive-history.json").read_text())
        history = Path(temp)/"history"
        subprocess.run(["git","clone","-q",str(root/"history.bundle"),str(history)],check=True)
        if git(history,"rev-parse","HEAD") != record["head"]:
            raise ValueError("History head")
        git(history,"merge-base","--is-ancestor",record["freeze"],"HEAD")
        tracked = git(history,"ls-files").splitlines()
        for path in tracked:
            if digest(history/path) != manifest.get(path):
                raise ValueError(f"History content differs: {path}")
        targets = [p.strip() for p in (root/"replay-targets.txt").read_text().splitlines() if p.strip() and not p.startswith("#")]
        for target in targets:
            if target not in manifest:
                raise ValueError(f"Undeclared output: {target}")
            (root/target).unlink()
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", MPLBACKEND="Agg", LC_ALL="C")
        for path in record["executables"]:
            (root/path).chmod(0o755)
        proc = subprocess.run(["bash","replay.sh"],cwd=root,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        if proc.returncode:
            raise ValueError(f"{archive.name} replay failed: {proc.stdout[-2000:]}")
        check_manifest()
        return dict(archive=archive.name,archive_sha256=archive_sha,freeze=record["freeze"],history_head=record["head"],manifest_entries=len(manifest),regenerated_files=targets,frozen_files_changed=record["changed_since_freeze"],replay_output=proc.stdout.strip()[-1000:])


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("archive",type=Path)
    args.add_argument("sha256")
    opts = args.parse_args()
    print(json.dumps(replay(opts.archive,opts.sha256),sort_keys=True))
