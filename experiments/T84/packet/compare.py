"""Check reference tables across platforms while preserving labels and row order."""
import csv
from math import isclose
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
for name in ('observations.csv', 'checks.csv'):
    with (root / name).open() as archived, (Path(sys.argv[1]) / name).open() as regenerated:
        a = list(csv.reader(archived))
        b = list(csv.reader(regenerated))
    assert a[0] == b[0] and len(a) == len(b), name
    for i, (left, right) in enumerate(zip(a[1:], b[1:]), 2):
        assert len(left) == len(right) == len(a[0])
        for column, x, y in zip(a[0], left, right):
            if x == y:
                continue
            try:
                equal = isclose(float(x), float(y), rel_tol=2e-9, abs_tol=2e-10)
            except ValueError:
                equal = False
            assert equal, (name, i, column, x, y)
print('Finite-packet observations and checks reproduced.')
