"""Prospective analytic predictor for LAW-0025.

This module reads only a separately issued third-return commissioning table.
It does not generate or read held observations.
"""
from pathlib import Path
import json

import numpy as np
from scipy.special import j0, ndtr
from scipy.stats import norm, qmc

H = 0.060
GRAVITY = 9.80665
PERIOD = np.sqrt(8 * H / GRAVITY)
SCHEDULES = np.array([
    [1, 1.12, .88, 1.12, .88, 1.12, .88, 1],       # II
    [1, 1.12, 1.12, .88, .88, .88, 1.12, 1],       # III
])
ROUTES = ["II", "III", "M2"]
THIRD_RETURN = PERIOD * SCHEDULES[:, :3].sum(axis=1)
FOURTH_RETURN = PERIOD * SCHEDULES[:, :4].sum(axis=1)
STANDARDS = {
    "gradient_T_per_m": (.76077e-6, .003 * .76077e-6),
    "apex_m": (H, .0004 * H),
    "gravity_m_per_s2": (GRAVITY, .00003 * GRAVITY),
    "wave_frequency_scale": (1., .00003),
    "floor_speed_m_per_s": (2., .001),
    "analyzer_rad": (0., .003),
    "spin_efficiency": (.98, .001),
    "visibility": (.90, .004),
    "third_efficiency": (.97, .001),
    "third_sigma_s": (.005, .0001),
    "third_offset_s": (0., .00025),
    "fourth_efficiency": (.97, .001),
    "fourth_sigma_s": (.005, .0001),
    "fourth_offset_s": (0., .00025),
    "position_efficiency": (.97, .001),
    "position_sigma_m": (.005, .0001),
    "position_offset_m": (0., .0005),
    "commission_fraction_z": (0., 1.),
}


def read_json(path):
    return json.loads(Path(path).read_text())


def write_json(path, value):
    Path(path).write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")


def draw_standards(uncertain):
    if uncertain:
        unit = qmc.Sobol(len(STANDARDS), scramble=True, seed=250039).random_base2(12)
        sample = norm.ppf(unit)
    else:
        sample = np.zeros((1, len(STANDARDS)))
    return {
        name: mean + width * sample[:, i]
        for i, (name, (mean, width)) in enumerate(STANDARDS.items())
    }


def normal_window(center, clock, sigma, half_width=.010):
    return ndtr((center + half_width - clock) / sigma) - ndtr(
        (center - half_width - clock) / sigma
    )


def flight_response(durations, frequency, gravity, gradient):
    omega = 2 * np.pi * frequency[:, None]
    halfangle = .5 * omega * durations
    midpoint = np.cumsum(durations, axis=1) - .5 * durations
    profile = (
        np.sin(halfangle) - halfangle * np.cos(halfangle)
    ) / (2 * halfangle ** 3)
    transform = np.sum(
        durations ** 3 * np.exp(1j * omega * midpoint) * profile, axis=1
    )
    return 1.83247e8 * gradient * gravity / 2 * abs(transform)


def block_probabilities(cal, commission, forced_weight=None):
    gravity = cal["gravity_m_per_s2"]
    period = np.sqrt(8 * cal["apex_m"] / gravity)
    durations = [period[:, None] * route for route in SCHEDULES]
    third = [
        route[:, :3].sum(axis=1) + cal["third_offset_s"] for route in durations
    ]
    third_gate = [
        [normal_window(center, time, cal["third_sigma_s"]) for center in THIRD_RETURN]
        for time in third
    ]
    observed = commission["gate_II"] / (
        commission["gate_II"] + commission["gate_III"]
    )
    count = commission["gate_II"] + commission["gate_III"]
    observed = observed + np.sqrt(observed * (1 - observed) / count) * cal[
        "commission_fraction_z"
    ]
    a, b = third_gate
    weight = (
        observed * (b[0] + b[1]) - b[0]
    ) / (
        a[0] - b[0] - observed * (a[0] + a[1] - b[0] - b[1])
    )
    if forced_weight is not None:
        weight = np.full_like(weight, forced_weight)
    if forced_weight is None and np.any((weight <= 0) | (weight >= 1)):
        raise ValueError("commissioned mixture is outside the registered interior")

    arguments = {}
    for harmonic in (1, 2):
        frequency = harmonic / PERIOD * cal["wave_frequency_scale"]
        arguments[harmonic] = np.array([
            flight_response(route, frequency, gravity, cal["gradient_T_per_m"])
            for route in durations
        ])

    fourth = [
        route[:, :4].sum(axis=1) + cal["fourth_offset_s"] for route in durations
    ]
    fourth_gate = [
        normal_window(FOURTH_RETURN[0], time, cal["fourth_sigma_s"])
        for time in fourth
    ]
    position = []
    for route in durations:
        vx = np.sqrt(
            cal["floor_speed_m_per_s"][:, None] ** 2
            - (gravity[:, None] * route / 2) ** 2
        )
        endpoint = np.sum(vx * route, axis=1) + cal["position_offset_m"]
        below = ndtr((2.940 - endpoint) / cal["position_sigma_m"])
        above = ndtr((endpoint - 2.960) / cal["position_sigma_m"])
        position.append((below, 1 - below - above, above))

    blocks = []
    def add(key, issued, probabilities, transform):
        blocks.append((
            key, issued, np.stack(probabilities, axis=-1), np.array(transform)
        ))
    one = np.ones_like(period)
    zero = np.zeros_like(period)
    for name, p in zip(ROUTES, (one, zero, weight)):
        def mix(values):
            return p * values[0] + (1 - p) * values[1]
        if name == "M2":
            for harmonic in (0, 1, 2):
                coherence = one if harmonic == 0 else mix(j0(arguments[harmonic]))
                for axis, response in (("X", np.cos), ("Y", np.sin)):
                    signal = coherence * cal["visibility"] * response(cal["analyzer_rad"])
                    eta = cal["spin_efficiency"]
                    add(
                        f"spin/{name}/{harmonic}/{axis}",
                        30000,
                        [eta * (1 + signal) / 2, eta * (1 - signal) / 2, 1 - eta],
                        [[1, -1, 0], [0, 0, 1]],
                    )
        eta = cal["third_efficiency"]
        first = mix([third_gate[0][0], third_gate[1][0]])
        second = mix([third_gate[0][1], third_gate[1][1]])
        add(
            f"third/{name}", 10000,
            [eta * first, eta * second, eta * (1 - first - second), 1 - eta],
            [[1, -1, 0, 0], [0, 0, 0, 1]],
        )
        eta = cal["position_efficiency"]
        values = [eta * mix(v) for v in zip(*position)]
        add(
            f"position/{name}", 10000, [*values, 1 - eta],
            [[0, 1, 0, 0], [-1, 0, 1, 0], [0, 0, 0, 1]],
        )
    eta = cal["fourth_efficiency"]
    for name, probability in zip(ROUTES[:2], fourth_gate):
        add(
            f"fourth/{name}", 10000,
            [eta * probability, eta * (1 - probability), 1 - eta],
            [[1, 0, 0], [0, 0, 1]],
        )
    return blocks, weight, arguments


def distribution(cal, commission, forced_weight=None):
    blocks, weight, arguments = block_probabilities(cal, commission, forced_weight)
    transformed = []
    labels = []
    sampling = []
    for key, issued, probabilities, transform in blocks:
        values = probabilities @ transform.T
        transformed.append(values)
        family = key.split("/")[0]
        fields = {
            "spin": ["signed", "miss"],
            "third": ["gate_difference", "miss"],
            "fourth": ["in_gate", "miss"],
            "position": ["in_gate", "above_minus_below", "miss"],
        }[family]
        labels.extend(f"{key}/{field}" for field in fields)
        mean_p = probabilities.mean(axis=0)
        second = (transform * mean_p[None, :]) @ transform.T
        sampling.append((second - values.T @ values / len(values)) / issued)
    mean_matrix = np.column_stack(transformed)
    covariance = np.cov(mean_matrix.T, ddof=0)
    index = 0
    for block in sampling:
        stop = index + len(block)
        covariance[index:stop, index:stop] += block
        index = stop
    return labels, mean_matrix.mean(axis=0), covariance, weight, arguments
