from flint import arb,ctx
from z3 import Reals,Solver,sat,unsat
ctx.prec=160
def P(k):
    return (k+3)*(2*k+2)*(3*k+1)*4*k
def critical(k):
    return 3*(8*arb.pi()/P(k)).sqrt()
d=critical(arb(3)/2)
r=critical(arb(2))
print("radiation dust coast",r.str(13),d.str(13),critical(arb(1)).str(13))
print("dust to radiation X ratio",(r/d).str(13))
assert 0<r<d<critical(arb(1))<1
lo,hi=arb(0),arb(1)
for _ in range(42):
    mid=(lo+hi)/2
    if P(mid)<72*arb.pi():lo=mid
    else:
        assert P(mid)>72*arb.pi()
        hi=mid
assert hi-lo<arb("1e-9")
print("unit vacuum n bracket",lo.str(15),hi.str(15))
print("unit vacuum p bracket",(1/hi).str(15),(1/lo).str(15))
def check(label,out,*pred):
    z=Solver()
    z.add(*pred)
    result=z.check()
    print(label,result)
    assert result==out
x,r,b,k,n,s,t=Reals('x r b k n s t')
check("ratio gap",unsat,r>1,b>0,s<=b+r*(1-b),s>=r)
check("iterate ceiling",unsat,0<r,r<1,b>0,s*(1-r)<=b,t<=b+r*s,t*(1-r)>b)
check("barrier high",unsat,0<x,x<1,b<k,s<=4*k,n==(1-x)*b+x*s/4,n>=k)
check("monotone derivative",unsat,0<x,x<1,b<=0,s<=0,n==(1-x)*b+x*s/4-2*x*(1-x)*t*t,n>0)
check("accelerating scale matter",unsat,0<x,x<1,b>=1,n==(1-x)*b+x*n,n<1)
check("accelerating scale vacuum",sat,x==1,n==(1-x)*b+x*n,n>0,n<1)
