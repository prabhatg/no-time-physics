"""Verify LAW-0021 per-issued electrical ledger without importing the simulator."""
import json
from pathlib import Path
import sys

import numpy as np

root = Path(sys.argv[1])
counts = json.loads((root / "held.json").read_text())
settings = ("idle", "linear+", "linear-", "curve+", "curve-")
species = ("N_mid", "N_mix", "Hg")
keys = {f"{k}_{s}_{a}" for k in settings for s in species for a in ("X", "Y")}
issues = missing = 0
with np.load(root / "issued.npz", allow_pickle=False) as ledger:
    if set(ledger) != keys or set(counts) != set(settings):
        raise ValueError("incomplete acquisition")
    for setting in settings:
        for sample in species:
            for arm in ("X", "Y"):
                packed = ledger[f"{setting}_{sample}_{arm}"]
                if packed.shape != (125000,) or packed.dtype != np.uint8:
                    raise ValueError("bad ledger shape or type")
                histogram = sum(np.bincount((packed >> shift) & 3, minlength=4) for shift in (0, 2, 4, 6))
                if histogram[3] or histogram[:3].tolist() != counts[setting][sample][arm]:
                    raise ValueError(f"mismatched record cells on {setting} {sample} {arm}")
                issues += int(histogram.sum())
                missing += int(histogram[2])
print(f"PASS {len(keys)} count triples reconstructed across {issues} issues including {missing} misses.")
