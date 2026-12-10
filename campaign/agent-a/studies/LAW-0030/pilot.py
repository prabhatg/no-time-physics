"""Replay the LAW-0030 pilot frozen on issue #65."""
import json
import math
import random
import statistics


def run():
    rng = random.Random(30030)
    rows = []
    for u in (0, 0.01, 3, 8):
        readings = []
        for _ in range(4000):
            remaining = 64
            for _ in range(2):
                remaining = sum(rng.random() < 0.75 for _ in range(remaining))
            readings.append(1 + u * remaining / 64 + rng.gauss(0, 0.10))
        retention = 0.75**2
        candidate = 1 + u * retention
        rival = (1 + (math.sqrt(1 + u) - 1) * retention)**2
        mean = statistics.mean(readings)
        row = {
            "u": u,
            "issued": len(readings),
            "mean_squared_temperature": mean,
            "sample_sd": statistics.stdev(readings),
            "binomial_plus_thermometer_sd": math.sqrt(u*u*retention*(1-retention)/64 + .01),
            "candidate": candidate,
            "rival": rival,
        }
        rows.append(row)
    control, calibration, *held = rows
    assert abs(control["mean_squared_temperature"] - 1) <= .03
    for model in ("candidate", "rival"):
        assert abs(calibration["mean_squared_temperature"] - calibration[model]) <= .005
    for row in held:
        assert abs(row["mean_squared_temperature"] - row["candidate"]) <= .03
        assert abs(row["mean_squared_temperature"] - row["rival"]) > .03
    return rows


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
