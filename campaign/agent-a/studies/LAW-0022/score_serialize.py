"""Serialize the unchanged frozen scorer's NumPy scalar booleans to JSON."""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from score import evaluate


def native(value):
    if isinstance(value, np.bool_):
        return bool(value)
    raise TypeError(f"unexpected score output type {type(value)!r}")


if __name__ == "__main__":
    source, destination = map(Path, sys.argv[1:])
    with source.open() as stream:
        result = evaluate(list(csv.DictReader(stream)))
    destination.write_text(json.dumps(result, indent=2, allow_nan=False, default=native) + "\n")
