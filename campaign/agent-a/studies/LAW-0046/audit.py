"""Independent exact check of the issued pair distribution.

Work in Q(sqrt(3/5)), using the archived LAW-0044 spin traces and the
one-spin bath identity. No predictor, matrix evaluator or fit is called.
"""
import csv
from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import sqrt
from pathlib import Path

CLEAN = 'e524f1225f8bd1db0257d361bb3658a9ac3b4c7a35c513034a5b605c664c5237'
TOL = 1e-10
ADMIT = F(5, 16)
RAD = F(3, 5)
WORLDS = {'independent': (0, 0), 'source': (1, 0), 'bank': (0, 1),
          'tag': (1, 0), 'mixed': (F(1, 4), F(1, 2))}


@dataclass(frozen=True)
class Q:
    """a + b sqrt(3/5)."""
    a: F = F(0)
    b: F = F(0)

    def __add__(self, y):
        return Q(self.a + y.a, self.b + y.b)

    def __sub__(self, y):
        return Q(self.a - y.a, self.b - y.b)

    def __mul__(self, y):
        if isinstance(y, Q):
            return Q(self.a*y.a + RAD*self.b*y.b, self.a*y.b + self.b*y.a)
        return Q(self.a*y, self.b*y)

    def nonnegative(self):
        if self.a >= 0:
            return self.b >= 0 or self.a**2 >= RAD*self.b**2
        return self.b > 0 and self.a**2 <= RAD*self.b**2

    def __float__(self):
        return float(self.a) + float(self.b)*sqrt(RAD)


ZERO = Q()
ONE = Q(F(1))


def rows(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))


def signed(code):
    return {'D10': 54, 'D11': 54, 'D00': -10, 'D01': -10}.get(code, 0)


def restored(code):
    return int(code.endswith('1'))


def issued():
    assert sha256(Path('clean44.csv').read_bytes()).hexdigest() == CLEAN
    trace = {}
    for row in rows('clean44.csv'):
        if (row['truth'], row['link']) == ('D', 'real'):
            key = row['policy'], row['label'], row['w']
            trace[key] = tuple(Q(F(row[k+'_a']), F(row[k+'_b'])) for k in ('mass', 'recovery'))
    clean, bath = ({'X': Q(1-ADMIT)} for _ in range(2))
    for label in 'ISD?':
        p, r = trace['none', label, '-']
        # Trace out the independent mixed partner after W. The singlet
        # branch gives M(rho)/4 and the other gives M(rho)/4 + rho/2,
        # where M replaces the original fourth spin by I/2. On a
        # symmetric triple the restored sector weight after M is 5p/8.
        for w in '10':
            branches = (trace['after', label, w],
                        (p*F(1 if w == '1' else 3, 4), p*F(5, 32) + r*F(w == '0', 2)))
            for table, (mass, ret) in zip((clean, bath), branches):
                table[label+w+'1'] = ret*ADMIT
                table[label+w+'0'] = (mass-ret)*ADMIT
    for table, sign, recovery in ((clean, -1, Q(F(1959, 2560), F(3, 128))),
                                  (bath, 1, Q(F(129, 160)))):
        assert sum(table.values(), ZERO) == ONE and all(x.nonnegative() for x in table.values())
        assert all(x == ZERO for code, x in table.items() if code[0] in 'IS')
        assert sum((x*signed(k) for k, x in table.items()), ZERO) == Q(ADMIT*sign*F(9, 20))
        assert sum((x*restored(k) for k, x in table.items()), ZERO) == recovery*ADMIT
    return clean, bath


def contrast_moments(clean, bath):
    # For each bit value, compute the first and second moments of X.
    moments = {'control': [(ONE, ONE), (Q(F(1, 4)), Q(F(1, 4)))]}
    for metric, read in [('score', signed), ('return', restored)]:
        moments[metric] = [tuple(sum((p*(read(k)/ADMIT)**i for k, p in t.items()), ZERO)
                                 for i in (1, 2)) for t in (clean, bath)]
    for metric, ((m0, u0), (m1, u1)) in moments.items():
        m, d = (m0+m1)*F(1, 2), (m0-m1)*F(1, 2)
        u, e = (u0+u1)*F(1, 2), (u0-u1)*F(1, 2)
        for world, (src, bank) in WORLDS.items():
            # U = L(R0-R1). Sharing one switch adds e^2 to one E[L^2 Ri^2]
            # and m d e to E[L^2 R0 R1]. Which Ri shares it fixes the sign.
            mean = d*d*(src-bank)
            second = u*(u-m*m)*2 + (e*e-m*d*e*2)*(src+bank)
            yield (world, metric), (mean, second-mean*mean)


def auxiliary(clean, bath):
    expected = {(stage, str(bit), k): p for stage in ('source', 'bank')
                for bit, law in enumerate((clean, bath)) for k, p in law.items() if k != 'X'}
    for row in rows('local.csv'):
        key = row['stage'], row['replace'], row['code']
        assert abs(float(expected.pop(key))-float(row['issued'])) <= TOL
        assert abs(float(row['control'])-(1 if key[1] == '0' else .25)) <= TOL
    assert not expected
    controls = {}
    blocks = {}
    for trial, first, second in [('control', {'0': ZERO, '1': ONE},
                                  {'0': Q(F(3, 4)), '1': Q(F(1, 4))}),
                                 ('body', clean, bath)]:
        codes = [k for k in first if (first[k]+second[k]) != ZERO]
        m = {k: (first[k]+second[k])*F(1, 2) for k in codes}
        d = {k: (first[k]-second[k])*F(1, 2) for k in codes}
        for world, (src, bank) in WORLDS.items():
            for l, i in product(codes, repeat=2):
                if trial == 'control':
                    for group, weight in [('source', src), ('bank', bank)]:
                        controls[world, 'straight', group, l, i] = m[l]*m[i]+d[l]*d[i]*(src+bank)
                        controls[world, 'crossed', group, l, i] = m[l]*m[i]+d[l]*d[i]*weight
                # Expand each local probability as m + sign*d. In the
                # crossed block only L0,R0 or L0,R1 can share a switch.
                for j in codes:
                    blocks[world, trial, l, i, j] = ((m[l]*m[i]+d[l]*d[i]*src)*m[j]
                                                       + d[l]*m[i]*d[j]*bank)
    for path, fields, mass, table in [
        ('controls.csv', 'world route group left right', 'mass', controls),
        ('blocks.csv', 'world trial L0 R0 R1', 'prob', blocks)]:
        for row in rows(path):
            key = tuple(row[k] for k in fields.split())
            assert abs(float(table.pop(key))-float(row[mass])) <= TOL, key
        assert not table
    print('All local outcomes, control pairs and crossed block probabilities agree.')


def audit():
    clean, bath = issued()
    auxiliary(clean, bath)
    marginal = {k: (clean[k]+bath[k])*F(1, 2) for k in clean}
    seen = {}
    for row in rows('pairs.csv'):
        key = tuple(row[k] for k in ('world', 'route', 'group', 'left', 'right'))
        assert key not in seen, key
        seen[key] = float(row['mass'])
    count = 0
    settings = 0
    for world, route, group in product(WORLDS, ('straight', 'crossed'), ('source', 'bank')):
        src, bank = WORLDS[world]
        shared = src+bank if route == 'straight' else {'source': src, 'bank': bank}[group]
        tab = {}
        for l, r in product(clean, repeat=2):
            # Mix over equal switches and independent switches after regrouping.
            common = (clean[l]*clean[r] + bath[l]*bath[r])*F(1, 2)
            x = common*shared + marginal[l]*marginal[r]*(1-shared)
            tab[l, r] = x
            key = world, route, group, l, r
            if x != ZERO:
                assert key in seen, key
                count += 1
            got = seen.pop(key, 0.)
            assert x.nonnegative() and abs(float(x)-got) <= TOL, (key, x, got)
        assert sum(tab.values(), ZERO) == ONE
        for k in clean:
            assert sum((tab[k, j] for j in clean), ZERO) == marginal[k]
            assert sum((tab[j, k] for j in clean), ZERO) == marginal[k]
        pair = sum((x for (l, r), x in tab.items() if 'X' not in (l, r)), ZERO)
        assert pair == Q(ADMIT**2)
        cross = sum((x*signed(l)*signed(r) for (l, r), x in tab.items()), ZERO)
        assert cross == Q(ADMIT**2 * shared * F(81, 400))
        joint = sum((x*restored(l)*restored(r) for (l, r), x in tab.items()), ZERO)
        a, b = Q(F(1959, 2560), F(3, 128)), Q(F(129, 160))
        expected = ((a+b)*(a+b) + (a-b)*(a-b)*shared)*F(1, 4)
        assert joint == expected*ADMIT**2
        settings += 1
    assert not seen and settings == 20
    print('Exact audit passed', settings, 'pair distributions and', count, 'positive issued masses.')
    print('Both marginals, rejection, score covariance and joint recovery agree.')
    moments = dict(contrast_moments(clean, bath))
    assert len(moments) == 15
    for row in rows('contrasts.csv'):
        key = row['world'], row['metric']
        mean, variance = moments.pop(key)
        assert abs(float(row['expected'])-float(mean)) <= TOL, (key, row['expected'], mean)
        assert abs(float(row['variance'])-float(variance)) <= TOL, (key, row['variance'], variance)
    assert not moments
    print('Exact shared-left calculation verified all 15 contrast means and variances.')


if __name__ == '__main__':
    audit()
