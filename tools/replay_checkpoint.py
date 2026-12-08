"""Verify and replay an extracted experiment with a protocol and checkpoint Git bundle."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile


def git(directory, *args):
    return subprocess.check_output(["git", "-C", directory, *args], text=True).strip()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest(path):
    return {
        name: checksum
        for checksum, name in (s.split("  ", 1) for s in path.read_text().splitlines())
    }


def verify_files(root, expected):
    for name, checksum in expected.items():
        if digest(root / name) != checksum:
            raise ValueError(f"Checksum mismatch in {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", type=Path)
    args = parser.parse_args()
    experiment = args.experiment.resolve()
    expected = manifest(experiment / "manifest.sha256")
    verify_files(experiment, expected)
    record = json.loads((experiment / "history.json").read_text())
    with tempfile.TemporaryDirectory() as temporary:
        checkout = Path(temporary) / "history"
        subprocess.run(["git", "clone", "-q", "-b", "checkpoint",
                        experiment / "history.bundle", checkout], check=True)
        if git(checkout, "rev-parse", "HEAD") != record["checkpoint_commit"]:
            raise ValueError("Checkpoint commit mismatch")
        frozen = git(checkout, "rev-parse", "origin/preregistration")
        if frozen != record["protocol_commit"]:
            raise ValueError("Preregistration commit mismatch")
        subprocess.run(["git", "-C", checkout, "merge-base", "--is-ancestor",
                        frozen, "HEAD"], check=True)
        for item in git(checkout, "ls-files").splitlines():
            if item not in expected or digest(checkout / item) != expected[item]:
                raise ValueError(f"Archival copy differs from Git checkpoint: {item}")
        subprocess.run(["git", "-C", checkout, "checkout", "-q", frozen], check=True)
        for item in git(checkout, "ls-files").splitlines():
            if item not in expected or digest(checkout / item) != expected[item]:
                raise ValueError(f"Registered input differs from archive: {item}")
        environment = dict(os.environ, LC_ALL="C", MPLBACKEND="Agg",
                           PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0",
                           OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
                           MKL_NUM_THREADS="1", NUMEXPR_NUM_THREADS="1")
        subprocess.run(["bash", "replay.sh"], cwd=experiment, env=environment, check=True)
        for supplement in record.get("supplemental_replays", []):
            folder = experiment / supplement
            subprocess.run(["bash", "replay.sh"], cwd=folder, env=environment, check=True)
        verify_files(experiment, expected)
    print(f"{experiment.name}: verified both Git revisions, checksums and scientific replay.")


if __name__ == "__main__":
    main()
