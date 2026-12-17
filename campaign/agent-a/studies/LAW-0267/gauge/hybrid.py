from match import g,v,A,pr,base,tag,ms,show,F
from itertools import product
old=g.exact
def switch(counts):
    def patched(active):
        b,B=old(active)
        b=b[:]
        B=[r[:] for r in B]
        for key,n in zip('DUQL',counts):
            k=active.count(key)
            n=min(k,n)  # zero-duration intermediate thresholds
            if not k:continue
            c,t=g.indices(g.reps[g.groups.index(key)])
            for i in range(3):
                b[i]+=n*F(2,3)*t[i]
                for j in range(3):
                    B[i][j]+=n*t[i]*(8*c[j]+(F(4,3)*[0,2,3][i] if i==j else 0))
        return b,B
    g.exact=patched;v.exact=patched
    g.terms.cache_clear();v.coeff.cache_clear()
found=[]
for n in product(range(2),range(3),range(3),range(2)):
    switch(n)
    mu,gap,x,_=g.run(tag,ms)
    show('DUQL mu gap x',*n,mu,gap,x)
    if mu>g.low and abs(gap)<.25:
        found.append(n)
        row=pr.path(ms)
        show('accepted mu x gap lifetime',*row[:3],pr.lifetime(row))
print('found',found)
assert found==[(0,0,0,0),(1,0,0,1)]
raw=v.rhs
def stamped(active,x):
    y=raw(active,x)
    if isinstance(y[0],A):assert y[0]-y[1]<0
    return y
v.rhs=stamped
for n in product(range(2),range(3),range(3),range(2)):
    switch(n)
    mu,gap,x,_=g.run(tag,ms)
    print('enclose',n)
    if not mu:
        z=list(map(lambda y:A(str(y)),g.X))
        start=A('91.19')
        for active,t in zip(['','L','LQQ','LQQDUU'],[A(1100),A(30000),A(100000),A('2.435e18')]):
            z=v.advance(active,z,(t/start).log(),d=7)
            start=t
        print('end diff',(z[0]-z[1]).str(8))
        assert z[0]>z[1]
    else:
        D,Q,L=A(100000),A(30000),A(1100)
        limits=['%.12g'%(mu*s) for s in (.99999,1.00001)]
        y=v.calc(tag,[D,D,D,Q,Q,L],limits,d=7)
        if n in found:
            assert A(limits[0])>A(10)**A('15.5') and abs(y)<A('.25')
        else:assert abs(y)>A('.25') or A(limits[1])<A(10)**A('15.5')
