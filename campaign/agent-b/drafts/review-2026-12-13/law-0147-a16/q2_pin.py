"""Agent B: does the colored-mass branch at a special geometry extend off that geometry?
Family f = f_special + eps*e_m. A branch t*alpha (alpha strictly square-zero) extends to order eps*t
only if [kappa(alpha)] lies in the span of [alpha c + c alpha] over invariant c in H^1(End),
where kappa = d/d eps of the End differential. If not, t*eps = 0 at second order: the branch pins
that complex-structure coefficient (leading-order Atiyah-type constraint)."""
import sys
from obstruction import *
f=tuple(int(c) for c in sys.argv[1]); idx=[int(i) for i in sys.argv[2].split(',')]
m=f.index(0)
M=Model(f); f1=list(f); f1[m]=1; M1=Model(tuple(f1))
E,dec=compute(M,True)
A=[u for u in E[1] if char(u)==0]
Bq=[u for u in E[2] if char(u)==0]
def lift(i):
    v={}
    for z,c in E[1][A[i]].items():add(v,M.transfer(z,True),c)
    return v
Ls=[lift(i) for i in range(len(A))]
alpha={}
for i in idx:add(alpha,Ls[i])
assert not mul(alpha,alpha)
def closed0(v):
    z=cech(v);add(z,M.delta(v));return not z
def cls(v):
    assert closed0(v)
    w,r=dec[2].reduce(M.retract(v),{});assert not w
    assert all(char(p)==0 for p in r)
    return r
kap=M1.delta(alpha);add(kap,M.delta(alpha),-1)
k=cls(kap)
print('f',f,'branch',idx,'vary coefficient',m,'| H1 inv',len(A),'H2 inv',len(Bq))
print('class of kappa(alpha): nonzero coords',len(k))
S=Span();n=0
for c in Ls:
    v=mul(alpha,c);add(v,mul(c,alpha))
    r=cls(v)
    if r and S.push(r,{}) is None:n+=1
print('rank of span [alpha c + c alpha]',n)
left,_=S.reduce(k,{})
print('kappa(alpha) in span:',not left,'-> branch','extends to first order' if not left else 'is pinned to the special geometry at order eps*t')
