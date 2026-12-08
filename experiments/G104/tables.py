"""Lossless CSV transfer and the local oscillator timestamp."""
import csv
import math
from pathlib import Path


def read(path):
    with Path(path).open(newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, rows):
    with Path(path).open("w", newline="") as stream:
        table = csv.DictWriter(stream, rows[0].keys(), lineterminator="\n")
        table.writeheader()
        table.writerows(rows)


def clock(t):
    cycle = math.floor(t + 0.5)
    angle = math.tau * (t - cycle)
    return cycle, math.cos(angle), math.sin(angle)


def decode(row, event):
    cos, sin = [float(row[f"{event}_{q}"]) for q in ("cos", "sin")]
    return int(row[f"{event}_cycle"]) + math.atan2(sin, cos) / math.tau


def local_duration(row):
    return decode(row, "return") - decode(row, "emit")


def response(rows, baseline):
    times = {float(row["eta"]): local_duration(row) for row in rows}
    full = (times[1] - times[-1]) / (2 * baseline)
    half = (times[0.5] - times[-0.5]) / baseline
    return full, half, (4 * half - full) / 3
