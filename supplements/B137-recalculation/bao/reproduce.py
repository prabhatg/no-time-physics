#!/usr/bin/env python3
"""Recalculate two DESI DR1 measurements from published, rounded summaries."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def simpson(f, low, high, panels):
    if panels <= 0 or panels % 2:
        raise ValueError('Simpson quadrature needs a positive, even panel count')
    h = (high - low) / panels
    weights = (4 if i % 2 else 2 for i in range(1, panels))
    samples = (weight * f(low + i * h) for i, weight in enumerate(weights, 1))
    return h * (f(low) + f(high) + math.fsum(samples)) / 3


def dimensionless_distance(measurement, model, omega_m, panels, use_scale_factor=False):
    z = measurement['z']
    if model == 'coasting':
        if measurement['quantity'] == 'D_H/r_d':
            return 1 / (1 + z)
        return math.log1p(z)
    if measurement['quantity'] == 'D_H/r_d':
        return 1 / math.sqrt(omega_m * (1 + z)**3 + 1 - omega_m)
    if use_scale_factor:
        # Re-express the comoving line-of-sight integral in a = 1/(1+z).
        def integrand_a(a):
            return 1 / math.sqrt(omega_m * a + (1 - omega_m) * a**4)
        return simpson(integrand_a, 1 / (1 + z), 1, panels)
    def integrand_z(x):
        return 1 / math.sqrt(omega_m * (1 + x)**3 + 1 - omega_m)
    return simpson(integrand_z, 0, z, panels)


def score(cal, target, rho, model, omega_m, panels, use_scale_factor=False):
    base = dimensionless_distance(cal, model, omega_m, panels, use_scale_factor)
    dest = dimensionless_distance(target, model, omega_m, panels, use_scale_factor)
    ratio = dest / base
    empirical_covariance = rho * cal['sigma'] * target['sigma']
    prediction = ratio * cal['mean']
    sigma = math.sqrt((ratio * cal['sigma'])**2 + target['sigma']**2
                      - 2 * ratio * empirical_covariance)
    pull = (prediction - target['mean']) / sigma
    return {'transfer_ratio': ratio, 'prediction': prediction, 'residual_sigma': sigma,
            'signed_pull': pull, 'cal_target_covariance': empirical_covariance}


def main():
    data = json.loads((ROOT / 'inputs.json').read_text())
    results = {}
    for study, case in data['cases'].items():
        cal = data['observables'][case['calibration']]
        target = data['observables'][case['target']]
        original = data['handoff'][study]
        results[study] = {}
        for model in ('LCDM', 'coasting'):
            args = (cal, target, case['rho'], model, data['omega_m'])
            coarse = score(*args, 64)
            fine = score(*args, 1024)
            alternate = score(*args, 2048, use_scale_factor=True)
            reported_pull = original[f'{model}_pull']
            result = {**fine, 'observed_target': target['mean'],
                      'inside_two_sigma': abs(fine['signed_pull']) <= data['handoff']['absolute_pull_limit'],
                      'handoff_pull': reported_pull,
                      'pull_minus_handoff': fine['signed_pull'] - reported_pull,
                      'coarse_minus_fine_pull': coarse['signed_pull'] - fine['signed_pull'],
                      'alternate_minus_fine_pull': alternate['signed_pull'] - fine['signed_pull']}
            if model == 'LCDM':
                result['handoff_prediction'] = original['LCDM_prediction']
                result['prediction_minus_handoff'] = fine['prediction'] - original['LCDM_prediction']
                result['handoff_coarse_minus_fine_pull'] = original['corrected_signed_grid_delta_pull']
                result['grid_128_minus_1024_pull'] = score(*args, 128)['signed_pull'] - fine['signed_pull']
                assert abs(result['prediction_minus_handoff']) < 0.5001e-6, study
            assert abs(result['pull_minus_handoff']) < 0.5001e-6, (study, model)
            assert abs(result['alternate_minus_fine_pull']) < 1e-9, (study, model)
            results[study][model] = result
    print(json.dumps(results, indent=2, sort_keys=True, allow_nan=False))


if __name__ == '__main__':
    main()
