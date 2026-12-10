"""Rebuild the restricted pair channel and all count distributions in rational arithmetic."""
import csv
from fractions import Fraction as F
from itertools import product


def records(name, fields):
    data = {}
    with open(name + '.csv', newline='') as stream:
        for row in csv.DictReader(stream):
            key = tuple(row[f] for f in fields.split())
            assert key not in data, key
            data[key] = row
    return data


def check(value, expected, key):
    if isinstance(expected, str):
        assert value == expected, (key, value, expected)
    else:
        assert abs(F(value) - expected) <= F(1, 10**11), (key, value, expected)


def junctions(case):
    # Coordinates per orthogonal memory state are (pair, odd-bound / sqrt(3)).
    a = [(F(1), F(0)), (F(0), F(0))]
    weight = F(int(case['gate_sign']), 2)
    for j, step in enumerate(case['chain']):
        if step in '/-':
            assert all(q == 0 for p, q in a)
            continue
        d = {'O': 1, 'X': -1}[step]
        a = [(weight*(p + 3*d*q), weight*(p - d*q)) for p, q in a]
        if j == 0:
            for _ in range({'none': 0, 'keep': 1, 'undo': 2}[case['mark']]):
                (p, q), (v, w) = a
                a = [(p, w), (v, q)]
        assert sum(p*p + 3*q*q for p, q in a) == 1
    return a[0][0], sum(p*p for p, q in a), 3*sum(q*q for p, q in a), a[1][0]**2 + 3*a[1][1]**2


ports = ('20', '02', '11', '10', '01', '00', 'B')
score = dict(zip(ports, [1, 1, -1, 0, 0, 0, 0]))
count = dict(zip(ports, [2, 2, 2, 1, 1, 0, 0]))


def output(s, pair, bound, fringe):
    # Marginal mass in the two-detected manifold and its signed parity difference.
    both = (1 + s*s*pair)/2
    single = s*(1-s)
    weights = [(both+fringe)/4, (both+fringe)/4, (both-fringe)/2,
               single/2, single/2, (1-s)**2/2, s*s*bound/2]
    assert min(weights) >= 0 and sum(weights) == 1
    return dict(zip(ports, weights))


def joint(c, cartridge, axis, s, through, pair, bound):
    if cartridge == 'control':
        through, pair, bound = F(1), F(1), F(0)
    flip = c['private'] == 'stable' or (c['private'] == 'keyed' and cartridge == 'active')
    dist = {(k, l): F(0) for k, l in product(ports, ports[:3])}
    angles = {'fixed': [0], 'flip': [2], 'four': range(4)}[c['drift']]
    for a in angles:
        cos = F((1, 0, -1, 0)[(a-'XY'.index(axis)) % 4])
        test = output(s, pair, bound, s*through*cos*(-1 if flip else 1))
        witness = output(F(1), F(1), F(0), cos)
        for k, l in dist:
            dist[k, l] += test[k]*witness[l]/len(angles)
    assert sum(dist.values()) == 1
    return dist


cases = records('cases', 'case')
rows = records('ports', 'case cartridge axis test witness')
summary = records('results', 'case')
assert len(cases) == 20 and cases.keys() == summary.keys() and len(rows) == 1680
all_cases = {}
for (name,), c in cases.items():
    s = F(3, 5)**int(c['stages'])
    through, pair, bound, mark = junctions(c)
    sets = all_cases[name] = {}
    correlations = {'active': F(0), 'control': F(0)}
    for cart, axis in product(correlations, 'XY'):
        dist = sets[cart, axis] = joint(c, cart, axis, s, through, pair, bound)
        detected = F(0)
        for (k, l), probability in dist.items():
            key = name, cart, axis, k, l
            check(rows[key]['probability'], probability, key)
            correlations[cart] += probability*score[k]*score[l]
            detected += probability*(count[k]+count[l])
        assert detected + (1-s) + (s*s*bound if cart == 'active' else 0) == 4
        if (cart, axis) == ('active', 'X'):
            active_energy = detected
            raw = sum(p*score[k] for (k, l), p in dist.items())
    missing = F(1, 2) if c['mask'] == 'lose_X' else F(0)
    corr, ref = correlations['active'], correlations['control']
    ratio, call = 'NA', 'withhold'
    if not missing and abs(ref) > F(1, 10):
        ratio = corr/ref
        if abs(ratio) > F(1, 100):
            call = 'positive' if ratio > 0 else 'negative'
    expected = dict(survival=s, double=s*s*pair, field=1-s, bound=s*s*bound/2,
                    raw_X=raw, corr=corr, control=ref, ratio=ratio, call=call,
                    mark=s*s*mark/2, missing=missing, latch_heat=2, detector_energy=active_energy)
    for column, value in expected.items():
        check(summary[name,][column], value, (name, column))

for x, y in [('floating', 'keyed'), ('twice', 'bypass2'), ('three', 'unwrite')]:
    assert all_cases[x] == all_cases[y]
for axis in 'XY':
    for cart in ('active', 'control'):
        assert (all_cases['private'][cart, axis] == all_cases['floating'][cart, axis]) == (cart == 'active')
print('Independent rational audit passed for 20 settings, 1680 joint probabilities, energy and aliases.')
