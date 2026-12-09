"""Regenerate in a temporary directory and compare with the frozen and recorded files."""
import json
import math
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

os.environ["OPENBLAS_NUM_THREADS"] = "1"
root = Path(__file__).resolve().parent


def compare(expected, actual, key):
    if isinstance(expected, dict):
        assert expected.keys() == actual.keys(), key
        for k, v in expected.items():
            compare(v, actual[k], f"{key}.{k}")
    elif isinstance(expected, list):
        assert len(expected) == len(actual), key
        for i, (v, w) in enumerate(zip(expected, actual)):
            compare(v, w, f"{key}[{i}]")
    elif isinstance(expected, float):
        assert math.isclose(expected, actual, abs_tol=1e-10, rel_tol=0), (key, expected, actual)
    else:
        assert expected == actual, (key, expected, actual)


def read(path):
    return json.loads(path.read_text())


def run(script, *args, output=None):
    command = [sys.executable, root / script, *args]
    if output:
        with output.open("w", encoding="utf-8") as handle:
            subprocess.run(command, check=True, stdout=handle)
    else:
        subprocess.run(command, check=True)


with TemporaryDirectory(prefix="law0001-replay-") as tmp:
    dest = Path(tmp)
    run("primary_settings.py", output=dest / "primary-apparatus.json")
    run("apparatus.py", dest / "primary-apparatus.json", "--counts", dest / "counts.json",
        output=dest / "issued.json")
    run("predict.py", "--out", dest / "forecast.json")
    run("score.py", "--counts", dest / "counts.json", "--forecast", dest / "forecast.json",
        "--out", dest / "score.json")
    for name in ("primary-apparatus.json", "counts.json", "issued.json", "forecast.json", "score.json"):
        compare(read(root / name), read(dest / name), name)
        print(f"PASS {name}")
    run("plot.py", dest / "result.svg")
    if (dest / "result.svg").read_bytes() == (root / "result.svg").read_bytes():
        print("PASS result.svg (byte identical)")
    else:
        # The science checks above compare all underlying physical numbers. Never
        # label a changed renderer output as the archived image.
        print("FIGURE renderer output differs from the archived SVG")
