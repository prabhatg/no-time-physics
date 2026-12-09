"""Replay the 100 original B178–B197 ZIPs and check their public files and scoped histories.

From a full repository checkout, run
    python tools/verify_b178_b197.py . --out /tmp/clock-audit --jobs 4
The output directory receives one Bnnn-recovery.jsonl file per batch.
Use --staged when the input has a separate Bnnn/files tree for each batch.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import tempfile
import zipfile

import numpy
import scipy


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.PIPE)


def load_replayer(path):
    spec = importlib.util.spec_from_file_location("archive_replayer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.replay


def check_loose_and_history(archive, loose):
    with zipfile.ZipFile(archive) as original:
        archived = set(original.namelist())
        if len(archived) != len(original.namelist()):
            raise ValueError(f"{archive.name}: duplicate archive member")
        for name in archived:
            if (loose / name).read_bytes() != original.read(name):
                raise ValueError(f"{loose.name}: loose member differs: {name}")
        # Nested independent extensions may be added to the public directory later.
        loose_extra = sorted(p.relative_to(loose).as_posix() for p in loose.rglob("*")
                             if p.is_file() and p.relative_to(loose).as_posix() not in archived)
        record = json.loads(original.read("archive-history.json"))
        with tempfile.TemporaryDirectory() as temp:
            history = Path(temp) / "scoped"
            subprocess.run(["git", "clone", "-q", str(loose / "history.bundle"), str(history)], check=True)
            freeze = record["freeze"]
            head = record["head"]
            git(history, "fsck", "--strict", "--no-progress")
            commits = int(git(history, "rev-list", "--count", head))
            if commits != record["commits"] or freeze == head:
                raise ValueError(f"{loose.name}: scoped history length")
            frozen = set(git(history, "ls-tree", "-r", "--name-only", freeze).decode().splitlines())
            forecasts = sorted(frozen & {"forecast.csv", "forecasts.csv", "forecasts.json"})
            observations = frozen & {"scores.csv", "readings.csv", "trial-ledger.csv", "result.md", "summary.json"}
            if len(forecasts) != 1 or "protocol.md" not in frozen or observations:
                raise ValueError(f"{loose.name}: pre-score protocol, forecast or observations")
            differences = set(git(history, "diff", "--name-only", freeze, head).decode().splitlines())
            changed = sorted(differences & frozen)
            if changed != sorted(record["changed_since_freeze"]):
                raise ValueError(f"{loose.name}: undeclared frozen-file change")
            forecast = forecasts[0]
            return dict(forecast=forecast, frozen_forecast_sha256=sha256(git(history, "show", f"{freeze}:{forecast}")),
                        frozen_protocol_sha256=sha256(git(history, "show", f"{freeze}:protocol.md")),
                        archive_members_compared_with_loose=len(archived), loose_extra=loose_extra,
                        history_commits=commits, changed_since_freeze=changed)


def verify_one(batch, files, path, expected, replay):
    archive = files / path
    experiment = archive.name.split("_")[0]
    loose = files / "experiments" / experiment
    checked = check_loose_and_history(archive, loose)
    replay_record = replay(archive, expected)
    replay_record.update(checked, batch=batch, experiment=experiment, status="pass",
                         python=platform.python_version(), numpy=numpy.__version__, scipy=scipy.__version__)
    return replay_record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--staged", action="store_true")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--first", type=int, default=178)
    parser.add_argument("--last", type=int, default=197)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--overlay", action="store_true", help="write Bnnn/files/docs/replay within --out")
    options = parser.parse_args()
    base = options.repository.resolve()
    if not (178 <= options.first <= options.last <= 197) or options.jobs < 1:
        parser.error("choose an inclusive batch range within 178–197 and a positive number of workers")
    source = base / "B178/files" if options.staged else base
    replay = load_replayer(source / "tools/replay_original_archive.py")
    jobs = {}
    results = {}
    ids = set()
    errors = []
    with ThreadPoolExecutor(options.jobs) as pool:
        for n in range(options.first, options.last + 1):
            batch = f"B{n}"
            files = base / batch / "files" if options.staged else base
            manifest = files / f"docs/{batch}_checksums.sha256"
            entries = manifest.read_text().splitlines()
            if len(entries) != 5:
                raise ValueError(f"{batch}: expected five originals")
            for entry in entries:
                expected, path = entry.split("  ", 1)
                if not re.fullmatch(r"project/[TG][0-9]+_experiment\.zip", path) or path in ids:
                    raise ValueError(f"{batch}: duplicate or unexpected original: {path}")
                ids.add(path)
                jobs[pool.submit(verify_one, batch, files, path, expected, replay)] = (batch, path)
            results[batch] = []
        for future in as_completed(jobs):
            batch, path = jobs[future]
            try:
                row = future.result()
            except Exception as exc:
                row = dict(batch=batch, archive=path, status="error", detail=str(exc))
                errors.append(row)
                print(json.dumps(row), flush=True)
            results[batch].append(row)
            if len(results[batch]) == 5:
                folder = options.out / batch / "files/docs/replay" if options.overlay else options.out
                folder.mkdir(parents=True, exist_ok=True)
                rows = sorted(results[batch], key=lambda r: r["archive"])
                log = folder / f"{batch}-recovery.jsonl"
                log.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
                print(f"{batch}: {sum(r['status'] == 'pass' for r in rows)}/5 clean replays", flush=True)
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
