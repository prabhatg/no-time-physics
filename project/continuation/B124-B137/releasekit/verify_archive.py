#!/usr/bin/env python3
"""Verify source history and repeat numerics from an individual experiment ZIP."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shlex
import stat
import subprocess
import sys
from tempfile import TemporaryDirectory
import zipfile


WRAPPERS = {"history.bundle", "SHA256SUMS", "replay-targets.txt", "replay.sh"}


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def safe_name(raw):
    name = PurePosixPath(raw)
    require(raw and not name.is_absolute() and all(
        part not in ("", ".", "..", ".git") for part in raw.split("/")
    ) and "\\" not in raw, f"unsafe or ambiguous path {raw!r}")
    return name.as_posix()


def extract(archive, dest):
    with zipfile.ZipFile(archive) as zf:
        names = set()
        for entry in zf.infolist():
            name = safe_name(entry.filename.rstrip("/"))
            mode = entry.external_attr >> 16
            require(name not in names, f"duplicate ZIP path {name}")
            require(stat.S_IFMT(mode) in (0, stat.S_IFREG, stat.S_IFDIR),
                    f"unexpected ZIP entry type at {name}")
            names.add(name)
            path = Path(zf.extract(entry, dest))
            if mode:
                path.chmod(mode & 0o777)
    return {n for n in names if (dest / n).is_file()}


def manifest(root, files):
    checksums = {}
    for line in (root / "SHA256SUMS").read_text().splitlines():
        m = re.fullmatch(r"([a-f0-9]{64}) [ *](.+)", line)
        require(m, f"unrecognized checksum row {line!r}")
        name = safe_name(m[2].removeprefix("./"))
        require(name not in checksums, f"repeated checksum for {name}")
        checksums[name] = m[1]
    require(set(checksums) == files - {"SHA256SUMS"},
            f"checksum coverage mismatch: {sorted(set(checksums) ^ (files-{'SHA256SUMS'}))}")
    for name, expected in checksums.items():
        require(digest(root / name) == expected, f"archive checksum mismatch for {name}")
    return checksums


def git(cwd, *args, env):
    return subprocess.check_output(["git", *args], cwd=cwd, env=env,
                                   stderr=subprocess.STDOUT).decode("utf-8").strip()


def history(root, files, temp, targets, env):
    bundle = str(root / "history.bundle")
    clone = temp / "history"
    git(temp, "clone", "--quiet", "--no-local", bundle, str(clone), env=env)
    git(clone, "bundle", "verify", bundle, env=env)
    git(clone, "fsck", "--full", "--strict", env=env)
    head = git(clone, "rev-parse", "HEAD", env=env)
    tracked = set(git(clone, "ls-files", env=env).splitlines())
    require(tracked <= files, f"history tracks paths missing from ZIP {sorted(tracked-files)}")
    require(files - tracked <= WRAPPERS,
            f"files without supporting result commit: {sorted(files-tracked-WRAPPERS)}")
    for name in tracked:
        require((clone / name).is_file() and not (clone / name).is_symlink()
                and digest(clone / name) == digest(root / name),
                f"result commit differs from archived {name}")

    parents = git(clone, "rev-list", "--reverse", "HEAD", env=env).splitlines()
    require(len(parents) > 1, "no protocol ancestor")
    freezes = []
    for rev in parents[:-1]:
        names = set(git(clone, "ls-tree", "-r", "--name-only", rev, env=env).splitlines())
        protocols = {n for n in names if "protocol" in Path(n).name.lower()}
        sources = {n for n in names if Path(n).suffix in (".py", ".jl", ".R", ".rs", ".cc", ".cpp")}
        if protocols and sources and any(t not in names for t in targets):
            freezes.append((rev, protocols, sources))
    require(freezes, "no ancestor with protocol and source predating at least one replay output")
    first, protocols, sources = freezes[0]
    changes = git(clone, "diff", "--name-only", first, head, "--",
                  *sorted(protocols | sources), env=env).splitlines()
    return {"history_head": head, "freeze": first, "commits": len(parents),
            "frozen_source_or_protocol_changed_at_head": changes}


def replay(archive):
    with TemporaryDirectory(prefix="physics-replay-") as base:
        temp = Path(base)
        root = temp / "extracted"
        root.mkdir()
        files = extract(archive, root)
        require(WRAPPERS <= files, f"missing required files {sorted(WRAPPERS-files)}")
        checksums = manifest(root, files)
        targets = []
        for line in (root / "replay-targets.txt").read_text().splitlines():
            s = line.strip()
            if s and not s.startswith("#"):
                targets.append(safe_name(s.removeprefix("./")))
        require(targets and len(set(targets)) == len(targets), "empty or duplicated replay targets")
        require(set(targets) <= files - WRAPPERS, "missing or unexpected replay targets")
        runtime = temp / "runtime"
        runtime.mkdir()
        env = os.environ.copy()
        env.update({"HOME": str(runtime), "TMPDIR": str(runtime), "MPLCONFIGDIR": str(runtime / "mpl"),
                    "XDG_CACHE_HOME": str(runtime / "cache"), "PYTHONPATH": "", "PYTHONDONTWRITEBYTECODE": "1",
                    "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1",
                    "NUMEXPR_NUM_THREADS": "1", "GIT_CONFIG_NOSYSTEM": "1", "LC_ALL": "C.UTF-8",
                    "MPLBACKEND": "Agg", "PYTHONHASHSEED": "0"})
        report = history(root, files, temp, targets, env)
        for name in targets:
            (root / name).unlink()
        p = subprocess.run(["bash", "replay.sh"], cwd=root, env=env, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, text=True, errors="replace")
        require(p.returncode == 0, f"replay exit {p.returncode}: {p.stdout[-1700:]}")
        for name, expected in checksums.items():
            require((root / name).is_file(), f"missing or unregenerated file {name}")
            require(digest(root / name) == expected, f"post-replay SHA-256 mismatch for {name}")
        return {"archive": archive.name, "archive_sha256": digest(archive),
                "verified_manifest_entries": len(checksums), "regenerated_files": len(targets),
                **report}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", nargs="+", type=Path)
    args = parser.parse_args()
    failures = []
    for archive in args.archives:
        try:
            report = replay(archive.resolve())
            print(json.dumps(report, sort_keys=True), flush=True)
        except (ValueError, OSError, subprocess.CalledProcessError, zipfile.BadZipFile) as e:
            if isinstance(e, subprocess.CalledProcessError):
                detail = (e.output or b"").decode(errors="replace")
            else:
                detail = ""
            failures.append(archive.name)
            print(json.dumps({"archive": archive.name, "error": str(e), "details": detail}),
                  file=sys.stderr, flush=True)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
