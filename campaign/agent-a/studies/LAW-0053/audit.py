import csv,itertools
with open('observations.csv') as f,open('scores.csv') as g:
    seen=set()
    for r,s in zip(csv.DictReader(f),csv.DictReader(g),strict=True):
        key=tuple(r[t] for t in 'mode j b u0 v0 z0 missing'.split())
        assert key not in seen
        seen.add(key)
        j=int(r['A'])-240000
        assert j==int(r['j'])==int(r['B'])-240200==int(r['C'])-240000
        # check true balance against drive work, and all meter readings
        assert int(r['work'])+sum(int(r[k]) for k in 'UVZ')==746000
        for k in 'uvz':
            if not r[k]:
                assert k=='z' and r['missing']=='1'
                continue
            assert int(r[k])-int(r[k.upper()])==int(r['b'])+int(r[k+'0'])
        for n,name in enumerate(['one','two','three'],1):
            if n==3 and not r['z']:
                assert s[name]=='lost'
                continue
            observed=sum(int(r[k]) for k in 'uvz'[:n])
            assert (s[name]=='pass')==(abs(observed+3*j-8000*n-2000)<=6*n)
assert len(seen)==1200
print('1200 unique tuples, work, offsets and independent feasibility audit passed')
