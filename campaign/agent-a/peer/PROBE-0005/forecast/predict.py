"""Independent Agent A predictor for public PROBE-0005 commissioning records only."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import least_squares
from scipy.stats import chi2


def stage(t, amplitude, curvature, offset=0.0):
    """Time is expressed in units of t_ref. amplitude has units of length."""
    u = .5 * np.sqrt(curvature) * t
    ratio = np.ones_like(u, dtype=float)
    np.divide(np.sinh(u), u, out=ratio, where=u != 0)
    return offset + amplitude * t**2 * ratio**2


class Site:
    def __init__(self, calibration, holds, coordinate, cov, c0):
        self.cal = calibration
        self.holds = holds
        self.c0 = c0
        self.ic = [coordinate[r['id'], 't'] for r in calibration]
        self.ix = [coordinate[r['id'], 'x'] for r in calibration]
        self.ih = [coordinate[r['id'], 't'] for r in holds]
        self.io = [coordinate[r['id'], 'x'] for r in holds]
        self.t_ref = max(r['t'] for r in calibration)
        if self.t_ref <= 0:
            raise ValueError('Calibration must span positive return times')
        idx = self.ic + self.ix
        self.w = cholesky(cov[np.ix_(idx, idx)], lower=True)

    def fit(self, observed, mode='free', start=None):
        n = len(self.cal)
        t, x = observed[self.ic], observed[self.ix]
        if start is None:
            u = np.clip(t / self.t_ref, 1.e-7, np.inf)
            a = max(np.median(x / u**2), 1.e-10)
            start = np.r_[a, .1, 0.0, u]
        if mode == 'free':
            def unpack(z):
                return z[0], z[1], z[2], z[3:]
            initial = start
            lower = np.r_[0.0, 0.0, -np.inf, np.zeros(n)]
            upper = np.full(n + 3, np.inf)
        else:
            def unpack(z):
                curvature = 0.0 if mode == 'newton' else (4*z[0]/(self.t_ref*self.c0))**2
                return z[0], curvature, z[1], z[2:]
            initial = np.r_[start[0], start[2], start[3:]]
            lower = np.r_[0.0, -np.inf, np.zeros(n)]
            upper = np.full(n + 2, np.inf)
        def residual(z):
            amplitude, curvature, offset, u = unpack(z)
            delta = np.r_[t - self.t_ref*u, x - stage(u, amplitude, curvature, offset)]
            return solve_triangular(self.w, delta, lower=True, check_finite=False)
        fit = least_squares(residual, initial, bounds=(lower, upper),
                            x_scale='jac', max_nfev=1000,
                            ftol=1.e-10, xtol=1.e-10, gtol=1.e-10)
        if not fit.success:
            raise RuntimeError(f'Calibration fit failed: {fit.message}')
        amplitude, curvature, offset, u = unpack(fit.x)
        return np.r_[amplitude, curvature, offset, u], float(2 * fit.cost)

    def forecast(self, observed, theta):
        return stage(observed[self.ih] / self.t_ref, theta[0], theta[1], theta[2])


def predict(packet, samples=1000, seed=52701):
    if packet['schema'] != 'agent-a-probe-5-public-v1':
        raise ValueError('Use the documented public-input adapter')
    rows = packet['rows']
    ids = [r['id'] for r in rows]
    if len(set(ids)) != len(ids):
        raise ValueError('Duplicate issued record')
    for r in rows:
        if r['role'] not in {'cal', 'hold'}:
            raise ValueError('Unexpected acquisition role')
        if r['role'] == 'hold' and r.get('x') is not None:
            raise ValueError('Held stage is sealed: expected no hidden values')
        for key in ['t', 'x']:
            if r.get(key) is not None and not np.isfinite(r[key]):
                raise ValueError('Use null for a missing record')
    axes = [tuple(axis) for axis in packet['coordinates']]
    coordinate = {value: i for i, value in enumerate(axes)}
    if len(set(axes)) != len(axes):
        raise ValueError('Repeated covariance coordinate')
    by_id = {r['id']: r for r in rows}
    center = np.array([by_id[k].get(axis) or 0. for k, axis in axes])
    cov = np.asarray(packet['covariance'], dtype=float)
    if cov.shape != (len(axes), len(axes)) or not np.allclose(cov, cov.T, rtol=1.e-9, atol=1.e-20):
        raise ValueError('Joint covariance shape or symmetry invalid')
    # Diagonal shot error plus the entire stationary-reference/fiducial covariance.
    eigenvalues, vectors = np.linalg.eigh(cov)
    if eigenvalues.min() < -1.e-12 * max(eigenvalues.max(), np.finfo(float).tiny):
        raise ValueError('Joint covariance is indefinite')
    root = vectors * np.sqrt(np.clip(eigenvalues, 0, None))
    # One common draw per global calibration nuisance. Held x is always a synthetic
    # residual with zero nominal mean. It never contains an observed stage value.
    draws = np.random.default_rng(seed).standard_normal((samples, len(axes))) @ root.T
    pred_columns, names, summaries = [], [], {}
    sites = sorted({r['site'] for r in rows})
    decision_cut = float(chi2.isf(.01 / len(sites), 1))
    for site in sites:
        cohort = [r for r in rows if r['site'] == site]
        train = [r for r in cohort if r['role']=='cal' and r.get('t') is not None and r.get('x') is not None]
        hold = [r for r in cohort if r['role']=='hold' and r.get('t') is not None]
        summary = {'issued_cal': sum(r['role']=='cal' for r in cohort),
                   'usable_cal': len(train), 'issued_hold': sum(r['role']=='hold' for r in cohort),
                   'held_missing_counter': [r['id'] for r in cohort if r['role']=='hold' and r.get('t') is None]}
        summaries[site] = summary
        if len({r['t'] for r in train}) < 2:
            summary['status'] = 'insufficient calibration ranks'
            continue
        model = Site(train, hold, coordinate, cov, packet['supplied_c'])
        theta, q = model.fit(center)
        _, q_newton = model.fit(center, 'newton', theta)
        _, q_fixed = model.fit(center, 'fixed', theta)
        amp, curve = theta[:2]
        acceleration = 8*amp/model.t_ref**2
        # At low launch speed c is unbounded above if zero curvature is admitted.
        # The reported c diagnostic is gated even when the stage predictor works.
        delta_newton, delta_c0 = max(0.,q_newton-q), max(0.,q_fixed-q)
        ident = delta_newton > decision_cut
        summary.update(status='fitted', a=acceleration, c_hat=(4*amp/(model.t_ref*np.sqrt(curve)) if ident else None),
                       c_unbounded_above_at_threshold=not ident,
                       q=q, q_newton=q_newton, q_supplied_c=q_fixed,
                       reject_supplied_c=delta_c0 > decision_cut, free_fit_dof=len(train)-3,
                       zero_offset=theta[2])
        fitted = model.forecast(center, theta)
        if len(hold):
            errors = []
            # Generate on the fitted calibration manifold. A held counter supplies
            # its own central time and does not enter the calibration optimization.
            fitted_center = center.copy()
            fitted_center[model.ic] = model.t_ref * theta[3:]
            fitted_center[model.ix] = stage(theta[3:], amp, curve, theta[2])
            for noise in draws:
                simulated = fitted_center + noise
                simulated_theta, _ = model.fit(simulated, start=theta)
                errors.append(model.forecast(simulated, simulated_theta)-fitted-noise[model.io])
            pred_columns.append(np.asarray(errors))
            names.extend(r['id'] for r in hold)
        summary['outward_stage'] = dict(zip([r['id'] for r in hold], fitted.tolist()))
    out = {'class': 'independent prospective conditional simulation forecast',
           'units': packet['units'], 'sites': summaries, 'ordered_held_ids': names,
           'samples': samples, 'seed': seed, 'simultaneous_c_cutoff': decision_cut}
    if names:
        error = np.concatenate(pred_columns, axis=1)
        out['joint_prediction_error_covariance'] = np.atleast_2d(np.cov(error,rowvar=False)).tolist()
        out['individual_error_quantiles_005_995'] = np.quantile(error,[.005,.995],axis=0).T.tolist()
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('public_packet', type=Path)
    ap.add_argument('output', type=Path)
    ap.add_argument('--samples', type=int, default=1000)
    args = ap.parse_args()
    if args.samples < 2: ap.error('At least two draws are required for covariance')
    result = predict(json.loads(args.public_packet.read_text()), args.samples)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
