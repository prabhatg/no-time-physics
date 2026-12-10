"""Reconstruct the trigger, port scores and calibration results from archived counts."""
import csv
import gzip
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

root = Path(__file__).resolve().parent


def records(name):
    with gzip.open(root / (name + ".csv.gz"), "rt") as stream:
        yield from csv.DictReader(stream)


def index(row):
    return int(row["u"]), row["world"], int(row.get("budget", 8388608)), int(row["rep"])


with np.load(root / "positions.npz") as archive:
    positions = dict(archive)
times = {}
for row in records("triggers"):
    u, m, rep = int(row["u"]), int(row["moving"]), int(row["rep"])
    trace = positions[f"u{u}_moving{m}"][rep].astype(int)
    assert np.all(trace.sum(axis=1) <= 2048)
    home, away = trace[:, 0], trace[:, 1]
    arms = np.flatnonzero((home < 62) & (away >= 82))
    if m == 0:
        assert not len(arms) and not row["read_index"]
        continue
    first = int(arms[0])
    fire = int(np.flatnonzero((np.arange(len(home)) > first) & (home >= 123))[0]) + 1
    assert first == int(row["armed"]) and fire == int(row["read_index"])
    times[u, rep] = fire
assert len(times) == 512

tally = defaultdict(lambda: np.zeros((2, 3), dtype=np.int64))
for r in records("ports"):
    n, outside, other, lost, a, b = (int(r[k]) for k in ("issued","outside","other_sector","missed","A","B"))
    assert n == outside + other + lost + a + b
    if r["swapped"] == "1":
        a,b = b,a
    tally[index(r)][int(r["moving"])] += [a,b,n]
assert len(tally) == 3072
primary = defaultdict(int)
for r in records("decisions"):
    u, world, n, rep = key = index(r)
    assert times[u,rep] == int(r["read_index"])
    counts = tally[key]
    assert np.all(counts[:,2] == n)
    total = counts[:,:2].sum(axis=1)
    p = counts[:,0].sum() / total.sum()
    difference = np.diff(counts[:,0] / total)[0]
    z = difference / math.sqrt(p*(1-p)*sum(1/total))
    assert abs(z-float(r["z"])) < 1e-10 and int(z>2.326348) == int(r["detected"])
    primary[u,world,n] += int(z>2.326348)
for study in json.loads((root / "summary.json").read_text()):
    for row in study["tests"]:
        assert row["hits"] == primary[study["u"],row["world"],row["budget"]]

calibrated = defaultdict(int)
for r in records("injection"):
    signal = tally[index(r)][:,:2]
    reference = np.array([[int(r[s+"_plus"]), int(r[s+"_minus"])] for s in ("rest","lap")])
    assert np.all(signal.sum(axis=1) == reference.sum(axis=1))
    odds = (signal[:,0]/signal[:,1]) / (reference[:,0]/reference[:,1])
    z = math.log(odds[1]/odds[0]) / math.sqrt(np.sum(1/signal+1/reference))
    assert abs(z-float(r["adjusted_z"])) < 1e-9 and int(z>2.326348) == int(r["detected"])
    calibrated[r["u"]+"-"+r["world"]] += int(z>2.326348)
for k,v in json.loads((root / "injection.json").read_text()).items():
    assert v["hits"] == calibrated[k]
print("Verified 512 paired trigger schedules, 3,072 primary comparisons and 1,536 calibrated comparisons.")
