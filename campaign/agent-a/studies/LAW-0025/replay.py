"""Portable clean replay of LAW-0025 from the committed reveal."""
import argparse
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def run(cwd, *arguments):
    environment = dict(os.environ, OPENBLAS_NUM_THREADS="1")
    subprocess.run([sys.executable, *arguments], cwd=cwd, env=environment, check=True)


def exact_json(actual, reference):
    if json.loads(actual.read_text()) != json.loads(reference.read_text()):
        raise SystemExit(f"JSON mismatch: {reference.name}")


def bounded(actual, reference, name, atol=1e-10, rtol=1e-9):
    def compare(a, b, path):
        if isinstance(a, dict) and isinstance(b, dict):
            if set(a) != set(b):
                raise SystemExit(f"keys mismatch in {name}/{path}")
            for key in a:
                compare(a[key], b[key], f"{path}/{key}")
        elif isinstance(a, list) and isinstance(b, list):
            if len(a) != len(b):
                raise SystemExit(f"length mismatch in {name}/{path}")
            for index, (left, right) in enumerate(zip(a, b)):
                compare(left, right, f"{path}/{index}")
        elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
            if not math.isclose(a, b, abs_tol=atol, rel_tol=rtol):
                raise SystemExit(f"numeric mismatch in {name}/{path}: {a} != {b}")
        elif a != b:
            raise SystemExit(f"value mismatch in {name}/{path}")
    compare(json.loads(actual.read_text()), json.loads(reference.read_text()), "")


def raw_equal(actual, reference):
    left = gzip.decompress(actual.read_bytes())
    right = gzip.decompress(reference.read_bytes())
    if left != right:
        raise SystemExit(f"decompressed event mismatch: {reference.name}")


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--exact-render", action="store_true",
                    help="also require byte-identical SVG on the reference renderer")
args = parser.parse_args()

with tempfile.TemporaryDirectory() as directory:
    scratch = Path(directory)
    for name in ("apparatus.py", "verify_apparatus.py"):
        shutil.copyfile(ROOT / "apparatus" / name, scratch / name)
    for name in ("model.py", "forecast.py", "score.py", "plot.py", "reveal.json",
                 "commissioning.json", "commitment.json"):
        source = ROOT / name
        if not source.exists():
            source = ROOT / "apparatus" / name
        shutil.copyfile(source, scratch / name)

    commitment = json.loads((ROOT / "apparatus" / "commitment.json").read_text())
    if sha((ROOT / "reveal.json").read_bytes()) != commitment["config_sha256"]:
        raise SystemExit("reveal misses sealed commitment")
    print("PASS reveal commitment")

    for mode in ("commissioning", "held"):
        run(scratch, "apparatus.py", mode, "reveal.json", ".")
        summary = "held.json" if mode == "held" else "commissioning.json"
        exact_json(scratch / f"{mode}.json", ROOT / summary)
        raw_equal(scratch / f"{mode}-issued.tsv.gz", ROOT / f"{mode}-issued.tsv.gz")
        provenance = json.loads((ROOT / f"{mode}-provenance.json").read_text())
        raw = gzip.decompress((scratch / f"{mode}-issued.tsv.gz").read_bytes())
        if sha(raw) != provenance["raw_uncompressed_sha256"]:
            raise SystemExit(f"raw digest mismatch: {mode}")
        print(f"PASS {mode} counts and decompressed event stream")

    for mode, reference in (("commissioning", "commissioning-audit.json"),
                            ("held", "held-audit.json")):
        output = scratch / reference
        audit_arguments = ["verify_apparatus.py", mode, "."]
        if mode == "held":
            audit_arguments.extend([
                "--reveal", "reveal.json", "--commitment", "commitment.json"
            ])
        audit_arguments.extend(["--output", reference])
        run(scratch, *audit_arguments)
        bounded(output, ROOT / reference, reference)
        print(f"PASS {reference}")

    for script, output in (("forecast.py", "forecast.json"), ("score.py", "score.json")):
        run(scratch, script)
        bounded(scratch / output, ROOT / output, output)
        print(f"PASS {output}")
    run(scratch, "plot.py")
    if args.exact_render and (scratch / "figure.svg").read_bytes() != (ROOT / "figure.svg").read_bytes():
        raise SystemExit("figure bytes differ on reference renderer")
    print("PASS figure regenerated")
