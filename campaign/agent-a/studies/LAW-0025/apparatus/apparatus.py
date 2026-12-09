"""Independent event-level apparatus for LAW-0025; Python 3 standard library."""
import argparse
import collections
import gzip
import hashlib
import json
import math
from pathlib import Path
import random
import secrets

GRAVITY = 9.80665
APEX = 0.060
FLOOR_SPEED = 2.0
GYRO = 1.83247e8
GRADIENT = 0.76077e-6
PERIOD = math.sqrt(8 * APEX / GRAVITY)
SCHEDULES = {
    "II": (1, 1.12, .88, 1.12, .88, 1.12, .88, 1),
    "III": (1, 1.12, 1.12, .88, .88, .88, 1.12, 1),
}
THIRD_CENTERS = {name: sum(values[:3]) * PERIOD for name, values in SCHEDULES.items()}
FOURTH_CENTER = 4.12 * PERIOD
POSITION_CENTER = 2.950
COMMISSIONING_EVENTS = 20_000
SPIN_EVENTS = 30_000
SURVEY_EVENTS = 10_000


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n")


def initialize(config_path, commitment_path):
    if config_path.exists() or commitment_path.exists():
        raise SystemExit("configuration or commitment already exists")
    config = {
        "fraction_II_micro": 200_000 + secrets.randbelow(600_001),
        "salt": secrets.token_hex(32),
        "seed": secrets.token_hex(32),
    }
    write_json(config_path, config)
    write_json(commitment_path, {
        "schema": "LAW-0025-sealed-apparatus-v1",
        "config_sha256": digest(config_path.read_bytes()),
        "apparatus_sha256": digest(Path(__file__).read_bytes()),
    })


def stream(config, channel):
    material = bytes.fromhex(config["seed"]) + b"/LAW-0025/" + channel.encode("ascii")
    return random.Random(int.from_bytes(hashlib.sha256(material).digest(), "big"))


def gaussian(rng):
    return math.sqrt(-2 * math.log1p(-rng.random())) * math.cos(math.tau * rng.random())


def chosen_route(label, fraction_ii, rng):
    if label == "M2":
        return "II" if rng.random() < fraction_ii else "III"
    return label


def trajectory(route):
    time = position = 0.0
    flights = []
    for stretch in SCHEDULES[route]:
        duration = PERIOD * stretch
        vertical_speed = GRAVITY * duration / 2
        horizontal_speed = math.sqrt(FLOOR_SPEED**2 - vertical_speed**2)
        flights.append((time, position, duration, horizontal_speed, vertical_speed))
        time += duration
        position += horizontal_speed * duration
    return flights, time, position


def phase_coefficients(route, harmonic, steps=4096):
    if harmonic == 0:
        return 0.0, 0.0
    frequency = math.tau * harmonic / PERIOD
    real_terms = []
    imag_terms = []
    flights, _, _ = trajectory(route)
    for start, _, duration, _, vertical_speed in flights:
        dt = duration / steps
        for index in range(steps):
            local = (index + .5) * dt
            height = vertical_speed * local - GRAVITY * local**2 / 2
            angle = frequency * (start + local)
            real_terms.append(height * math.cos(angle) * dt)
            imag_terms.append(height * math.sin(angle) * dt)
    scale = GYRO * GRADIENT
    return scale * math.fsum(real_terms), scale * math.fsum(imag_terms)


def spin(config, harmonic, axis, amplitudes):
    label = f"held/spin/M2/{harmonic}/{axis}"
    route_rng = stream(config, label + "/route")
    phase_rng = stream(config, label + "/phase")
    spin_rng = stream(config, label + "/projection")
    loss_rng = stream(config, label + "/loss")
    fraction_ii = config["fraction_II_micro"] / 1_000_000
    outcomes = bytearray()
    for _ in range(SPIN_EVENTS):
        route = chosen_route("M2", fraction_ii, route_rng)
        drive_phase = math.tau * phase_rng.random()
        cosine, sine = amplitudes[route, harmonic]
        accumulated = cosine * math.cos(drive_phase) - sine * math.sin(drive_phase)
        polarization = math.cos(accumulated) if axis == "X" else math.sin(accumulated)
        plus = spin_rng.random() < (1 + .90 * polarization) / 2
        detected = loss_rng.random() < .98
        outcomes.append(ord("+" if plus else "-") if detected else ord("?"))
    return outcomes


def survey(config, mode, instrument, label, count):
    prefix = f"{mode}/{instrument}/{label}"
    route_rng = stream(config, prefix + "/route")
    noise_rng = stream(config, prefix + "/noise")
    loss_rng = stream(config, prefix + "/loss")
    fraction_ii = config["fraction_II_micro"] / 1_000_000
    outcomes = bytearray()
    for _ in range(count):
        route = chosen_route(label, fraction_ii, route_rng)
        flights, _, endpoint = trajectory(route)
        if instrument == "third_return":
            reading = flights[3][0] + .005 * gaussian(noise_rng)
            code = "O"
            if abs(reading - THIRD_CENTERS["II"]) <= .010:
                code = "A"
            elif abs(reading - THIRD_CENTERS["III"]) <= .010:
                code = "B"
        elif instrument == "fourth_return":
            reading = flights[4][0] + .005 * gaussian(noise_rng)
            code = "I" if abs(reading - FOURTH_CENTER) <= .010 else "O"
        else:
            reading = endpoint + .005 * gaussian(noise_rng)
            code = "L" if reading < POSITION_CENTER - .010 else (
                "H" if reading > POSITION_CENTER + .010 else "C"
            )
        outcomes.append(ord(code) if loss_rng.random() < .97 else ord("?"))
    return outcomes


def record(rows, raw, kind, metadata, fields, outcomes):
    counts = collections.Counter(outcomes)
    result = dict(metadata, issued=len(outcomes))
    result.update({field: counts[ord(symbol)] for symbol, field in fields.items()})
    rows.setdefault(kind, []).append(result)
    label = "/".join([kind, *(str(value) for value in metadata.values())])
    raw.extend(label.encode("ascii") + b"\t" + outcomes + b"\n")


def write_run(config_path, output, mode):
    output.mkdir(parents=True, exist_ok=True)
    raw_config = config_path.read_bytes()
    config = json.loads(raw_config)
    rows = {}
    raw = bytearray()
    third_fields = {"A": "gate_II", "B": "gate_III", "O": "outside", "?": "miss"}
    if mode == "commissioning":
        record(rows, raw, "third_return", {"route": "M2"}, third_fields,
               survey(config, mode, "third_return", "M2", COMMISSIONING_EVENTS))
    else:
        amplitudes = {(route, harmonic): phase_coefficients(route, harmonic)
                      for route in SCHEDULES for harmonic in (0, 1, 2)}
        for harmonic in (0, 1, 2):
            for axis in ("X", "Y"):
                record(rows, raw, "spin", {"route": "M2", "filter": harmonic, "axis": axis},
                       {"+": "plus", "-": "minus", "?": "miss"},
                       spin(config, harmonic, axis, amplitudes))
        for label in ("II", "III", "M2"):
            record(rows, raw, "third_return", {"route": label}, third_fields,
                   survey(config, mode, "third_return", label, SURVEY_EVENTS))
        for label in ("II", "III"):
            record(rows, raw, "fourth_return", {"route": label},
                   {"I": "in_gate", "O": "outside", "?": "miss"},
                   survey(config, mode, "fourth_return", label, SURVEY_EVENTS))
        for label in ("II", "III", "M2"):
            record(rows, raw, "position", {"route": label},
                   {"L": "below", "C": "in_gate", "H": "above", "?": "miss"},
                   survey(config, mode, "position", label, SURVEY_EVENTS))
    write_json(output / f"{mode}.json", rows)
    compressed = output / f"{mode}-issued.tsv.gz"
    with compressed.open("wb") as target, gzip.GzipFile(filename="", fileobj=target,
                                                         mode="wb", mtime=0) as archive:
        archive.write(raw)
    write_json(output / f"{mode}-provenance.json", {
        "apparatus_sha256": digest(Path(__file__).read_bytes()),
        "config_sha256": digest(raw_config),
        "counts_sha256": digest((output / f"{mode}.json").read_bytes()),
        "raw_uncompressed_sha256": digest(raw),
    })


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("initialize", "commissioning", "held"))
    parser.add_argument("config", type=Path)
    parser.add_argument("output", type=Path)
    arguments = parser.parse_args()
    if arguments.mode == "initialize":
        initialize(arguments.config, arguments.output)
    else:
        write_run(arguments.config, arguments.output, arguments.mode)
