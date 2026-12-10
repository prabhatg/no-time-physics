"""Pre-issue tests using invented data only.  Run python -m unittest -v test_score."""
import copy
import json
import unittest

import numpy as np

import score as s


def fabricated():
    # A balanced issue with missing pointers, spins and ruler reads. The calorimeter is deliberately arbitrary.
    raw = bytearray()
    table = {'joint_code': [8192] * 7 + [4096, 4096], 'fifth_code': [32768, 16384, 16384],
             'sixth_code': [32768, 16384, 16384]}

    def repeat(pattern, n):
        return (pattern * (n // len(pattern) + 1))[:n]

    def cohort(label, n):
        fifth, sixth = repeat(b'EEELLL???', n), repeat(b'EL?', n)
        spin, ruler = repeat(b'+-?+-', n), repeat(b'LLCH?', n)
        raw.extend(b'\t'.join((label.encode(), fifth, sixth, spin, ruler)) + b'\n')
        return fifth, sixth, spin, ruler

    def ruler_summary(r):
        return {'issued': len(r), 'mean_m': 2.95, 'sample_sd_m': .014,
                **{key: r.count(sym) for sym, key in zip(b'LCH?', ('below', 'in_gate', 'above', 'missing'))}}

    def primary_or_reset(key, n):
        f, t, spin, ru = cohort(key, n)
        indices = [b'EL?'.index(a) * 3 + b'EL?'.index(b) for a, b in zip(f, t)]
        joint = dict(zip(s.CELLS, np.bincount(indices, minlength=9).tolist()))
        row = {'issued': n, 'joint_counts': joint}
        if key == 'primary':
            for sym, k in zip(b'+-?', ('spin_plus', 'spin_minus', 'spin_missing')):
                row[k] = dict(zip(s.CELLS, np.bincount([i for i, a in zip(indices, spin) if a == sym], minlength=9).tolist()))
            # Each dyadic joint code length equals -log2(p), plus the two fixed terminal bits.
            bits = sum(3 if i < 7 else 4 for i in indices) + 2
            row['reset_joint_code'] = {'issued': n, 'code_length_bits': bits, 'calorimeter_read_sd': .0025,
                                       'calorimeter_kBT_per_issue': .97}
            row['ruler'] = ruler_summary(ru)
        else:
            bits = sum((1 if i // 3 == 0 else 2) + (1 if i % 3 == 0 else 2) for i in indices) + 2
            row.update({'code_length_bits': bits, 'calorimeter_read_sd': .0025, 'calorimeter_kBT_per_issue': 1.1})
        return row

    h = {'study': 'LAW-0026 v2', 'status': 'held; one issue only', 'forecast_commit': 'a' * 40,
         'total_issued': s.TOTAL, 'primary': primary_or_reset('primary', s.N), 'spin_controls': {}}
    for k in s.SPINS:
        _, _, spin, _ = cohort('control/' + k, s.N_SPIN)
        h['spin_controls'][k] = {'issued': s.N_SPIN, **{name: spin.count(sym) for sym, name in zip(b'+-?', ('plus', 'minus', 'missing'))}}
    h['reset_separate_codes'] = primary_or_reset('control/reset_separate_codes', s.N_RESET)
    h['ruler_control'] = ruler_summary(cohort('control/ruler', s.N_RULER)[3])
    return h, bytes(raw), table


class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.held, cls.events, cls.codes = fabricated()
        cls.values, cls.controls, _ = s.readings(cls.held)
        cls.model = {'mean': cls.values.tolist(), 'cov': np.eye(13).tolist(),
                     'controls': {k: {'mean': v, 'sd': .01} for k, v in cls.controls.items()}}

    def test_recount_full_issue_and_code(self):
        s.check_events(self.events, self.held, self.codes)
        corrupted = self.events.replace(b'primary\tE', b'primary\tL', 1)
        with self.assertRaisesRegex(ValueError, 'raw cell mismatch'):
            s.check_events(corrupted, self.held, self.codes)
        bad = copy.deepcopy(self.held)
        bad['primary']['reset_joint_code']['code_length_bits'] += 1
        with self.assertRaisesRegex(ValueError, 'code length mismatch'):
            s.check_events(self.events, bad, self.codes)

    def test_missing_record_and_denominator(self):
        row = copy.deepcopy(self.held)
        p = row['primary']
        calc = (p['spin_plus']['early_early'] - p['spin_minus']['early_early']) / s.N
        self.assertEqual(self.values[8], calc)
        self.assertAlmostEqual(sum(self.values[:8]) + p['joint_counts']['missing_missing'] / s.N, 1)
        p['spin_missing']['missing_missing'] -= 1
        with self.assertRaisesRegex(ValueError, 'spin accounting'):
            s.readings(row)
        row = copy.deepcopy(self.held)
        row['spin_controls']['fundamental_y']['issued'] -= 1
        with self.assertRaisesRegex(ValueError, 'control denominator'):
            s.readings(row)

    def test_nested_Q_and_discrimination(self):
        forecast = {'labels': s.LABELS, 'calorimeter_scale': {'mean': 1., 'sd': .001},
                    'models': {k: copy.deepcopy(self.model) for k in s.MODELS}}
        forecast['models']['last_record']['mean'][9] += 10
        forecast['models']['q20']['controls']['separate_heat']['mean'] += 1
        result = s.evaluate(forecast, self.held)
        self.assertIn('q0', result['survivors_with_passing_controls'])
        self.assertNotIn('last_record', result['primary_survivors'])
        self.assertIn('q20', result['primary_survivors'])
        self.assertNotIn('q20', result['survivors_with_passing_controls'])
        self.assertEqual(result['model_scores']['last_record']['Q_spin_given_records'], 100.)
        self.assertEqual(result['model_scores']['q0']['primary_Q'], 0.)
        model = copy.deepcopy(self.model)
        model['cov'][12][0] = model['cov'][0][12] = .6
        model['mean'][0] -= 1
        model['mean'][12] -= .6
        fit = s.score_model(model, self.values, self.controls)
        self.assertAlmostEqual(fit['signed_z_heat_given_records'], 0.)
        self.assertAlmostEqual(fit['primary_Q'], fit['Q_records'] + fit['Q_spin_given_records'] + fit['signed_z_heat_given_records_and_spin']**2)
        model['cov'][12][0] = model['cov'][0][12] = 1
        with self.assertRaisesRegex(ValueError, 'rank'):
            s.score_model(model, self.values, self.controls)

    def test_seed_canonicalization(self):
        seed, salt = 'bc' * 32, 'da' * 32
        commitment = s.digest(bytes.fromhex(salt + seed))
        commit = 'b' * 40
        row = {'forecast_commit': commit}
        for who in 'ab':
            row.update({who + '_seed': seed, who + '_salt': salt, who + '_commitment': commitment})
        material = s.verify_seeds(json.dumps(row).encode(), commit, [commitment] * 2)
        self.assertEqual(material, s.digest(('|'.join(('no-time-physics','LAW-0026','held-v2',commit,seed,seed))).encode()))
        row['a_seed'] = seed.upper()
        with self.assertRaisesRegex(ValueError, 'noncanonical'):
            s.verify_seeds(json.dumps(row).encode(), commit, [commitment] * 2)


if __name__ == '__main__':
    unittest.main()
