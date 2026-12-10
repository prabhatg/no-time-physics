"""Independent decimal trim table and integer checks of the observed records."""
import csv
from collections import Counter, defaultdict
from decimal import Decimal as Dec, localcontext
from itertools import product
from math import pi, sin

if not __debug__:
    raise RuntimeError('Run with assertions enabled.')


def trim_table():
    # Reduce every orientation to the first quadrant, then sum the Taylor series.
    # The 72-digit calculation is a numerical stability check, not an interval proof.
    with localcontext() as ctx:
        ctx.prec = 72
        half_pi = Dec('1.570796326794896619231321691639751442098584699687552910487472296153908203')
        quadrant = []
        margin = Dec(1)
        for mark in range(601):
            x = half_pi * mark / 600
            term = total = x
            for n in range(1, 42):
                term *= -x*x / (2*n*(2*n+1))
                total += term
            y = 24*total
            quadrant.append(round(y))
            margin = min(margin, Dec('0.5') - abs(y - round(y)))
        table = [quadrant[min(i % 1200, 1200 - i % 1200)] * (1 if i < 1200 else -1)
                 for i in range(2400)]
        assert margin > Dec('1e-9') and max(table) == -min(table) == 24
        # Also test signed, unwrapped inputs covering every reachable gap.
        for k in range(-12200, 12201):
            assert table[k % 2400] == round(24*sin(2*pi*k/2400)), k
        print('2400 decimal trims verified. Minimum distance to half-integer %.9g.' % margin)
        return table


def read(name):
    with open(name+'.csv', newline='') as f:
        rows = list(csv.DictReader(f))
    data = {r.pop('id'): r for r in rows}
    assert '' not in data and len(data) == len(rows) == 2016
    return data


def audit():
    trim = trim_table()
    cases, raw, truth, results = map(read, ['cases', 'records', 'truth', 'results'])
    assert cases.keys() == raw.keys() == truth.keys() == results.keys()
    laws = dict(follow='F', share='S', drag='D', mask='M')
    settings = set(product(range(-72, 73, 24), (0, 50, 100), ((0, 0, 0), (1, 2, 3)),
                           [(*v, v[0]*v[1]*v[2]//36, 0) for v in product((-6, 6), repeat=3)]
                           + [(0, 0, 0, 0, lost) for lost in range(4)]))
    groups = defaultdict(dict)
    tally = Counter()
    for key, case in cases.items():
        d, m, ta, tb, tc, a, b, c, e, lost = (int(case[k]) for k in
            'd linked ta tb tc ea eb ec el lost'.split())
        group = d, m, (ta, tb, tc), (a, b, c, e, lost)
        code = laws[case['law']]
        assert group in settings and code not in groups[group]
        t = {k: int(v) for k,v in truth[key].items()}
        out = results[key]
        # Build the relative trajectory without evolving the individual drive states.
        gap = 200
        trims = []
        for _ in range(m):
            j = trim[gap % 2400]
            trims.append(j)
            gap += d - 2*j
        J = sum(trims)
        assert 2*J == 200 + d*m - gap == t['K']
        assert (J == 0 if m == 0 else abs(J) > 24)
        # Any ordering of independent additions at C leaves its terminal sum unchanged.
        assert sum(reversed(trims)) == J
        pa = 2400*(100+ta)
        pb = (2400+d)*(100+tb)+200
        pc = 2400*(100+tc)
        A, B, C = (t[k] for k in 'ABC')
        assert B-A == gap + (100+tb-m)*(2400+d) - (100+ta-m)*2400
        assert A-pa == (0 if code == 'F' else J)
        assert C-pc == (J if code in 'DM' else 0)
        assert t['work'] == A+B+C-200
        assert t['work']+t['heat'] == 2600*(300+ta+tb+tc)
        assert t['load'] == (100*m + (3*J if code == 'M' else 0))
        assert 0 <= t['load'] <= 172*m and t['load'] + t['reserve'] == 20000
        assert (t['switch'], t['reset']) == (2, 3)
        assert t['total'] == sum(t[k] for k in ('work','heat','load','reserve','switch','reset'))
        assert t['total'] == 2600*(300+ta+tb+tc) + 20005
        D = 2*J+a-b
        R = (J if code == 'S' else 0)+a-c
        L = dict(F=2*J, S=0, D=-J, M=2*J)[code]+e
        obs = dict(D=str(D), R='' if lost & 1 else str(R), L='' if lost & 2 else str(L))
        assert obs == raw[key], key
        assert all(out[k] == v for k,v in {**obs, **truth[key]}.items())
        assert D%2 == 0
        points = dict(rF=0, rS=D//2, rD=0, lF=D, lS=0, lD=-D//2)
        assert all(int(out[k]) == v for k,v in points.items())
        # Compute surviving hypotheses by exclusion with the shared A error.
        by_r = {s for s in 'FSD' if abs(R-points['r'+s]) <= 12}
        by_l = {s for s,limit in zip('FSD',(18,6,12)) if abs(L-points['l'+s]) <= limit}
        if lost & 1:
            by_r.clear()
        if lost & 2:
            by_l.clear()
        both = by_r & by_l if not lost else by_r | by_l
        for name, fits in [('fitR',by_r), ('fitL',by_l), ('fit',both)]:
            assert out[name] == ''.join(s for s in 'FSD' if s in fits), (key, name)
        if lost == 3:
            assert not both
            status = 'absent'
        else:
            assert ('F' if code == 'M' else code) in both
            if len(both)>1:
                status = 'ambiguous'
            else:
                status = 'correct' if code in both else 'false'
                assert (status == 'false') == (code == 'M')
        tally[lost, status] += 1
        groups[group][code] = (A, B, C, obs, J)
        if d == 24 and ta == tb == tc == 0:
            assert J == 12*m and B-A-200 == (100-m)*24
            assert (B-A-200)%2400 == (1200 if m == 50 else 0)
    assert set(groups) == settings
    for g in groups.values():
        assert set(g) == set('FSDM')
        assert len({(b-a, o['D'], j) for a,b,c,o,j in g.values()}) == 1
        *f, obs, J = g['F']
        *mask, spoofed, _ = g['M']
        assert spoofed == obs and [x+J for x in f] == mask
        assert g['D'][:3] == g['M'][:3]
        assert g['D'][3]['R'] == g['F'][3]['R']
    assert tally == Counter({(0,'correct'):756, (0,'false'):252, (0,'ambiguous'):504,
                             (1,'correct'):84, (1,'false'):28, (1,'ambiguous'):56,
                             (2,'correct'):28, (2,'ambiguous'):140, (3,'absent'):168})
    # Sharp boundary for a third reading alone, with the same true half-trim.
    assert (48+6-6, 6-(-6)) == (48-6+6, 24-6-6) == (48, 12)
    print('2016 ledgers and 504 matched groups verified. Half-turn at 50, whole-turn at 100 isolated feeds.')
    print('868 correct unique, 280 false unique, 700 ambiguous, 168 absent. All false unique results came from mask.')


if __name__ == '__main__':
    audit()
