"""Audit LAW-0024 raw categorical records, mechanics, phase integration and replay."""
import argparse
import cmath
from collections import Counter
import gzip
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def quadrature_audit():
    import apparatus  # installed adjacent to this audit

    g, p = 9.80665, math.sqrt(8 * .06 / 9.80665)
    routes = ((1, 1.12, 1.12, 1.12, .88, .88, .88, 1),
              (1, 1.12, .88, 1.12, .88, 1.12, .88, 1))
    largest = 0.
    endpoints = []
    fourth_s = []
    final_s = []
    for r, stretches in zip(("I", "II"), routes):
        endpoints.append(math.fsum(d*p*math.sqrt(4 - (g*d*p/2)**2) for d in stretches))
        fourth_s.append(math.fsum(stretches[:4]) * p)
        final_s.append(math.fsum(stretches) * p)
        for n in (1, 2):
            k = 1j * math.tau * n / p
            parts = []
            for j, stretch in enumerate(stretches):
                t = p * sum(stretches[:j])
                d = stretch * p
                v = d * g / 2
                # Integrate a quadratic times exp(k*t) by parts on each flight.
                part = (cmath.exp(k*d) * (v/k**2 - g/k**3) + v/k**2 + g/k**3)
                parts.append(cmath.exp(k*t) * part)
            reference = 1.83247e8 * .76077e-6 * sum(parts)
            numerical = complex(*apparatus.integrate(r, n))
            largest = max(largest, abs(reference - numerical))
    check(largest < .00002, "phase integration differs by more than 2e-5 rad")
    check(abs(endpoints[0]-endpoints[1]) < 1e-12, "terminal position mismatch")
    check(abs(final_s[0]-final_s[1]) < 1e-12, "terminal time mismatch")
    return {"max_phase_coefficient_error_rad": largest, "fourth_return_s": fourth_s,
            "terminal_position_m": endpoints, "terminal_time_s": final_s}


def schema(mode):
    counts = {}
    routes = ("M",) if mode == "calibrate" else ("I", "II", "M")
    for r in routes:
        codes = {"A": "gate_I", "B": "gate_II", "O": "outside", "?": "miss"}
        counts[f"mechanical/{r}"] = (20_000 if mode == "calibrate" else 10_000, codes)
        if mode == "held":
            counts[f"position/{r}"] = (10_000, {"L": "below", "C": "in_gate", "H": "above", "?": "miss"})
            for n in (0, 1, 2):
                for axis in ("X", "Y"):
                    counts[f"spin/{r}/{n}/{axis}"] = (20_000, {"+": "plus", "-": "minus", "?": "miss"})
    return counts


def audit_run(mode, path, config):
    spec = schema(mode)
    meta = json.loads((path / f"{mode}-provenance.json").read_bytes())
    apparatus_file = Path(__file__).with_name("apparatus.py")
    check(digest(apparatus_file.read_bytes()) == meta["apparatus_py_sha256"], "apparatus hash mismatch")
    summary = (path / f"{mode}.json").read_bytes()
    check(digest(summary) == meta["counts_sha256"], "aggregate file hash mismatch")
    seen = {}
    for instrument, rows in json.loads(summary).items():
        for row in rows:
            fields = [instrument, row["route"]]
            if instrument == "spin":
                fields += [str(row["filter"]), row["axis"]]
            key = "/".join(fields)
            check(key not in seen, f"repeated aggregate row {key}")
            seen[key] = row
    raw = gzip.decompress((path / f"{mode}-issued.tsv.gz").read_bytes())
    check(digest(raw) == meta["raw_uncompressed_sha256"], "raw record hash mismatch")
    reconstructed = {}
    misses = 0
    for line in raw.decode("ascii").splitlines():
        key, events = line.split("\t")
        check(key in spec and key not in reconstructed, f"unknown or duplicate raw cohort {key}")
        expected, codes = spec[key]
        freq = Counter(events)
        check(set(freq).issubset(codes), f"invalid outcome in {key}")
        check(expected == len(events) == seen[key]["issued"], f"wrong denominator {key}")
        for symbol, name in codes.items():
            check(seen[key][name] == freq[symbol], f"raw {key} {name} disagrees with counted table")
        reconstructed[key] = len(events)
        misses += freq["?"]
    check(set(spec) == set(seen) == set(reconstructed), "cohort set mismatch")
    if config:
        check(digest(config.read_bytes()) == meta["config_sha256"], "revealed config differs from commitment")
        with tempfile.TemporaryDirectory() as temp:
            subprocess.run([sys.executable, "-B", str(apparatus_file), mode, str(config),
                            temp], check=True)
            for tail in (".json", "-provenance.json"):
                check((Path(temp) / (mode + tail)).read_bytes() == (path / (mode + tail)).read_bytes(),
                      f"replay differs for {mode}{tail}")
            alternate_raw = gzip.decompress((Path(temp) / f"{mode}-issued.tsv.gz").read_bytes())
            check(alternate_raw == raw, "replayed event stream differs")
    return {"mode": mode, "cohorts": len(reconstructed), "issued": sum(reconstructed.values()),
            "misses": misses, "revealed_config_and_replay_checked": bool(config)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("calibrate", "held"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("--config", type=Path)
    opt = parser.parse_args()
    print(json.dumps({"mechanics": quadrature_audit(),
                      "records": audit_run(opt.mode, opt.directory, opt.config)}, indent=2))
