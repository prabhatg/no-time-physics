"""Decisions by integer inequalities on the interval logs."""
from flint import arb as A,ctx
ctx.prec=100
Q=10**9
def label(t):
    if min(a[0] for a in t)*101>max(a[1] for a in t)*100:
        return 'pass'
    assert min(a[1] for a in t)*101<max(a[0] for a in t)*100
    return 'fail'
for line in open('result.log'):
    k,w,l,*pairs=line.split()
    d=list(zip(map(int,pairs[::2]),map(int,pairs[1::2])))
    assert all(0<a<=b for a,b in d)
    if k=='shear':
        assert d[1][0]>2*d[2][1] and len(d)==9
        print(k,w,l,'massive',label(d[-2:]),label(d[-1:]+[(Q,Q)]))
    else:
        assert len(d)==7
        r=[d[i] for i in (0,2,5)]
        def unit(p):
            x,y=p
            if 99*Q<100*x and 100*y<101*Q:return 'pass'
            assert 100*y<=99*Q or 100*x>=101*Q
            return 'fail'
        def isolation(m):
            z=(1-(A(m)/200)**2).sqrt()*A.pi()*int(l)/8
            if z>10:return 'long'
            assert z<10
            return 'short'
        print(k,w,l,*map(unit,r),label(r),isolation(150),isolation(199))
