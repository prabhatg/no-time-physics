"""Independent event-level, illustrative apparatus for LAW-0024; Python 3 stdlib."""
import argparse
import collections
import gzip
import hashlib
import json
import math
from pathlib import Path
import random
import secrets

G_EARTH = 9.80665  # m/s^2, supplied
APEX = 0.060  # m, nominal reference flight
FLOOR_SPEED = 2.0  # m/s; magnitude conserved by each ideal redirection
GAMMA = 1.83247e8  # rad/s/T; magnitude, phase convention supplied
GRADIENT = 0.76077e-6  # T/m
REFERENCE_PERIOD = math.sqrt(8 * APEX / G_EARTH)
SCHEDULES = {
    "I": (1, 1.12, 1.12, 1.12, .88, .88, .88, 1),
    "II": (1, 1.12, .88, 1.12, .88, 1.12, .88, 1),
}
GATE_CENTERS = {
    name: sum(stretch[:4]) * REFERENCE_PERIOD
    for name, stretch in SCHEDULES.items()
}
POSITION_FIDUCIAL = 2.950  # m, externally set
SPIN_EVENTS = 20_000
SURVEY_EVENTS = 10_000
CALIBRATION_EVENTS = 20_000


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, data):
    path.write_text(json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n")


def initialize(path):
    # Integer micro-units avoid locale and float ambiguities in the commitment.
    write_json(path, {"seed": secrets.token_hex(32), "salt": secrets.token_hex(32),
                      "fraction_I_micro": 200_000 + secrets.randbelow(600_001)})


def stream(config, channel):
    material = bytes.fromhex(config["seed"]) + b"/LAW-0024/" + channel.encode("ascii")
    return random.Random(int.from_bytes(hashlib.sha256(material).digest(), "big"))


def normal(rng):
    # Box-Muller uses fixed pairs of iid uniforms; never take log(0).
    return math.sqrt(-2 * math.log1p(-rng.random())) * math.cos(math.tau * rng.random())


def flight(route):
    """Forward flights, wall resets, independent floor-time and ruler coordinates."""
    t = x = 0.0
    bounces = []
    for stretch in SCHEDULES[route]:
        commanded_up_speed = G_EARTH * REFERENCE_PERIOD * stretch / 2
        x_speed = math.sqrt(FLOOR_SPEED ** 2 - commanded_up_speed ** 2)
        # Start at floor with +v_y. Next z=0 root of ballistic motion.
        duration = 2 * commanded_up_speed / G_EARTH
        bounces.append((t, x, duration, x_speed, commanded_up_speed))
        t += duration
        x += x_speed * duration
    return bounces, t, x


def integrate(route, harmonic, steps=2048):
    """Integrate z(t) times two quadratures of the drive with midpoint stepping."""
    if harmonic == 0:  # coil off
        return 0.0, 0.0
    angular_frequency = math.tau * harmonic / REFERENCE_PERIOD
    real, imag = [], []
    bounces, _, _ = flight(route)
    for start, _, duration, _, initial_speed in bounces:
        dt = duration / steps
        z = 0.0
        vy = initial_speed
        for index in range(steps):
            z_half = z + vy * dt / 2 - G_EARTH * dt ** 2 / 8
            t_half = start + (index + .5) * dt
            real.append(math.cos(angular_frequency * t_half) * z_half * dt)
            imag.append(math.sin(angular_frequency * t_half) * z_half * dt)
            z += (vy - .5 * G_EARTH * dt) * dt
            vy -= G_EARTH * dt
    return GAMMA * GRADIENT * math.fsum(real), GAMMA * GRADIENT * math.fsum(imag)


def private_route(route, fraction, rng):
    if route == "M":
        return "I" if rng.random() < fraction else "II"
    return route


def spin(config, route, harmonic, axis, amplitudes):
    key = f"held/spin/{route}/{harmonic}/{axis}"
    rroute, rdrive, rspin, rloss = (
        stream(config, key + "/" + part) for part in ("route", "drive", "spin", "loss")
    )
    fraction = config["fraction_I_micro"] / 1e6
    outcomes = bytearray()
    for _ in range(SPIN_EVENTS):
        chosen = private_route(route, fraction, rroute)
        drive_phase = math.tau * rdrive.random()
        a, b = amplitudes[chosen, harmonic]
        phi = a * math.cos(drive_phase) - b * math.sin(drive_phase)
        polarization = math.cos(phi) if axis == "X" else math.sin(phi)
        plus = rspin.random() < (1 + .90 * polarization) / 2
        detected = rloss.random() < .98
        outcomes.append(ord("+" if plus else "-") if detected else ord("?"))
    return outcomes


def survey(config, mode, instrument, route, n):
    key = f"{mode}/{instrument}/{route}"
    rroute, rresolution, rloss = (
        stream(config, key + "/" + part) for part in ("route", "resolution", "loss")
    )
    fraction = config["fraction_I_micro"] / 1e6
    truth = {}
    for name in SCHEDULES:
        bounces, _, endpoint = flight(name)
        truth[name] = bounces[4][0] if instrument == "mechanical" else endpoint
    outcomes = bytearray()
    for _ in range(n):
        chosen = private_route(route, fraction, rroute)
        reading = truth[chosen] + .005 * normal(rresolution)
        if instrument == "mechanical":
            code = "O"
            if abs(reading - GATE_CENTERS["I"]) <= .010:
                code = "A"
            elif abs(reading - GATE_CENTERS["II"]) <= .010:
                code = "B"
        else:
            code = "L" if reading < POSITION_FIDUCIAL - .010 else (
                "H" if reading > POSITION_FIDUCIAL + .010 else "C"
            )
        outcomes.append(ord(code) if rloss.random() < .97 else ord("?"))
    return outcomes


def record(issued_counts, blocks, name, metadata, codes, outcomes):
    counts = collections.Counter(outcomes)
    row = dict(metadata, issued=len(outcomes))
    row.update({field: counts[ord(symbol)] for symbol, field in codes.items()})
    issued_counts.setdefault(name, []).append(row)
    label = "/".join([name, *(str(value) for value in metadata.values())])
    blocks.extend(label.encode("ascii") + b"\t" + outcomes + b"\n")


def write_run(config_path, directory, mode):
    directory.mkdir(parents=True, exist_ok=True)
    raw_config = config_path.read_bytes()
    config = json.loads(raw_config)
    rows = {}
    blocks = bytearray()
    mechanical_codes = {"A": "gate_I", "B": "gate_II", "O": "outside", "?": "miss"}
    if mode == "calibrate":
        record(rows, blocks, "mechanical", {"route": "M"}, mechanical_codes,
               survey(config, mode, "mechanical", "M", CALIBRATION_EVENTS))
    else:
        amplitudes = {(r, h): integrate(r, h) for r in SCHEDULES for h in (0, 1, 2)}
        for route in ("I", "II", "M"):
            for harmonic in (0, 1, 2):
                for axis in ("X", "Y"):
                    metadata = {"route": route, "filter": harmonic, "axis": axis}
                    record(rows, blocks, "spin", metadata,
                           {"+": "plus", "-": "minus", "?": "miss"},
                           spin(config, route, harmonic, axis, amplitudes))
            record(rows, blocks, "mechanical", {"route": route}, mechanical_codes,
                   survey(config, mode, "mechanical", route, SURVEY_EVENTS))
            record(rows, blocks, "position", {"route": route},
                   {"L": "below", "C": "in_gate", "H": "above", "?": "miss"},
                   survey(config, mode, "position", route, SURVEY_EVENTS))
    write_json(directory / f"{mode}.json", rows)
    raw_file = directory / f"{mode}-issued.tsv.gz"
    with raw_file.open("wb") as dest, gzip.GzipFile(filename="", fileobj=dest,
                                                     mode="wb", mtime=0) as archive:
        archive.write(blocks)
    write_json(directory / f"{mode}-provenance.json", {
        "config_sha256": sha(raw_config), "apparatus_py_sha256": sha(Path(__file__).read_bytes()),
        "raw_uncompressed_sha256": sha(blocks),
        "counts_sha256": sha((directory / f"{mode}.json").read_bytes())
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("initialize", "calibrate", "held"))
    parser.add_argument("config", type=Path)
    parser.add_argument("output", type=Path, nargs="?")
    args = parser.parse_args()
    if args.mode == "initialize":
        if args.config.exists():
            parser.error("configuration already exists")
        initialize(args.config)
    elif args.output is None:
        parser.error("an output directory is required")
    else:
        write_run(args.config, args.output, args.mode)
