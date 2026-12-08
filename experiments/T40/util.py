import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(path):
    with path.open() as source:
        return list(csv.DictReader(source))


def write(path, entries):
    with path.open("w", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(entries[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(entries)
