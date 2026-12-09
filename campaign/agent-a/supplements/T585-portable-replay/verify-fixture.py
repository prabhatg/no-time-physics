#!/usr/bin/env python3
"""Run the T585 portability fixture against a repository checkout."""

import argparse
from pathlib import Path
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo",
        type=Path,
        help="repository root; inferred when this supplement is installed in its release path",
    )
    arguments = parser.parse_args()
    supplement = Path(__file__).resolve().parent
    repository = (
        arguments.repo.resolve()
        if arguments.repo
        else supplement.parents[3]
    )
    command = [
        sys.executable,
        str(supplement / "replay-portable.py"),
        str(repository / "campaign/agent-a/studies/LAW-0024"),
        "--fixture",
        str(supplement / "portable-fixture.json"),
        "--archive",
        str(repository / "campaign/agent-a/archives/LAW-0024.zip"),
    ]
    return subprocess.run(command, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
