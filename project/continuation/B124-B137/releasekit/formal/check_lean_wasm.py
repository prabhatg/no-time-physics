"""Replay ClockRecords with the pinned npm WASM distribution on a Linux host with Node."""
import argparse
import base64
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile

EXPECTED = "fwsXryqKhZjiebUFqqXghk2kDgZynYYB2KyEr3HJ1p5Z2y7iq7QKzOkKVGY5UKqqHb3jjBs0j69HdC657ORfCQ=="
HERE = Path(__file__).resolve().parent


def run(bundle):
    with bundle.open("rb") as stream:
        actual = base64.b64encode(hashlib.file_digest(stream, "sha512").digest()).decode()
    if actual != EXPECTED:
        raise ValueError("The npm tarball SHA-512 does not match lean4-wasm@0.0.0")
    # This pinned build makes the host /tmp visible to its WASM filesystem.
    with tempfile.TemporaryDirectory(prefix="clock-records-", dir="/tmp") as temp:
        root = Path(temp)
        with tarfile.open(bundle) as archive:
            for name in ("package/lean.js", "package/lean.wasm", "package/lean-lib.tar.gz"):
                archive.extract(name, root, filter="data")
        library = root/"library"
        library.mkdir()
        with tarfile.open(root/"package/lean-lib.tar.gz") as archive:
            for member in archive:
                if member.isfile() and not member.name.split("/")[-1].startswith("._"):
                    archive.extract(member, library, filter="data")
        shutil.copy(HERE/"ClockRecords.lean", root)
        env = {**os.environ, "LEAN_PATH": str(library)}
        command = ["node", "package/lean.js", "-j", "2", "ClockRecords.lean"]
        process = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True)
        output = process.stdout + process.stderr
        names = ("ClockRecords.transferAlongWord.", "ClockRecords.recordObstruction.")
        if (process.returncode or "hasErrors = false" not in output or
                not all(name in output for name in names) or ": error" in output or "sorry" in output):
            raise RuntimeError(output[-4000:])
        print("lean4-wasm@0.0.0, compiler commit 38f3c0c45b8df6da2652faff6dcaa15afb5a6981")
        for name in names:
            print(f"checked {name[:-1]}")
        print("Compiler exit 0, frontend reports hasErrors = false.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("npm_tarball", type=Path)
    run(parser.parse_args().npm_tarball.resolve())
