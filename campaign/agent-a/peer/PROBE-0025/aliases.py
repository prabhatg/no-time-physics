"""Agent A, uncounted support audit of the public #124 design. Python 3.9+."""
from itertools import product

# Invert the two residue systems by enumeration over the allowed range.
V = {(t % 6, t % 7, t % 5): t for t in range(26)}
R = {(r % 6, r % 11): r for r in range(26)}
assert len(V) == len(R) == 26

def labels(s, t, c, e, f):
    return t % 6, (t-c) % 7, (t-e) % 5, (s-t-f) % 11

def read(s, record):
    j, c, e, f = record
    a = V.get((j, c, e), s+1)
    r = R.get(((s-j) % 6, f), s+1)
    return a if a <= s else None, a if a+r == s else None

def scan():
    groups = {}
    checked = 0
    for s in range(26):
        for t in range(s+1):
            for c, e, f in product(range(t+1), range(t+1), range(s-t+1)):
                v, vf = read(s, labels(s, t, c, e, f))
                # Check an independent congruence derivation against the reader.
                ds = [d for d in range(-4, 5) if 0 <= t+6*d <= s
                      and (c-d) % 7 == (e+d) % 5 == 0]
                assert len(ds) <= 1
                assert v == (t+6*ds[0] if ds else None)
                assert vf == (v if ds and (f-6*ds[0]) % 11 == 0 else None)
                checked += 1
                if v is None or v == t:
                    continue
                for name, answer in [('V', v), ('VF', vf)]:
                    if answer is None or (name == 'V' and f):
                        continue  # V ignores F, so count each such case just once.
                    for kind in (['independent','common'] if c == e else ['independent']):
                        key = (name,kind)
                        groups.setdefault(key,[]).append(
                            (c,e,f,c+e+f,max(c,e)+f,ds[0]))
    print('Tuples checked including F:',checked)
    print('Reader / channel / wrong tuples / minima C E F total registers affected requests / d')
    for (reader,kind),rows in groups.items():
        columns = list(zip(*rows))
        print(reader,kind,len(rows),*[min(col) for col in columns[:5]],sorted(set(columns[5])))
        if reader == 'VF':
            assert all(f > 0 for c,e,f,*rest in rows)
    assert len(groups)==4

def motor(s, off):
    # A is untouched. B executes an optional initially detached block.
    assert 0 <= off <= s <= 25 and off % 6 == 0
    t = energy = waste = 0
    for i in range(s):
        if i == off:
            assert energy == 0 and t % 6 == 0
        tooth = (t+1) % 6
        trial = 0 if i < off else (2 * min(tooth,6-tooth))**2
        cost = trial-energy
        if cost <= 11:
            t += 1
            energy = trial
            waste += 11-cost
        else:
            waste += 11
    assert waste+energy == 11*s
    return t,25-s,waste

def pair(s, off, other_off, misses, wanted):
    t,fuel,waste = motor(s,off)
    u,other_fuel,other_waste = motor(s,other_off)
    c,e,f = misses
    assert max(c,e) <= t and f <= s-t
    record, clean = labels(s,t,*misses), labels(s,u,0,0,0)
    assert (fuel,waste,record[:3]) == (other_fuel,other_waste,clean[:3])
    assert u != t and read(s,record) == (u,wanted) and read(s,clean) == (u,u)
    if wanted is not None:
        assert record == clean
    print(s,(off,other_off),(t,u),misses,(fuel,waste),record,clean,read(s,record))

if __name__=='__main__':
    scan()
    print('Spent / detached prefixes / true counts / losses / fuel,waste / faulty labels / clean labels / V,VF')
    pair(25,6,24,(3,2,0),None)
    pair(12,6,0,(6,6,0),None)
    pair(19,6,18,(2,3,1),19)
    pair(12,6,0,(6,6,5),1)
    print('Additional VF pairs attaining separate C, E and common-law F minima')
    pair(13,6,12,(1,4,6),13)
    pair(12,6,0,(6,1,5),1)
    pair(23,18,0,(18,18,4),1)
