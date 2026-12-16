"""Agent B, LAW-0211 review. Independent location of the gap zeros of F(-u)=Int tJ/(t-u) dt / M0 and their residues
R=1/(C u f'(u)), from A's row table only (rows_b.py). Integration in s=log(t/a). NUMERICAL (mpmath)."""
import sys
from rows_b import *
M0=consts['M0']; C=consts['C']
def rowint(a,u,c,d,x,p):
    # Int_a^u t J/(t-x)^p dt, J=c b + d b^3, b=sqrt(1-a/t); s=log(t/a)
    b=lambda s: mp.sqrt(-mp.expm1(-s))
    L=mp.log(u/a)
    h=lambda s: (lambda t: t*t*(c*b(s)+d*b(s)**3)/(t-x)**p)(a*mp.e**s)
    pts=[L*j/8 for j in range(9)]
    return mp.quad(h,pts)
def F(x,p=1): return sum(rowint(a,u,c,d,x,p) for a,u,c,d in cur)/M0
supp=sorted((a,u) for a,u,c,d in cur)
print("charged supports [a,u] above t=0.1:", [(mp.nstr(a,6),mp.nstr(u,6)) for a,u in supp if u>0.1])
for guess in ['0.751024958','2.622983226','13.51577859']:
    x0=mp.mpf(guess)
    x=mp.findroot(lambda x: F(x), x0, tol=1e-20)
    fp=F(x,2); R=1/(C*x*fp)
    print(f"zero u={mp.nstr(x,12)}  sqrt(u)/M_P={mp.nstr(mp.sqrt(x)/consts['MP'],7)}  R={mp.nstr(R,10)}  R/u={mp.nstr(R/x,10)}  f'(u)>0: {fp>0}")
