"""Independent recurrence over last packet sizes and a check of every saved residue."""
import csv
import json
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parent
summary = json.loads((root/"result.json").read_text())
tables = {
    "linear": list(range(17)),
    "square": [n*n % 17 for n in range(17)],
    "reflected": [0,1,6,3,4,5,6,7,8,9,10,11,12,13,10,15,16],
    "winding": list(range(17)),
}
histogram = {name:[Counter({0:1})] for name in tables}
for n in range(1,17):
    for name, table in tables.items():
        hist = Counter()
        for last in range(1, n+1):
            for residue, count in histogram[name][n-last].items():
                hist[(residue+table[last])%17] += count
        histogram[name].append(hist)
        assert sum(hist.values()) == 2**(n-1)
        assert sum(hist.values())-hist[table[n]] == summary["failures"][str(n)][name]

rows = 0
for filename in ("totals-1-15.csv","total-16.csv"):
    with (root/filename).open() as f:
        for record in csv.DictReader(f):
            n, mask = int(record["total"]), int(record["cut_mask"])
            assert rows == 2**(n-1)-1+mask
            lengths = [len(run)+1 for run in format(mask, f"0{n-1}b").split("1")] if n>1 else [1]
            for name, table in tables.items():
                assert int(record[name]) == sum(table[i] for i in lengths)%17
            rows += 1
assert rows == 65535
print("All 65,535 rows, four phase laws, and last-packet recurrence verified.")
