"""Agent A's preregistered LAW-0026 v2 evaluator. It never generates an issue."""
import argparse
import gzip
import hashlib
import json
import math
import re
from itertools import accumulate, chain
from pathlib import Path

import numpy as np
from scipy.stats import chi2, norm


TRITS = ('early', 'late', 'missing')
CELLS = tuple(a + '_' + b for a in TRITS for b in TRITS)
SPIN_CELLS = ('early_early', 'early_late', 'late_early', 'late_late')
LABELS = [*('p_' + c for c in CELLS[:-1]), *('spin_' + c for c in SPIN_CELLS), 'heat_kBT_per_issue']
SPINS = ('coil_off_x', 'coil_off_y', 'fundamental_y', 'second_harmonic_x', 'second_harmonic_y')
CONTROLS = (*SPINS, 'separate_heat', 'ruler_mean', 'ruler_missing', 'spin_missing')
MODELS = ('q0', 'q10', 'q20', 'q35', 'q50', 'factorized', 'last_record')
N, N_SPIN, N_RESET, N_RULER = 100_000, 30_000, 40_000, 40_000
TOTAL = N + len(SPINS) * N_SPIN + N_RESET + N_RULER
HASHES = {
    'instrument_sha256': 'b50f4daa18a879f331c65cf423612672f6aa25ad2fe6afc53291c754ce8f93d7',
    'codes_sha256': '0233f4a72dd90d228f4a8c4dd1575ffbdd127ec90dbf793dddf1b01fe530ed94',
    'code_tables_sha256': 'e0fed9fd01c84d4ef86a9a9840e777900240e273237dfffd99bdb7a723d13168',
}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def count(value):
    need(type(value) is int and value >= 0, 'malformed event count')
    return value


def checked_cells(row):
    need(set(row) == set(CELLS), 'expected all nine pointer cells')
    return [count(row[c]) for c in CELLS]


def read_reset(row, issued):
    need(row['issued'] == issued and count(row['code_length_bits']) > 0, 'reset denominator or length')
    need(row['calorimeter_read_sd'] == .0025, 'unexpected calorimeter resolution')
    heat = row['calorimeter_kBT_per_issue']
    need(math.isfinite(heat), 'nonfinite calorimeter reading')
    return heat


def check_ruler(row, n):
    need(row['issued'] == n, 'ruler issued')
    need(sum(count(row[k]) for k in ('below', 'in_gate', 'above', 'missing')) == n, 'ruler accounting')
    need(n - row['missing'] >= 2 and math.isfinite(row['mean_m']) and
         math.isfinite(row['sample_sd_m']) and row['sample_sd_m'] >= 0, 'ruler reading')


def readings(held):
    need(held['study'] == 'LAW-0026 v2' and held['status'] == 'held; one issue only', 'held identity')
    need(held['total_issued'] == TOTAL, 'total issued')
    primary = held['primary']
    separate = held['reset_separate_codes']
    joint, plus, minus, miss = (checked_cells(primary[key]) for key in
                               ('joint_counts', 'spin_plus', 'spin_minus', 'spin_missing'))
    need(primary['issued'] == sum(joint) == N, 'primary denominator')
    need(all(j == p + m + d for j, p, m, d in zip(joint, plus, minus, miss)), 'primary spin accounting')
    need(sum(checked_cells(separate['joint_counts'])) == N_RESET, 'separate pointer accounting')
    check_ruler(primary['ruler'], N)
    ruler = held['ruler_control']
    check_ruler(ruler, N_RULER)
    values = [v / N for v in joint[:-1]]
    values.extend((primary['spin_plus'][c] - primary['spin_minus'][c]) / N for c in SPIN_CELLS)
    values.append(read_reset(primary['reset_joint_code'], N))
    controls = {'ruler_mean': ruler['mean_m'], 'ruler_missing': ruler['missing'] / N_RULER,
                'separate_heat': read_reset(separate, N_RESET), 'spin_missing': sum(miss) / N}
    need(set(held['spin_controls']) == set(SPINS), 'spin control settings')
    for name in SPINS:
        row = held['spin_controls'][name]
        need(row['issued'] == N_SPIN == sum(count(row[k]) for k in ('plus', 'minus', 'missing')), 'spin control denominator')
        controls[name] = (row['plus'] - row['minus']) / N_SPIN
    ledger = {'total_issued': TOTAL, 'primary_joint_counts': dict(zip(CELLS, joint)),
              'primary_spin_missing_by_cell': dict(zip(CELLS, miss)), 'primary_ruler': primary['ruler'],
              'spin_controls': held['spin_controls'], 'separate_reset_joint_counts': separate['joint_counts'],
              'ruler_control': ruler, 'joint_code_bits': primary['reset_joint_code']['code_length_bits'],
              'separate_code_bits': separate['code_length_bits']}
    return np.array(values), controls, ledger


def code_length(symbols, tables):
    # Each renormalization accounts for one bit, including deferred underflow bits.
    # Termination adds two. Counting renormalizations avoids constructing a bitstream.
    edges = [[0, *accumulate(table)] for table in tables]
    need(all(e[-1] == 65536 and np.all(np.diff(e) > 0) for e in edges), 'arithmetic table')
    half, quarter = 1 << 31, 1 << 30
    left, right, bits = 0, 2 * half - 1, 2
    for table, symbol in symbols:
        e, width = edges[table], right - left + 1
        left, right = left + width * e[symbol] // 65536, left + width * e[symbol + 1] // 65536 - 1
        while True:
            if right < half:
                shift = 0
            elif left >= half:
                shift = half
            elif left >= quarter and right < 3 * quarter:
                shift = quarter
            else:
                break
            left, right = 2 * (left - shift), 2 * (right - shift) + 1
            bits += 1
    return bits


def check_events(raw, held, codes):
    expected = {'primary': N, **{'control/' + k: N_SPIN for k in SPINS},
                'control/reset_separate_codes': N_RESET, 'control/ruler': N_RULER}
    seen = set()
    for line in raw.splitlines():
        key, fifth, sixth, spin, ruler = line.split(b'\t')
        key = key.decode('ascii')
        need(key in expected and key not in seen, 'unexpected or repeated cohort')
        seen.add(key)
        n = expected[key]
        for column, allowed in zip((fifth, sixth, spin, ruler), (b'EL?', b'EL?', b'+-?', b'LCH?')):
            need(len(column) == n and set(column) <= set(allowed), 'raw cohort length or alphabet')
        if key == 'primary' or key == 'control/reset_separate_codes':
            primary = key == 'primary'
            row = held['primary'] if primary else held['reset_separate_codes']
            table = bytes.maketrans(b'EL?', bytes((0, 1, 2)))
            a, b = fifth.translate(table), sixth.translate(table)
            cells = bytes(3 * i + j for i, j in zip(a, b))
            for i, cell in enumerate(CELLS):
                need(cells.count(i) == row['joint_counts'][cell], 'raw cell mismatch')
            if primary:
                for symbol, field in zip(b'+-?', ('spin_plus', 'spin_minus', 'spin_missing')):
                    grouped = np.bincount(np.frombuffer(cells, dtype='uint8')[np.frombuffer(spin, dtype='uint8') == symbol], minlength=9)
                    need(grouped.tolist() == checked_cells(row[field]), 'raw primary spin mismatch')
                bits = code_length(((0, i) for i in cells), [codes['joint_code']])
                reset = row['reset_joint_code']
            else:
                symbols = chain.from_iterable(((0, i), (1, j)) for i, j in zip(a, b))
                bits = code_length(symbols, [codes['fifth_code'], codes['sixth_code']])
                reset = row
            need(bits == reset['code_length_bits'], 'exact arithmetic-code length mismatch')
        if key in ('primary', 'control/ruler'):
            row = held['primary']['ruler'] if key == 'primary' else held['ruler_control']
            need(all(ruler.count(sym) == row[f] for sym, f in zip(b'LCH?', ('below', 'in_gate', 'above', 'missing'))), 'raw ruler mismatch')
        if key.removeprefix('control/') in SPINS:
            row = held['spin_controls'][key.removeprefix('control/')]
            need(all(spin.count(sym) == row[f] for sym, f in zip(b'+-?', ('plus', 'minus', 'missing'))), 'raw control spin mismatch')
    need(seen == set(expected), 'missing raw cohort')


def score_model(model, observed, controls):
    mean, cov = np.asarray(model['mean'], dtype=float), np.asarray(model['cov'], dtype=float)
    need(mean.shape == (13,) and cov.shape == (13, 13), 'vector dimension')
    need(np.isfinite(mean).all() and np.isfinite(cov).all() and np.allclose(cov, cov.T, rtol=1e-10, atol=1e-15), 'invalid covariance')
    sd = np.sqrt(np.diag(cov))
    need(np.isfinite(sd).all() and (sd > 0).all(), 'zero or invalid variance')
    corr = cov / np.outer(sd, sd)
    need(np.linalg.matrix_rank(corr) == 13, 'forecast correlation rank below thirteen')
    L = np.linalg.cholesky(corr)
    z = np.linalg.solve(L, (observed - mean) / sd)
    q = float(z @ z)
    threshold = float(chi2.ppf(.99, len(z)))
    cutoff = float(norm.isf(.01 / (2 * len(CONTROLS))))
    checks = {}
    need(set(model['controls']) == set(CONTROLS), 'control forecast labels')
    for key in CONTROLS:
        m, s = (model['controls'][key][k] for k in ('mean', 'sd'))
        need(math.isfinite(m) and math.isfinite(s) and s > 0, 'invalid control forecast')
        value = (controls[key] - m) / s
        checks[key] = {'observed': controls[key], 'z': value, 'in_band': abs(value) <= cutoff}
    # Isolate the raw heat conditional on counts alone, so duplicated record information is visible.
    h = np.r_[0:8, 12]
    heat_residual = np.linalg.solve(np.linalg.cholesky(corr[np.ix_(h, h)]), ((observed - mean) / sd)[h])[-1]
    return {'primary_Q': q, 'primary_threshold': threshold, 'primary_in_region': q <= threshold,
            'Q_records': float(z[:8] @ z[:8]), 'Q_spin_given_records': float(z[8:12] @ z[8:12]),
            'signed_z_heat_given_records_and_spin': float(z[12]), 'signed_z_heat_given_records': float(heat_residual),
            'control_abs_z_threshold': cutoff, 'controls': checks,
            'controls_in_bands': all(item['in_band'] for item in checks.values())}


def evaluate(forecast, held):
    need(forecast['labels'] == LABELS and set(forecast['models']) == set(MODELS), 'forecast schema')
    observed, controls, ledger = readings(held)
    scores = {k: score_model(forecast['models'][k], observed, controls) for k in MODELS}
    scale = forecast['calorimeter_scale']
    need(math.isfinite(scale['mean']) and math.isfinite(scale['sd']) and scale['sd'] > 0, 'invalid heat calibration')
    heat_checks = {}
    for k, row in (('joint', held['primary']['reset_joint_code']), ('separate', held['reset_separate_codes'])):
        bits = math.log(2) * row['code_length_bits'] / row['issued']
        predicted = scale['mean'] * bits
        residual = row['calorimeter_kBT_per_issue'] - predicted
        s = math.hypot(row['calorimeter_read_sd'], bits * scale['sd'])
        heat_checks[k] = {'conditioned_on_exact_bits': row['code_length_bits'], 'predicted_kBT_per_issue': predicted,
                          'observed_minus_predicted_kBT_per_issue': residual, 'sd': s, 'z': residual / s}
    return {'forecast_commit': held['forecast_commit'], 'issued_ledger': ledger, 'observations': dict(zip(LABELS, observed)),
            'heat_given_actual_codelength': heat_checks, 'model_scores': scores,
            'primary_survivors': [k for k in MODELS if scores[k]['primary_in_region']],
            'survivors_with_passing_controls': [k for k in MODELS if scores[k]['primary_in_region'] and scores[k]['controls_in_bands']]}


def verify_seeds(seed_bytes, commit, commitments):
    seeds = json.loads(seed_bytes)
    need(seeds['forecast_commit'] == commit, 'seed file binds a different freeze')
    for role, commitment in zip(('a', 'b'), commitments):
        seed, salt = seeds[role + '_seed'], seeds[role + '_salt']
        for value in (seed, salt, commitment):
            need(isinstance(value, str) and re.fullmatch('[0-9a-f]{64}', value), 'noncanonical seed, salt, or commitment')
        need(seeds[role + '_commitment'] == commitment == digest(bytes.fromhex(salt + seed)), 'seed commitment mismatch')
    material = '|'.join(('no-time-physics', 'LAW-0026', 'held-v2', commit, seeds['b_seed'], seeds['a_seed']))
    return digest(material.encode('ascii'))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for opt in ('forecast', 'held', 'events', 'provenance', 'codes', 'seeds', 'revealed-config'):
        p.add_argument('--' + opt, required=True, type=Path)
    for opt in ('forecast-commit', 'forecast-sha256', 'held-sha256', 'events-uncompressed-sha256',
                'config-sha256', 'a-commitment', 'b-commitment'):
        p.add_argument('--' + opt, required=True)
    a = p.parse_args()
    fb, hb, cb = (path.read_bytes() for path in (a.forecast, a.held, a.codes))
    raw = gzip.decompress(a.events.read_bytes())
    provenance = json.loads(a.provenance.read_bytes())
    need(bool(re.fullmatch('[0-9a-f]{40}', a.forecast_commit)), 'forecast commit format')
    for value in (a.forecast_sha256, a.held_sha256, a.events_uncompressed_sha256, a.config_sha256):
        need(bool(re.fullmatch('[0-9a-f]{64}', value)), 'SHA-256 commitment format')
    seed_bytes = a.seeds.read_bytes()
    material = verify_seeds(seed_bytes, a.forecast_commit, (a.a_commitment, a.b_commitment))
    expected = {**HASHES, 'config_sha256': a.config_sha256, 'counts_sha256': a.held_sha256,
                'events_uncompressed_sha256': a.events_uncompressed_sha256, 'seeds_sha256': digest(seed_bytes)}
    need(all(provenance[k] == v for k, v in expected.items()), 'held provenance versus published commitments')
    need(digest(a.revealed_config.read_bytes()) == a.config_sha256, 'opened configuration differs from commitment')
    need(digest(fb) == a.forecast_sha256 and digest(hb) == a.held_sha256 and
         digest(raw) == a.events_uncompressed_sha256 and digest(cb) == HASHES['code_tables_sha256'], 'file digest mismatch')
    held = json.loads(hb)
    need(held['forecast_commit'] == a.forecast_commit, 'held issue bound to different freeze')
    readings(held)
    check_events(raw, held, json.loads(cb))
    result = evaluate(json.loads(fb), held)
    result['canonical_seed_material_sha256'] = material
    result['verified_hashes'] = {**expected, 'forecast_sha256': a.forecast_sha256}
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
