"""Independent audit. Uses only the registered cases, ray records and material outputs."""
import csv
from fractions import Fraction as F
from itertools import permutations, product
from math import floor, isqrt, prod


def table(name, keys):
    out = {}
    with open(name + '.csv', newline='') as f:
        for r in csv.DictReader(f):
            key = tuple(F(r[k]) if k in ('id', 'offset') else r[k] for k in keys.split())
            assert key not in out, (name, key)
            out[key] = r
    return out


def dot(x, y):
    return x[0]*y[0] - x[1]*y[1] - x[2]*y[2]


def frame(g):
    a, b = (F(11,3), F(4)) if g == 'large' else (F(17,11), F(15,8))
    def leg(d, i, j):
        h = (d - 1/d)/2
        return (d-h, i*h, j*h)
    return dict(O=leg(F(1),0,0), P=leg(a,1,0), M=leg(a,-1,0),
                B=leg(b,1,0) if g == 'line' else leg(b,0,1))


def ray(u, v):
    # For an emitted null impulse p, p.u=1, p.v=1/D and p is parallel to D v - u.
    assert dot(u,u) == dot(v,v) == 1
    m = dot(u,v)
    q = m*m-1
    h = F(isqrt(q.numerator), isqrt(q.denominator))
    assert h*h == q and h > 0
    d = m+h
    p = tuple((d*b-a)/(d*m-1) for a,b in zip(u,v))
    other = tuple(2*a-w for a,w in zip(u,p))
    final = tuple(b+w for b,w in zip(v,p))
    assert p[0] > 0 and other[0] > 0 and dot(p,p) == dot(other,other) == 0
    assert dot(p,u) == 1 and dot(p,v) == 1/d and dot(final,final) == 1+2/d
    return d


def coupling(d):
    # Probability amplitudes reconstructed from first-capture energy in rest units.
    a = 4*d*d
    t, r = (a-1)/(a+1), 4*d/(a+1)
    assert t*t+r*r == 1
    return t,r


cases = table('cases','case')
pulses = table('pulses','case source target id')
counts = table('counts','case source target id offset')
material = table('material','case')
assert len(cases) == 12 and cases.keys() == material.keys()
assert len(pulses) == 48*len(cases) and len(counts) == 3*len(pulses)
assert coupling(F(1)) == (F(3,5),F(4,5))
big = frame('large')
for (c,), spec in cases.items():
    f = frame(spec['geometry'])
    r = {i:F(3,4) if i in 'PM' and spec['dials']=='slow' else F(1) for i in f}
    d = {(i,j):ray(f[i],f[j]) for i,j in permutations(f,2)}
    for (i,j), k in d.items():
        assert k == d[j,i]
        slope = k*r[j]/r[i]
        mode = spec['register']
        out = {'substitute':ray(big[i],big[j]), 'square':k*k}.get(mode,slope)
        for n, emit in enumerate((7,4099,8209,16391),1):
            key = (c,i,j,n)
            first, sent = emit*slope, emit*out
            assert first <= sent <= 4000000
            missing = mode == 'omit' and (i,j,n)==('P','B',2)
            a = pulses[key]
            assert (F(a['emit']),F(a['first']),F(a['energy'])) == (emit,first,1/k), key
            assert a['reported'] == 'NA' if missing else F(a['reported']) == sent, key
            for off in (F(0),F(1,5),F(4,5)):
                b = counts[key+(off,)]
                assert (int(b['emit']),int(b['first'])) == (emit,floor(first+off)), key
                report = 'NA' if missing else str(floor(sent+off))
                assert b['reported'] == report, (key,off)

    for order, stamps in [('PMO',(11,211,5003)),('OMP',(13,307,7001))]:
        arrivals = [e*d[i,'B']/r[i] for i,e in zip(order,stamps)]
        assert arrivals[0] < arrivals[1] < arrivals[2]
    # Each of two identical excitations enters a fresh vacuum output or survives.
    # Enumerate both output labels to recover the full number-state distribution.
    live, exported = F(1), []
    for i in 'OMP':
        t, loss = coupling(d[i,'B'])
        exported.append(live*loss**2)
        live *= t**2
    assert sum(exported)+live == 1
    weights = exported + [live]
    pop = [F(0)]*3
    for i,j in product(range(4),repeat=2):
        pop[(i==3)+(j==3)] += weights[i]*weights[j]
    assert sum(pop) == 1 and pop[1]+2*pop[2] == 2*live
    overlap = {'linear':1,'tag':F(3,5),'phase':-1}[spec['oscillator']]
    v = prod(coupling(d[i,'B'])[0]**2 * overlap for i in 'PMO')
    expected = [live,sum(exported),v,pop[2],*pop]
    fields = 'survival export visibility double p0 p1 p2'.split()
    assert [F(material[c,][key]) for key in fields] == expected, c
print('Independent audit passed for 576 rays, 1728 displayed records and 12 material distributions.')

# Independently certify the difference bands, including all intermediate endpoints.
for key, r in pulses.items():
    c,i,j,n=key
    if n==1:continue
    first=pulses[c,i,j,F(1)]
    for field in ['first','reported']:
        if r[field]=='NA':continue
        true=F(r[field])/F(r['emit'])
        for off in (F(0),F(1,5),F(4,5)):
            dx=int(r['emit'])-int(first['emit'])
            dy=int(counts[key+(off,)][field])-int(counts[c,i,j,F(1),off][field])
            assert abs(dx*true-dy)<1
print('Integer difference bounds enclose all available slopes.')
