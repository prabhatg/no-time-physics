"""Independent scoring of one public PROBE-0009 issue, with exact event recount.

Run after both predictions and prospective seed commitments, after the issuance
hashes have been published and the public reveal is available. The CLI requires
both independently posted issue hashes; it does not read an issuer output score.
"""
import argparse
from collections import Counter
import gzip
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular
from scipy.stats import chi2

TRITS = 'EL?'
NAMES = dict(zip(TRITS, ('early', 'late', 'missing')))
N_MAIN = 200000
N_CONTROL = 30000
KEYS = ('primary', 'control/coil_off_x', 'control/second_harmonic_x')
CELLS = ('late_late_late', 'early_late_late', 'late_early_late',
         'early_early_late', 'late_early_early', 'early_early_early')
LABELS = [f'{s}_{c}' for s in ('p', 'spin') for c in CELLS]
SEALED_CONFIG = '068362042f5c716c3e28ce8e3bfdd1e20eea1c6b7e35f8ce76aaf61dd2f1bd4b'
INSTRUMENT = '909b9c9d3000999ce6cc5497337bdcf0e754e8ad187027f1c64cfb3a594a8e56'
FORECAST_COMMIT = '130a33ea62aa9136fba332cee70f8111f75c6e22'


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def count_stream(event, held):
    """Read all preparations, including records outside the six scored cells."""
    groups = {}
    for line in event.decode('ascii').splitlines():
        name, *cols = line.split('\t')
        require(name not in groups and name in KEYS, 'unexpected or duplicate cohort')
        groups[name] = cols
    require(tuple(sorted(groups)) == tuple(sorted(KEYS)), 'missing cohort')
    require(held['total_issued'] == N_MAIN + 2*N_CONTROL, 'issued denominator')
    second, fifth, sixth, spin = groups['primary']
    n = held['primary']['issued']
    require(n == N_MAIN and all(len(c) == n for c in groups['primary']), 'primary length')
    require(set(spin) <= set('+-?') and all(set(c) <= set(TRITS) for c in (second,fifth,sixth)), 'event alphabet')
    tab = Counter(map(''.join, zip(second,fifth,sixth,spin)))
    expected_names = {'_'.join(NAMES[c] for c in ts) for ts in itertools.product(TRITS, repeat=3)}
    for family in ('cells','spin_plus','spin_minus','spin_missing'):
        require(set(held['primary'][family]) == expected_names, '27 cell labels needed')
    f, s = {}, {}
    for ts in itertools.product(TRITS, repeat=3):
        key = ''.join(ts)
        name = '_'.join(NAMES[c] for c in ts)
        counts = {symbol:tab.get(key+symbol,0) for symbol in '+-?'}
        require(held['primary']['cells'][name] == sum(counts.values()), f'cell recount {name}')
        for symbol, field in zip('+-?', ('spin_plus','spin_minus','spin_missing')):
            require(held['primary'][field][name] == counts[symbol], f'{field} recount {name}')
        f[name] = sum(counts.values())
        s[name] = counts['+'] - counts['-']
    y = [f[k]/n for k in CELLS] + [s[k]/n for k in CELLS]
    aux = {}
    for field in KEYS[1:]:
        (column,) = groups[field]
        require(len(column) == N_CONTROL and set(column) <= set('+-?'), 'control shape')
        brief = held['controls'][field.removeprefix('control/')]
        observed = {'issued':N_CONTROL, **{tag:column.count(sym) for tag,sym in zip(('plus','minus','missing'),'+-?')}}
        require(brief == observed, 'control recount')
        aux[field] = dict(**observed, signed_per_issued=(observed['plus']-observed['minus'])/N_CONTROL)
    missing_any_pointer = sum(v for k,v in f.items() if 'missing' in k)
    other_all_read = n - missing_any_pointer - sum(f[k] for k in CELLS)
    return np.asarray(y),dict(
        primary_issued=n, controls=aux,
        primary_missing_pointer=dict(zip(('second','fifth','sixth'), (c.count('?') for c in (second,fifth,sixth)))),
        primary_missing_any_pointer=missing_any_pointer, primary_missing_spin=spin.count('?'),
        primary_all_read_off_pattern=other_all_read,
        primary_signed_spin_given_cell={k:s[k]/f[k] if f[k] else None for k in CELLS})


def whiten(residual, covariance):
    lower = np.linalg.cholesky(covariance)
    z = solve_triangular(lower, residual, lower=True)
    return float(z @ z)


def quadratic(y, forecast):
    require(forecast['labels'] == LABELS, 'peer labels or order')
    mu, var = np.array(forecast['mean']), np.array(forecast['cov'])
    require(mu.shape == (12,) and var.shape == (12,12), 'forecast shape')
    require(np.isfinite(mu).all() and np.isfinite(var).all(), 'finite forecast')
    require(np.allclose(var, var.T,rtol=1e-10,atol=1.e-16),'asymmetric covariance')
    delta = y-mu
    # Schur complement independently splits spin innovation from count fluctuation.
    A = var[:6,:6]
    B = var[6:,:6]
    conditional_mean_shift = B @ np.linalg.solve(A, delta[:6])
    conditional_cov = var[6:,6:] - B @ np.linalg.solve(A,B.T)
    qf = whiten(delta[:6], A)
    qs = whiten(delta[6:]-conditional_mean_shift, conditional_cov)
    q = whiten(delta,var)
    require(np.isclose(q,qf+qs,rtol=1.e-9,atol=1.e-8), 'failed Q decomposition')
    limit = float(chi2.ppf(.99,12))
    return dict(Q=q,Q_frequencies=qf,Q_spin_given_frequencies=qs,threshold=limit,inside=q<=limit,
                signed_z=dict(zip(LABELS,(delta/np.sqrt(np.diag(var))).tolist())))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for field in ('peer','held','event_gz','provenance'):
        p.add_argument(field,type=Path)
    for val in ('count-sha','event-sha','peer-sha'):
        p.add_argument('--'+val,required=True)
    args=p.parse_args()
    hb=args.held.read_bytes()
    ev=gzip.decompress(args.event_gz.read_bytes())
    fb=args.peer.read_bytes()
    receipt=json.loads(args.provenance.read_bytes())
    require(digest(hb)==receipt['counts_sha256']==args.count_sha, 'issued count SHA')
    require(digest(ev)==receipt['events_uncompressed_sha256']==args.event_sha, 'issued event SHA')
    require(digest(fb)==args.peer_sha, 'peer forecast SHA')
    require(receipt['config_sha256']==SEALED_CONFIG and receipt['instrument_sha256']==INSTRUMENT,'source seal')
    held=json.loads(hb)
    require(held['forecast_commit']==FORECAST_COMMIT, 'B freeze')
    y,aux=count_stream(ev,held)
    out=dict(score=quadratic(y,json.loads(fb)),observed=dict(zip(LABELS,y.tolist())),ledger=aux)
    print(json.dumps(out,indent=2,allow_nan=False))


if __name__ == '__main__':
    main()
