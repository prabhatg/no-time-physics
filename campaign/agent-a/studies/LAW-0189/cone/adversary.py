"""Finite positive spectra agreeing on all requested lags in the periodic spatial box."""
from collections import Counter
from itertools import product
import mpmath as mp
mp.mp.dps=110
def modes(L):
    b=[(2+mp.cospi(mp.mpf(2)*j/L))/3 for j in range(L)]
    def pole(k):
        B=mp.fprod(b[j] for j in k)
        E=mp.acosh(mp.mpf(151)/(50*B)-2)
        return E,2/(B*mp.sinh(E))
    def key(k):return tuple(sorted(min(j%L,-j%L) for j in k))
    def data(P):
        counts=Counter(tuple(sorted([key(k),key([p-i for p,i in zip(P,k)])])) for k in product(range(L),repeat=3))
        rows=[]
        for (a,c),n in counts.items():
            E,Z=pole(a);H,Q=pole(c)
            rows.append((mp.exp(-E-H),Z*Q*n/L**3))
        M=12+mp.fsum(1-mp.cospi(mp.mpf(2)*j/L) for j in P)
        assert M>mp.mpf('10.139')
        return rows,mp.exp(-M)
    return data
def run(rows,y,t):
    mu=[mp.fsum(z*x**a for x,z in rows) for a in range(2*t+2)]
    G=mp.matrix(t+1,t+1)
    for i,j in product(range(t+1),repeat=2):
        G[i,j]=mu[i+j]
    f=mp.matrix([y**a for a in range(t+1)])
    c=mp.lu_solve(G,f)
    eps=1/(2*mp.sqrt((t+1)*(1+mp.fdot(c,c))))
    modified=[(x,z,1-eps*mp.polyval(list(c)[::-1],x))for x,z in rows]
    assert min(factor for x,z,factor in modified)>=mp.mpf('.5') and eps>0
    assert min(x for x,z in rows)>y
    dif=[mp.fsum(z*factor*x**a for x,z,factor in modified)+eps*y**a-mu[a] for a in range(t+2)]
    assert max(map(abs,dif[:-1]))<mp.mpf('1e-65') and abs(dif[-1])>mp.mpf('1e-65')
    def weight(x,z):return z*(1-x*x)/(1-2*x*mp.cos(mp.mpf('.4'))+x*x)
    assert all(weight(x,z)>0 for x,z in rows)
    print(t,len(rows),*(mp.nstr(x,8) for x in (eps/mu[0],min(v for _,_,v in modified),dif[-1]/mu[t+1])))
print('L P jmax orbits heavy_fraction smallest_multiplier relative_next_change')
for L in (8,16):
    data=modes(L)
    for P in [(0,0,0),(1,0,0),(1,1,0),(2,0,0)]:
        rows,y=data(P)
        for t in (4,8):
            print(L,''.join(map(str,P)),end=' ')
            run(rows,y,t)
print('All matched lags within 1e-65 absolute error, all witnesses changed next lag.')
