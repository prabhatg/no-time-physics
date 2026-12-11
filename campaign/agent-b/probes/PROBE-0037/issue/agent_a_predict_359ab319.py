"""Agent A's PROBE-0037 forecasts from the public calibration and route counts."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean


CHANNELS = ("Z", "L", "V")


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate field in public packet")
    return result


def require_fields(row, keys):
    if not isinstance(row, dict) or row.keys() != keys:
        raise ValueError("Unexpected fields in public packet")


def is_count(value):
    return type(value) is int and value >= 0


def calibration(rows):
    for row in rows:
        require_fields(row, {"counts", "cycles", "sign", "survived", "trials"})
        require_fields(row["counts"], set(CHANNELS))
        if (row["sign"] not in (-1, 1)
                or not all(is_count(n) for n in row["counts"].values())
                or not math.isfinite(row["cycles"])
                or not 0 < row["survived"] <= row["trials"]):
            raise ValueError("Invalid public calibration row")

    exposures = {channel: mean(row["counts"][channel] for row in rows) for channel in CHANNELS}
    if any(exposure <= 0 for exposure in exposures.values()):
        raise ValueError("Invalid reference exposure")
    clock_rates = {}
    for sign in (-1, 1):
        signed = [row for row in rows if row["sign"] == sign]
        clock_rates[sign] = (
            mean(row["cycles"] for row in signed),
            mean(-math.log(row["survived"] / row["trials"]) for row in signed),
        )
    return exposures, clock_rates


def ratio(numerator, denominator):
    if any(count == 0 for count in denominator):
        return None
    return [a / b for a, b in zip(numerator, denominator)]


def predict_route(row, exposures, clock_rates):
    require_fields(row, {"counts", "id", "sign", "trials"})
    require_fields(row["counts"], set(CHANNELS))
    signs = row["sign"]
    if (len(signs) != 4 or any(sign not in (-1, 1) for sign in signs)
            or any(len(counts) != len(signs) or not all(map(is_count, counts))
                   for counts in row["counts"].values())
            or not is_count(row["trials"]) or row["trials"] == 0):
        return {"refused": "Invalid signed gate record or cohort"}

    z, line, volume = ([count / exposures[channel] for count in row["counts"][channel]]
                       for channel in CHANNELS)
    scales_by_model = {
        "E1": ratio(volume, line),
        "E2": ratio(line, z),
        "volume_only": [math.sqrt(count) for count in volume],
    }
    calls = {}
    for name, scales in scales_by_model.items():
        if scales is None:
            calls[name] = {"refused": "Zero denominator in a gate"}
            continue
        calls[name] = {
            "cycles": math.fsum(scale * clock_rates[sign][0] for scale, sign in zip(scales, signs)),
            "hazard": math.fsum(scale * clock_rates[sign][1] for scale, sign in zip(scales, signs)),
            "route_interval_units": math.fsum(scales),
        }
    return calls


def forecast(packet):
    require_fields(packet, {"calibration", "routes"})
    exposures, clock_rates = calibration(packet["calibration"])
    calls = {}
    for route in packet["routes"]:
        run_id = route["id"]
        if not isinstance(run_id, str) or not run_id or run_id in calls:
            raise ValueError("Route IDs must be nonempty and unique")
        calls[run_id] = predict_route(route, exposures, clock_rates)
    return {"calls": calls}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("public_packet", type=Path)
    parser.add_argument("forecasts", type=Path)
    args = parser.parse_args()
    packet = json.loads(args.public_packet.read_bytes(), object_pairs_hook=unique_keys)
    encoded = json.dumps(forecast(packet), indent=2, sort_keys=True, allow_nan=False)
    args.forecasts.write_text(encoded + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
