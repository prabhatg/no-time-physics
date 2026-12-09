"""Acquire independent synthetic standards, with no use of the held-out runs."""
import json
from pathlib import Path

import numpy as np

cfg = json.loads(Path('settings.json').read_text())
v = cfg['truth']
rng = np.random.Generator(np.random.PCG64(cfg['calibration_seed']))
n = cfg['calibration_issues']
rows = {}
for name in ['polarization', 'fidelity', 'efficiency', 'hemisphere_error']:
    probability = (1 + v[name]) / 2 if name == 'polarization' else v[name]
    successes = int(rng.binomial(n, probability))
    p = successes / n
    value = 2 * p - 1 if name == 'polarization' else p
    uncertainty = np.sqrt(p * (1 - p) / n) * (2 if name == 'polarization' else 1)
    rows[name] = dict(value=value, se=float(uncertainty), successes=successes, trials=n)

tt = rng.exponential(v['lifetime'], n)
rows['lifetime'] = dict(value=float(tt.mean()), se=float(tt.std(ddof=1) / np.sqrt(n)),
                        time_sum=float(tt.sum()), time_squared_sum=float(tt @ tt), trials=n)
# Independent rotation monitors and a nondecay energy reference have supplied
# Gaussian repeatability in radians and endpoint fractions, respectively.
for name, nominal, width in [('angle1', v['angle1'], .004), ('angle2', v['angle2'], .004),
                              ('energy_cut', cfg['energy_cut'], .001)]:
    standards = rng.normal(nominal, width, 100)
    rows[name] = dict(value=float(standards.mean()), se=float(standards.std(ddof=1) / 10),
                      sample_sum=float(standards.sum()), sample_squared_sum=float(standards @ standards),
                      trials=100)
Path('calibrations.json').write_text(json.dumps(rows, indent=2) + '\n')
