"""File format and public apparatus settings.  No held field solver lives here."""
import csv
import json
from pathlib import Path

PAR = json.loads(Path("inputs.json").read_text())
EXP = Path("experiment.txt").read_text().strip()
METHODS = ["metric", "photon_medium", "lapse_only"]
WORLDS = METHODS[:2]


def write_csv(path, keys, rows):
    with open(path, "w", newline="") as stream:
        dest = csv.DictWriter(stream, fieldnames=keys, lineterminator="\n")
        dest.writeheader()
        for row in rows:
            dest.writerow({k: format(v, ".11g") if isinstance(v, float) else v
                           for k, v in row.items()})


def read_csv(path):
    with open(path) as stream:
        return list(csv.DictReader(stream))


def channels():
    return ["E1.15", "E1.8"] if EXP == "G185" else ["main"]
