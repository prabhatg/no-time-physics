"""Agent B · LAW-0026 v2 instrument · the reset stage's record code.  Python 3 standard library only.

A concrete lossless code for the stream of pointer records: an integer arithmetic coder (32-bit registers, static
frequency tables summing to 2**16).  The number of bits it emits is the ledger input of the reset stage.  The tables
are built from the public commissioning records alone, by `build`, and are frozen before any held record exists.

Usage: python3 codes.py build COMMISSIONING.json CODES.json
"""
import json, sys

TOTAL_BITS = 16
TOTAL = 1 << TOTAL_BITS
TOP, HALF, QUARTER, THREEQ = (1 << 32) - 1, 1 << 31, 1 << 30, 3 << 30
TRITS = ("early", "late", "missing")
CELLS = tuple((a, b) for a in TRITS for b in TRITS)


def quantize(probabilities):
    """Integer frequencies >= 1 that sum to 2**16; the largest entry absorbs the rounding."""
    f = [max(1, int(round(p * TOTAL))) for p in probabilities]
    f[max(range(len(f)), key=lambda i: f[i])] += TOTAL - sum(f)
    assert min(f) >= 1 and sum(f) == TOTAL
    return f


def encode(symbols, tables):
    """symbols: iterable of (table index, symbol index).  Returns the emitted bits as a list of 0/1."""
    cum = [[0] for _ in tables]
    for c, t in zip(cum, tables):
        for x in t:
            c.append(c[-1] + x)
    low, high, pending, out = 0, TOP, 0, []

    def emit(bit):
        nonlocal pending
        out.append(bit)
        out.extend([1 - bit] * pending)
        pending = 0

    for ti, si in symbols:
        span = high - low + 1
        high = low + span * cum[ti][si + 1] // TOTAL - 1
        low = low + span * cum[ti][si] // TOTAL
        while True:
            if high < HALF:
                emit(0)
            elif low >= HALF:
                emit(1)
                low -= HALF
                high -= HALF
            elif low >= QUARTER and high < THREEQ:
                pending += 1
                low -= QUARTER
                high -= QUARTER
            else:
                break
            low, high = 2 * low, 2 * high + 1
    pending += 1
    emit(0 if low < QUARTER else 1)
    return out


def decode(bits, tables, table_sequence):
    """Inverse of encode; table_sequence gives the table index of each symbol in order."""
    cum = [[0] for _ in tables]
    for c, t in zip(cum, tables):
        for x in t:
            c.append(c[-1] + x)
    stream = iter(bits)
    nxt = lambda: next(stream, 0)
    low, high, value = 0, TOP, 0
    for _ in range(32):
        value = 2 * value + nxt()
    out = []
    for ti in table_sequence:
        span = high - low + 1
        target = ((value - low + 1) * TOTAL - 1) // span
        c = cum[ti]
        si = max(i for i in range(len(c) - 1) if c[i] <= target)
        out.append(si)
        high = low + span * c[si + 1] // TOTAL - 1
        low = low + span * c[si] // TOTAL
        while True:
            if high < HALF:
                pass
            elif low >= HALF:
                low -= HALF
                high -= HALF
                value -= HALF
            elif low >= QUARTER and high < THREEQ:
                low -= QUARTER
                high -= QUARTER
                value -= QUARTER
            else:
                break
            low, high, value = 2 * low, 2 * high + 1, 2 * value + nxt()
    return out


def response(cal, pointer, ideal):
    """Read fractions (early, late, missing) of one pointer for one ideal bin, pooled over the pure routes with that bin."""
    tot = [0, 0, 0]
    for route, row in cal[pointer].items():
        if row["ideal"] == ideal:
            for i, t in enumerate(TRITS):
                tot[i] += row[t]
    n = sum(tot)
    return [x / n for x in tot]


def build(commissioning):
    """Joint table from the three-route reading of the two destructive source cohorts; separate tables from their marginals."""
    cal = commissioning["pointer_calibration"]
    r5 = {b: response(cal, "fifth", b) for b in ("early", "late")}
    r6 = {b: response(cal, "sixth", b) for b in ("early", "late")}
    s5, s6 = commissioning["source_fifth_only"], commissioning["source_sixth_only"]
    f5, f6 = s5["late"] / s5["issued"], s6["late"] / s6["issued"]
    wa = (f5 - r5["early"][1]) / (r5["late"][1] - r5["early"][1])           # route A is the only one with a late fifth return
    wab = (f6 - r6["early"][1]) / (r6["late"][1] - r6["early"][1])          # routes A and B have a late sixth return
    w = {"A": wa, "B": wab - wa, "C": 1 - wab}
    assert min(w.values()) > 0, "commissioned weights outside the three-route interior"
    ideal = {"A": ("late", "late"), "B": ("early", "late"), "C": ("early", "early")}
    joint = [sum(w[r] * r5[ideal[r][0]][i] * r6[ideal[r][1]][j] for r in w) for i in range(3) for j in range(3)]
    m5 = [s5[t] / s5["issued"] for t in TRITS]
    m6 = [s6[t] / s6["issued"] for t in TRITS]
    return {"lane": "LAW-0026 v2 instrument", "builder": "Agent B", "total": TOTAL,
            "cells": ["%s_%s" % c for c in CELLS], "trits": list(TRITS),
            "trained_on": "public commissioning records only: pure-route pointer calibration and the two destructive source cohorts",
            "commissioned_weights": w, "joint_model": joint, "fifth_marginal": m5, "sixth_marginal": m6,
            "joint_code": quantize(joint), "fifth_code": quantize(m5), "sixth_code": quantize(m6),
            "synthetic_code": quantize([1 / 9] * 9)}


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] != "build":
        sys.exit(__doc__)
    json.dump(build(json.load(open(sys.argv[2]))), open(sys.argv[3], "w"), indent=1)
    open(sys.argv[3], "a").write("\n")
