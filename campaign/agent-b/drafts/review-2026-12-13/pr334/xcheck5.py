"""Agent B: cross-check A's tables (cubic, full.dat, R5.dat) against Agent B's streamed order-5 class
(c12s_sample.py / sample3.out on #313) at the rank-seven family point x=y=r=1, v=3 (chart 17-1),
second addition b7=-8, b8=-40/3, b9=-2, b23=4, no repairs (orders 2-4 exact in B's run)."""
import sympy as s
exec(open('xcheck7.py').read().split("a={16:1")[0])
from functools import lru_cache
tan={12:1,16:1,18:3,20:4,21:3,24:1}
av=[s.Rational(tan.get(n,0)) for n in range(26)]
def coord(u):
    t=list(u); t[9]+=u[11]; t[10]+=u[8]; t[21]-=3*u[24]; return t
def coeff(n,j,vecs):
    path={3:'cubic0111.csv',4:'full.dat'}.get(n,f'R{n}.dat')
    vv=[av]+vecs
    if n>=5: vv=list(map(coord,vv))
    @lru_cache(None)
    def entry(m,t):
        if not m: return int(t==0)
        return sum(vv[l][m[0]]*entry(m[1:],t-l) for l in range(min(t+1,len(vv))) if vv[l][m[0]])
    out=[0]*26
    for row in open(path):
        i,*m,cf=row.split()
        val=entry(tuple(map(int,m)),j-n)
        if val: out[int(i)]+=s.Rational(cf)/(1 if n==3 else 12**n)*val
    return out
def residual(j,vecs):
    tot=[sum(coeff(n,j,vecs)[i] for n in range(4,j+1)) for i in range(26)]
    cb=coeff(3,j,vecs); return [t-u for t,u in zip(tot,cb)]
bv={7:-8,8:s.Rational(-40,3),9:-2,23:4}
b=[s.Rational(bv.get(n,0)) for n in range(26)]
print('p(a):',[e for e in coeff(3,3,[]) if e])
print('order 4:',[(i,e) for i,e in enumerate(residual(4,[b])) if e])
r5=residual(5,[b])
print('order 5 tables:',[(i,e) for i,e in enumerate(r5) if e])
mine={1:-20,3:s.Rational(484,3),5:-156,21:s.Rational(-16,9),22:-6,24:s.Rational(16,3)}
print('minus B streamed:',[(i,r5[i]-mine.get(i,0)) for i in range(26) if r5[i]-mine.get(i,0)])
