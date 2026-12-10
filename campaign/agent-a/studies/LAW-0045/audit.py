"""Post-score audit using the LAW-0044 exact traces and a bath trace identity.

Run in the study directory, with assertions on. No matrix simulator imports.
A number is the pair (a,b) for a + b sqrt(3/5). All calculations are exact
until comparing the stored decimal probabilities to the prescribed tolerance.
"""
import csv
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import sqrt
from pathlib import Path

CLEAN = 'e524f1225f8bd1db0257d361bb3658a9ac3b4c7a35c513034a5b605c664c5237'
TOL = 1e-10
ZERO = (F(0), F(0))


def scale(x, weight):
    return x[0]*weight, x[1]*weight


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def value(x):
    return float(x[0]) + float(x[1])*sqrt(3/5)


def read(name):
    with open(name, newline='') as f:
        return list(csv.DictReader(f))


def clean_traces():
    assert sha256(Path('clean44.csv').read_bytes()).hexdigest() == CLEAN
    traces = {}
    for row in read('clean44.csv'):
        key = tuple(row[k] for k in ('truth','link','policy','label','w'))
        assert key not in traces
        traces[key] = tuple((F(row[k+'_a']),F(row[k+'_b'])) for k in ('mass','recovery'))
    assert len(traces) == 132
    return traces


def branches():
    clean = clean_traces()
    for truth,link,label in product('ISD', ('real','spare'), 'ISD?'):
        p,r = clean[truth,link,'none',label,'-']
        # The original reference is hidden after the bath swap. The reduced
        # state before W is the reader-only state, with an extra I/2 spin.
        # Trace that spin out after projecting by (I +/- SWAP)/2. For socket X,
        # let M(rho)=Tr_X(rho) tensor I_X/2. The singlet map is M(rho)/4.
        # The triplet map is rho/2 + M(rho)/4. The same identities hold
        # on every label branch and commute with tracing out hidden spins.
        #
        # For linked D, X is the original fourth spin. On the symmetric
        # triple, tracing X out of the spin-2 projector gives (5/4)I_4.
        # Thus its mass on M(rho) is 5p/8, including for entangled inputs.
        # Otherwise the sector test excludes X, so resetting it leaves r.
        reset = scale(p,F(5,8)) if (truth,link)==('D','real') else r
        quarter = scale(reset,F(1,4))
        for w in ('1','0'):
            yield (truth,link,'real',label,w), clean[truth,link,'after',label,w]
            recovered = quarter if w=='1' else add(quarter,scale(r,F(1,2)))
            yield (truth,link,'bath',label,w), (scale(p,F(1,4) if w=='1' else F(3,4)),recovered)


def compare():
    expected = dict(branches())
    assert len(expected)==96
    returns = {}
    for truth,link,reference in product('ISD',('real','spare'),('real','bath')):
        cell = truth,link,reference
        total = recovery = ZERO
        for a,w in product('ISD?','10'):
            p,r = expected[cell+(a,w)]
            total = add(total,p)
            recovery = add(recovery,r)
        assert total== (F(1),F(0))
        returns[cell] = recovery
    for row in read('elementary.csv'):
        key = tuple(row[k] for k in ('truth','link','reference','label','w'))
        p,r = expected.pop(key)
        for k,x in [('mass',p),('recovery',r)]:
            assert abs(value(x)-float(row[k])) < TOL, (key,k,x,row[k])
    assert not expected
    assert returns['D','real','bath'] == (F(129,160),F(0))
    assert returns['D','real','real'] == (F(1959,2560),F(3,128))
    print('Exact audit passed all 96 branch masses and joint return weights.')
    print('Linked damaged sector recovery with a bath reference is 129/160.')
    return returns


def failed_forecasts(returns):
    worlds = {r['world']:r for r in read('worlds.csv')}
    failures = set()
    rows = read('forecast.csv')
    assert len(rows)==64
    for row in rows:
        world = worlds[row['world']]
        v = F(row['v'])
        total = ZERO
        for truth in 'ISD':
            q = F(world['y' if truth=='D' else 'x'])
            for link,weight in [('real',1-q),('spare',q)]:
                for reference,prob in [('real',v),('bath',1-v)]:
                    total = add(total,scale(returns[truth,link,reference], F(world[truth])*weight*prob))
        delta = value(total)-float(row['recovery'])
        U = F(world['D'])*(1-F(world['y']))
        # Post-score explanation of the misses, never a change to forecast.csv.
        correction = scale((F(105,2560),-F(3,128)),U*(1-v))
        assert abs(delta-value(correction)) < TOL
        if abs(delta)>TOL:
            failures.add((row['world'],row['wiring'],v))
    assert failures==set(product(('clean','flat_A','flat_B','unequal','linked_D'),
                                 ('direct','keyed'),(F(1,2),F(1,4),F(0))))
    print('Confirmed 30 frozen recovery misses in 64 rows, all on linked damage with reference noise.')


if __name__=='__main__':
    failed_forecasts(compare())
