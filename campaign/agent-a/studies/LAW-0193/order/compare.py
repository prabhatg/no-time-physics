"""Numerical diagnostics are not exact gates. Recheck magnitudes and signed decisions."""
import math,csv,sys
with open('probe.csv') as f,open(sys.argv[1]) as g:
    a,b=list(csv.reader(f)),list(csv.reader(g))
assert a[0]==b[0] and len(a)==len(b)==129
for i,j in zip(a[1:],b[1:]):
    assert i[:5]==j[:5]
    for x,y in zip(i[5:],j[5:],strict=True):
        assert math.isclose(float(x),float(y),rel_tol=3e-5,abs_tol=2e-6),(i,j)
    assert (float(i[7])<.5)==(float(j[7])<.5)
for d in ('2','4'):
    for f in ('0','1.3'):
        z=[s for s in b if s[0]==d and s[2]==f and s[4]=='same']
        print('same inverse, central <.5, d',d,'f',f,'counts',sum(float(i[7])<.5 for i in z),'of',len(z))
