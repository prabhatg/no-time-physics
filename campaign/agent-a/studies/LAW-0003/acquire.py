"""Paired stream and addressed reservoir cells. This simulator imports no forecast code."""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
D = json.loads((ROOT / "design.json").read_text())


def source(rng, n):
    p, r, h = (D["source_given"][k] for k in ("negative", "loss", "both"))
    # Separate categories encode (negative, recoil) = 00, 01, 10, 11.
    cumulative = np.cumsum([1 - p - r + h, r - h, p - h])
    pattern = np.searchsorted(cumulative, rng.random(n))
    return pattern >= 2, (pattern & 1).astype(np.int8)


def acquire(case, rng):
    """Compress issued-block records into a lossless frequency table of discrete outcomes."""
    n = D["issue_blocks_per_case"]
    gaps = np.asarray(D["bank_gap_kBT"])
    banks = (rng.random((n, 3)) < 1 / (1 + np.exp(gaps))).astype(np.int8)
    before = banks.copy()
    codes = np.zeros(n, dtype=np.int32)
    index = np.arange(n)
    for _ in range(2):
        negative, bit = source(rng, n)
        if case == "shuffled":
            # The routing register comes from an independently issued auxiliary stream.
            negative, _unused_recoil = source(rng, n)
        missing = rng.random(n) < D["inaccessible_tag_probability"]
        if case == "tag_inaccessible":
            missing[:] = True
        if case == "audit_blind":
            # A witness-only flag cannot disconnect the controller's address.
            unavailable = np.zeros(n, dtype=bool)
        else:
            unavailable = missing
        address = np.where(unavailable, 2, np.where(negative, 0, 1))
        issue_port = np.where(missing, 2, np.where(negative, 0, 1))
        outgoing = banks[index, address].copy()
        banks[index, address] = bit
        # Each slot records actual address, audit-port symbol, incoming and outgoing bit.
        slot = ((address * 3 + issue_port) * 2 + bit) * 2 + outgoing
        codes = codes * 36 + slot
    # Net bath energy closure is an independently read endpoint of all three cells.
    delta = banks.astype(int) - before
    delta_code = ((delta[:, 0] + 1) * 3 + delta[:, 1] + 1) * 3 + delta[:, 2] + 1
    block_code = codes * 27 + delta_code
    hist = np.bincount(block_code)
    return [[int(i), int(hist[i])] for i in np.flatnonzero(hist)]


if __name__ == "__main__":
    rng = np.random.Generator(np.random.PCG64(D["acquisition_seed"]))
    raw = {case: acquire(case, rng) for case in D["cases"]}
    (ROOT / "raw.json").write_text(json.dumps(raw, separators=(",", ":")) + "\n")
