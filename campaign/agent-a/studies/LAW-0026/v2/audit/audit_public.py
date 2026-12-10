"""Replay only the named public LAW-0026 v2 instrument and commissioning files.

Usage: python audit_public.py PATH/TO/LAW-0026-v2
Dependencies: Python 3 and NumPy.
"""
import argparse
import gzip
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import re
import sys

import numpy as np


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    return json.loads(path.read_bytes())


def check_counts(chars, names, row):
    assert len(chars) == row["issued"]
    assert all(chars.count(char) == row[name] for char, name in names.items())
    assert sum(row[k] for k in names.values()) == len(chars)


def audit_records(base, codes):
    public = base / "commissioning"
    cal = read_json(public / "commissioning.json")
    provenance = read_json(public / "commissioning-provenance.json")
    commitment = read_json(base / "commitment.json")
    seed_commitment = read_json(base / "seed-commitment.json")["b_commitment"]
    assert re.fullmatch("[0-9a-f]{64}", seed_commitment)
    for filename, key in (("codes.py", "codes_sha256"), ("instrument.py", "instrument_sha256")):
        assert sha((base / filename).read_bytes()) == provenance[key] == commitment[key]
    assert commitment["config_sha256"] == provenance["config_sha256"]
    assert sha((public / "commissioning.json").read_bytes()) == provenance["counts_sha256"]
    raw = gzip.decompress((public / "commissioning-events.tsv.gz").read_bytes())
    assert sha(raw) == provenance["events_uncompressed_sha256"]
    raw_rows = [line.split("\t") for line in raw.decode("ascii").splitlines()]
    rows = {name: values for name, *values in raw_rows}
    assert len(rows) == len(raw_rows) == 7
    pointer = {"E": "early", "L": "late", "?": "missing"}
    spin = {"+": "plus", "-": "minus", "?": "missing"}
    for route in "ABC":
        for j, stage in enumerate(("fifth", "sixth")):
            check_counts(rows["pure/" + route][j], pointer, cal["pointer_calibration"][stage][route])
    for key in ("source_fifth_only", "source_sixth_only"):
        check_counts(rows[key][0], pointer, cal[key])
    for key in ("analyzer_coil_off_x_no_pointers", "analyzer_coil_off_x_with_pointers"):
        check_counts(rows[key][0], spin, cal[key])
    code = read_json(base / "codes.json")
    assert codes.build(cal) == code
    for i, row in enumerate(cal["calorimeter_calibration"]):
        material = f"public|LAW-0026-v2|synthetic-stream/{i}"
        rng = np.random.default_rng(int(sha(material.encode("ascii")), 16))
        symbols = rng.integers(9, size=row["issued"]).tolist()
        bits = codes.encode(((0, s) for s in symbols), [code["synthetic_code"]])
        assert len(bits) == row["code_length_bits"]
        assert codes.decode(bits, [code["synthetic_code"]], [0] * len(symbols)) == symbols
    return code


def compare_flights(instrument):
    # Independent trajectory labels and SI constants. Integrating the symmetric
    # flight parabola about its midpoint gives this Fourier coefficient.
    g = 9.80665
    period = math.sqrt(8 * .060 / g)
    gamma_gradient = 1.83247e8 * .76077e-6
    error = 0.
    twin_time_error = 0.
    span_error = 0.
    nominal_span = None
    for last_long in (5, 6, 7):
        normal = [1., 1.12, .88, 1.12] + [1.12 if i == last_long else .88 for i in (5, 6, 7)] + [1.]
        twin = normal.copy()
        twin[1], twin[2] = twin[2], twin[1]
        for mult in (normal, twin):
            duration = np.array(mult) * period
            span = sum(d * math.sqrt(2.**2 - (g * d / 2)**2) for d in duration)
            nominal_span = span if nominal_span is None else nominal_span
            span_error = max(span_error, abs(span - nominal_span))
            twin_time_error = max(twin_time_error, *(abs(sum(duration[:j]) - sum(normal[:j]) * period) for j in (5, 6)))
            for n in (1, 2):
                omega = math.tau * n / period
                start = 0.
                fourier = 0j
                for d in duration:
                    x = omega * d / 2
                    weight = 2 * g * (math.sin(x) - x * math.cos(x)) / omega**3
                    fourier += weight * np.exp(1j * omega * (start + d / 2))
                    start += d
                phases = np.array([0., .641, math.pi / 2, 3.94])
                actual = instrument.accumulated_phase(np.tile(duration, (len(phases), 1)), n, phases,
                                                      {"drive_frequency_scale": 1., "gradient_scale": 1.})
                expected = gamma_gradient * np.real(fourier * np.exp(1j * phases))
                error = max(error, float(max(abs(actual - expected))))
    assert error < 1e-11 and twin_time_error < 1e-13 and span_error < 1e-13
    return {"phase_max_abs_rad": error, "nominal_span_m": nominal_span, "max_span_difference_m": span_error,
            "max_late_return_difference_s": twin_time_error}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instrument_directory", type=Path)
    base = parser.parse_args().instrument_directory
    sys.dont_write_bytecode = True
    codes = load_module("codes", base / "codes.py")
    instrument = load_module("law26_b_instrument", base / "instrument.py")
    code = audit_records(base, codes)
    table = code["joint_code"]
    n = 60592
    actual = len(codes.encode(((0, 0) for _ in range(n)), [table]))
    ideal = -n * math.log2(table[0] / 65536)
    assert actual == 99197 and actual - ideal > 2
    print(json.dumps({"commissioning_public_rows_verified": 7, "public_uniform_code_roundtrips": 3,
                      "nominal_flight_check": compare_flights(instrument),
                      "coder_fixture": {"issued": n, "cell": "early_early", "bits": actual,
                                        "ideal_bits": ideal, "excess_bits": actual - ideal}}, indent=2))


if __name__ == "__main__":
    main()
