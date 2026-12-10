"""Analytic flight integrals and the prespecified measurement model for LAW-0024."""
from pathlib import Path
import json

import numpy as np
from scipy.special import j0, ndtr
from scipy.stats import norm, qmc

H, GRAVITY = .060, 9.80665
PERIOD = np.sqrt(8 * H / GRAVITY)
DURATIONS = np.array([[1, 1.12, 1.12, 1.12, .88, .88, .88, 1],
                      [1, 1.12, .88, 1.12, .88, 1.12, .88, 1]])
GATE_TIMES = PERIOD * DURATIONS[:, :4].sum(axis=1)
ROUTES = ['I', 'II', 'M']
MODELS = ['recurrent', 'gaussian', 'conditional_gaussian']
# All are independent standard uncertainties. Shared across the entire campaign.
STANDARDS = {
    'gradient_T_per_m': (.76077e-6, .003 * .76077e-6),
    'apex_m': (H, .0004 * H),
    'gravity_m_per_s2': (GRAVITY, .00003 * GRAVITY),
    'wave_frequency_scale': (1., .00003),
    'floor_speed_m_per_s': (2., .001),
    'analyzer_rad': (0., .003),
    'spin_efficiency': (.98, .001),
    'visibility': (.90, .004),
    'time_efficiency': (.97, .001),
    'time_sigma_s': (.005, .0001),
    'time_offset_s': (0., .00025),
    'position_efficiency': (.97, .001),
    'position_sigma_m': (.005, .0001),
    'position_offset_m': (0., .0005),
    'commissioning_gate_fraction_z': (0., 1.),
}


def draw_standards(uncertain):
    if uncertain:
        uniform = qmc.Sobol(len(STANDARDS), scramble=True, seed=270039).random_base2(12)
        sample = norm.ppf(uniform)
    else:
        sample = np.zeros((1, len(STANDARDS)))
    return {name: mean + width * sample[:, ix] for ix, (name, (mean, width))
            in enumerate(STANDARDS.items())}


def normal_window(center, clock, sigma, half_width=.010):
    return ndtr((center + half_width - clock) / sigma) - ndtr((center - half_width - clock) / sigma)


def flight_response(durations, frequency, gravity, gradient):
    """Integrate g s(D-s)/2 over each complete flight against exp(i omega t)."""
    omega = 2 * np.pi * frequency[:, None]
    halfangle = .5 * omega * durations
    midpoint = np.cumsum(durations, axis=1) - .5 * durations
    profile = (np.sin(halfangle) - halfangle * np.cos(halfangle)) / (2 * halfangle ** 3)
    transform = np.sum(durations ** 3 * np.exp(1j * omega * midpoint) * profile, axis=1)
    return 1.83247e8 * gradient * gravity / 2 * abs(transform)


def probability_blocks(cal, model, commission):
    gravity = cal['gravity_m_per_s2']
    period = np.sqrt(8 * cal['apex_m'] / gravity)
    durations = [period[:, None] * route for route in DURATIONS]
    t4 = [route[:, :4].sum(axis=1) + cal['time_offset_s'] for route in durations]
    gate = [[normal_window(center, t, cal['time_sigma_s']) for center in GATE_TIMES] for t in t4]
    fraction = commission['gate_I'] / (commission['gate_I'] + commission['gate_II'])
    count = commission['gate_I'] + commission['gate_II']
    noisy_fraction = fraction + np.sqrt(fraction * (1 - fraction) / count) * cal['commissioning_gate_fraction_z']
    # Invert the observed conditional fraction I/(I+II), including both gates' leakage.
    a, b = gate
    weight = (noisy_fraction * (b[0] + b[1]) - b[0]) / (
        a[0] - b[0] - noisy_fraction * (a[0] + a[1] - b[0] - b[1]))
    if np.any((weight <= 0) | (weight >= 1)):
        raise ValueError('Commissioning weight outside registered interior')
    arguments = {}
    for n in [1, 2]:
        f = n / PERIOD * cal['wave_frequency_scale']
        arguments[n] = np.array([flight_response(d, f, gravity, cal['gradient_T_per_m']) for d in durations])
    pos = []
    for route in durations:
        vx = np.sqrt(cal['floor_speed_m_per_s'][:, None] ** 2 - (gravity[:, None] * route / 2) ** 2)
        endpoint = np.sum(vx * route, axis=1) + cal['position_offset_m']
        lower = ndtr((2.940 - endpoint) / cal['position_sigma_m'])
        upper = ndtr((endpoint - 2.960) / cal['position_sigma_m'])
        pos.append((lower, 1 - lower - upper, upper))
    blocks = []
    def add(key, issued, probs, stencil):
        blocks.append((key, issued, np.stack(probs, axis=-1), np.array(stencil)))
    zero = np.zeros_like(period)
    one = np.ones_like(period)
    for name, p in zip(ROUTES, [one, zero, weight]):
        def mix(pair):
            return p * pair[0] + (1-p) * pair[1]
        for n in [0, 1, 2]:
            if n == 0:
                coherence = one
            elif model == 'recurrent':
                coherence = mix(j0(arguments[n]))
            elif model == 'conditional_gaussian':
                coherence = mix(np.exp(-arguments[n] ** 2 / 4))
            elif model == 'gaussian':
                coherence = np.exp(-mix(arguments[n] ** 2) / 4)
            else:
                raise ValueError(model)
            for axis, response in [('X', np.cos), ('Y', np.sin)]:
                spin = coherence * cal['visibility'] * response(cal['analyzer_rad'])
                eta = cal['spin_efficiency']
                add(f'spin/{name}/{n}/{axis}', 20000,
                    [eta * (1+spin)/2, eta*(1-spin)/2, 1-eta], [[1,-1,0], [0,0,1]])
        eta = cal['time_efficiency']
        first = mix([gate[0][0], gate[1][0]])
        second = mix([gate[0][1], gate[1][1]])
        add(f'mechanical/{name}', 10000,
            [eta*first, eta*second, eta*(1-first-second), 1-eta], [[1,-1,0,0], [0,0,0,1]])
        eta = cal['position_efficiency']
        probs = [eta*mix(v) for v in zip(*pos)]
        add(f'position/{name}', 10000, [*probs, 1-eta],
            [[0,1,0,0],[-1,0,1,0],[0,0,0,1]])
    return blocks, weight, arguments


def distribution(cal, model, commission):
    blocks, weight, arguments = probability_blocks(cal, model, commission)
    transformed = []
    labels = []
    sizes = []
    for key, issued, probabilities, transform in blocks:
        values = probabilities @ transform.T
        transformed.append(values)
        fields = {'spin':['signed','miss'], 'mechanical':['gate_difference','miss'],
                  'position':['in_gate','above_minus_below','miss']}[key.split('/')[0]]
        labels.extend([f'{key}/{field}' for field in fields])
        # Multinomial all-issued covariance for individual categorical trials.
        second = (transform * probabilities.mean(axis=0)[None, :]) @ transform.T
        sizes.append((second - values.T @ values / len(values)) / issued)
    mu = np.column_stack(transformed)
    cov = (np.cov(mu.T, ddof=0) if len(mu)>1 else np.zeros((mu.shape[1],mu.shape[1])))
    idx = 0
    for block in sizes:
        stop = idx + len(block)
        cov[idx:stop,idx:stop] += block
        idx = stop
    return labels, mu.mean(axis=0), cov, weight, arguments


def read_json(path):
    return json.loads(Path(path).read_text())


def write_json(path, value):
    Path(path).write_text(json.dumps(value, indent=2) + '\n')
