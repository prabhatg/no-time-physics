"""Construct the exact replay plan from the public reader receipt names and hashes."""
import argparse
import json
from pathlib import Path
import re


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reader", nargs=2, action="append", metavar=("RELATIVE_JSON","PUBLIC_SHA256"), required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if len(args.reader) not in (1,2):
        p.error("one or two independent committed reader files are required")
    scoring = ["--forecast", "design-forecast.json", "--velocities", "velocities.csv"]
    for name, sha in args.reader:
        path = Path(name)
        if path.is_absolute() or ".." in path.parts or path.suffix != ".json":
            p.error("reader path must be a relative JSON filename")
        if not re.fullmatch(r"[a-f0-9]{64}",sha):
            p.error("expected the exact publicly committed SHA-256 hex digest")
        scoring.extend(["--reader", name, sha])
    plan = {"steps":[
        {"script":"contrast_forecast.py","stdout":"design-forecast.json","outputs":["design-forecast.json"]},
        {"script":"ordinate_score.py","args":scoring,"stdout":"score.json","outputs":["score.json"]},
        {"script":"plot_contrast.py","args":["score.json","figure.svg"],"outputs":["figure.svg"]}]}
    with args.out.open("x") as target:
        target.write(json.dumps(plan, indent=2)+"\n")
