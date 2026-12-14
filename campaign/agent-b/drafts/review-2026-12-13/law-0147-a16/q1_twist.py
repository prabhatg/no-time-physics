"""Agent B check (LAW-0147 handoff): massless charged counts of the bundle deformed by t*a16 at f=(0,1,1,1).
Uses Agent A's resolution, Cech contraction and cup product (ambient.py, obstruction.py, unchanged);
the twisted transfer, the d_t^2 checks and the rank count below are Agent B's.
Characters: 0 = L, 1 = Qc, 2 = Q (cup.py convention)."""
import sys, random
from fractions import Fraction as Fr
from obstruction import *
f=tuple(int(c) for c in (sys.argv[1] if len(sys.argv)>1 else '0111'))
idx=[int(i) for i in (sys.argv[2] if len(sys.argv)>2 else '16').split(',')]
ts=[Fr(s) for s in (sys.argv[3] if len(sys.argv)>3 else '1,-2/3,7/5').split(',')]
M=Model(f)
E,dec=compute(M,True)
A=[u for u in E[1] if char(u)==0]
def lift(i):
    v={}
    for z,c in E[1][A[i]].items():add(v,M.transfer(z,True),c)
    return v
L=[lift(i) for i in idx]
for v in L:
    z=cech(v);add(z,M.delta(v));assert not z
for v in L:
    for w in L:
        assert not mul(v,w), 'not strictly compatible'
print('f',f,'directions',idx,'closed and pairwise strictly square-zero')
B=basis(False)
def twisted(alpha,t):
    def dt(w):
        out=M.delta(w)
        add(out,mul(alpha,w),t)
        return out
    def D(u):
        v=include(u);out={}
        for n in range(60):
            d=dt(v)
            add(out,project(d),sign(n))
            v=H(d)
            if not v:break
        assert not v,'perturbation did not terminate'
        return out
    return dt,D
def rank(cols):
    S=Span();r=0
    for c in cols:
        if c and S.push(c,{}) is None:r+=1
    return r
def count(t, coeffs):
    alpha={}
    for v,c in zip(L,coeffs):add(alpha,v,c)
    dt,D=twisted(alpha,t)
    # total twisted differential squares to zero on included generators
    for d in B:
        for u in B[d][:40]:
            v=include(u);w=cech(v);add(w,dt(v))
            ww=cech(w);add(ww,dt(w));assert not ww
    Dm={u:D(u) for d in B for u in B[d]}
    for u,v in Dm.items():
        assert all(char(x)==char(u) for x in v)
        assert not linear(Dm,v),'transferred D_t^2 != 0'
    res={}
    for ch in range(3):
        rk={d:rank([Dm[u] for u in B[d] if char(u)==ch]) for d in B}
        dims={d:sum(char(u)==ch for u in B[d]) for d in B}
        res[ch]=[dims[d]-rk[d]-rk.get(d-1,0) for d in sorted(B)]
    return res
names={0:'L',2:'Q',1:'Qc'}
for t in [Fr(0)]+ts:
    res=count(t,[1]*len(L))
    h=lambda ch:(res[ch][2],res[ch][3])
    print('t',t,' '.join(f"{names[ch]}: h1={h(ch)[0]} h2(conj)={h(ch)[1]} index={h(ch)[0]-h(ch)[1]}" for ch in (0,2,1)),'| all degrees',res)
