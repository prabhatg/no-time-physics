"""Independent LAW-0025 raw-record and mechanics audit."""
import argparse
import collections
import gzip
import hashlib
import json
import math
from pathlib import Path

GRAVITY = 9.80665
APEX = .060
FLOOR_SPEED = 2.0
GYRO = 1.83247e8
GRADIENT = .76077e-6
PERIOD = math.sqrt(8 * APEX / GRAVITY)
ROUTES = {
    "II": (1, 1.12, .88, 1.12, .88, 1.12, .88, 1),
    "III": (1, 1.12, 1.12, .88, .88, .88, 1.12, 1),
}
FIELDS = {
    "spin": {"+": "plus", "-": "minus", "?": "miss"},
    "third_return": {"A": "gate_II", "B": "gate_III", "O": "outside", "?": "miss"},
    "fourth_return": {"I": "in_gate", "O": "outside", "?": "miss"},
    "position": {"L": "below", "C": "in_gate", "H": "above", "?": "miss"},
}
META_KEYS = {
    "spin": ("route", "filter", "axis"),
    "third_return": ("route",),
    "fourth_return": ("route",),
    "position": ("route",),
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def mechanics(route):
    time = position = 0.0
    returns = []
    for stretch in ROUTES[route]:
        duration = stretch * PERIOD
        vertical = GRAVITY * duration / 2
        horizontal = math.sqrt(FLOOR_SPEED**2 - vertical**2)
        time += duration
        position += horizontal * duration
        returns.append(time)
    return returns, position


def refined_coefficients(route, harmonic, steps=32768):
    omega = math.tau * harmonic / PERIOD
    real = imag = 0.0
    start = 0.0
    for stretch in ROUTES[route]:
        duration = stretch * PERIOD
        vertical = GRAVITY * duration / 2
        dt = duration / steps
        for index in range(steps):
            local = (index + .5) * dt
            height = vertical * local - .5 * GRAVITY * local**2
            phase = omega * (start + local)
            real += height * math.cos(phase) * dt
            imag += height * math.sin(phase) * dt
        start += duration
    return GYRO * GRADIENT * real, GYRO * GRADIENT * imag


def recount(directory, mode):
    summary_path = directory / f"{mode}.json"
    raw_path = directory / f"{mode}-issued.tsv.gz"
    provenance = json.loads((directory / f"{mode}-provenance.json").read_text())
    summary = json.loads(summary_path.read_text())
    raw = gzip.decompress(raw_path.read_bytes())
    if sha(raw) != provenance["raw_uncompressed_sha256"]:
        raise SystemExit("raw digest mismatch")
    if sha(summary_path.read_bytes()) != provenance["counts_sha256"]:
        raise SystemExit("summary digest mismatch")
    expected = {}
    for kind, rows in summary.items():
        for row in rows:
            metadata = [str(row[key]) for key in META_KEYS[kind]]
            expected["/".join([kind, *metadata])] = row
    issued = misses = cohorts = 0
    for line in raw.splitlines():
        label, symbols = line.split(b"\t", 1)
        name = label.decode("ascii")
        if name not in expected:
            raise SystemExit(f"unknown raw cohort {name}")
        row = expected.pop(name)
        kind = name.split("/", 1)[0]
        counts = collections.Counter(symbols.decode("ascii"))
        if len(symbols) != row["issued"]:
            raise SystemExit(f"issued mismatch in {name}")
        for symbol, field in FIELDS[kind].items():
            if counts[symbol] != row[field]:
                raise SystemExit(f"count mismatch in {name}/{field}")
        issued += len(symbols)
        misses += counts["?"]
        cohorts += 1
    if expected:
        raise SystemExit("summary contains cohort without raw records")
    return {"cohorts": cohorts, "issued": issued, "misses": misses,
            "raw_sha256": sha(raw), "counts_sha256": sha(summary_path.read_bytes())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("commissioning", "held"))
    parser.add_argument("directory", type=Path)
    parser.add_argument("--reveal", type=Path)
    parser.add_argument("--commitment", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    records = recount(args.directory, args.mode)
    reveal_verified = False
    if args.reveal and args.commitment:
        commitment = json.loads(args.commitment.read_text())
        reveal_verified = sha(args.reveal.read_bytes()) == commitment["config_sha256"]
        if not reveal_verified:
            raise SystemExit("reveal misses commitment")
    route_metrics = {}
    convergence_errors = []
    for route in ROUTES:
        returns, endpoint = mechanics(route)
        refined = {str(h): list(refined_coefficients(route, h)) for h in (1, 2)}
        coarse = {str(h): list(refined_coefficients(route, h, 4096)) for h in (1, 2)}
        for harmonic in refined:
            convergence_errors.extend(abs(a - b) for a, b in zip(refined[harmonic], coarse[harmonic]))
        route_metrics[route] = {
            "third_return_s": returns[2],
            "fourth_return_s": returns[3],
            "terminal_time_s": returns[-1],
            "terminal_position_m": endpoint,
            "phase_coefficients_rad": refined,
        }
    result = {
        "mode": args.mode,
        "records": records,
        "mechanics": route_metrics,
        "third_return_separation_s": abs(route_metrics["II"]["third_return_s"] -
                                         route_metrics["III"]["third_return_s"]),
        "phase_refinement_max_change_rad": max(convergence_errors),
        "endpoint_difference_m": abs(route_metrics["II"]["terminal_position_m"] -
                                     route_metrics["III"]["terminal_position_m"]),
        "reveal_commitment_verified": reveal_verified,
    }
    rendered = json.dumps(result, sort_keys=True, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.write_text(rendered)
    else:
        print(rendered, end="")
