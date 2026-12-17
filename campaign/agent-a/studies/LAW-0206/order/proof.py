from z3 import Reals,SolverFor,unsat,sat
from fractions import Fraction as F
from math import comb
from flint import arb as A,ctx
ctx.prec=160
def check(label,*args,result=unsat):
    s=SolverFor('QF_NRA');s.add(*args)
    assert s.check()==result
    print(label,result)
x,y,u,q,p,v,e,f,g,k=Reals('x y u q p v e f g k')
check('dark and calibration',2*x==1,3*q==2,1-x!=q*(1-x*x))
check('held',2*x==1,3*q==2,8*((1-x*x)-q*(1-x**4))!=1)
check('different rates hidden',e>0,e<1,k>1,e*k<=1,v>0,u>0,k*u==v,f==e*k,u*f!=v*e)
check('fixed efficiency',e>0,u>0,v>u,u*e==v*e)
check('common rescaling marked intensities',v>0,g>0,f*g==1,v*g*f!=v)
check('missed signal',p>0,p<1,q==0,q*p!=0)
def low(B,t,x):
    a=F(x)
    return sum(comb(B,i)*a**i*(1-a)**(B-i) for i in range(t))
for B in range(16,1025,16):
    t=B*11//16
    err=low(B,t,F(3,4))+1-low(B,t,F(5,8))
    if err<F(1,20):
        print('held first multiple of 16, B C threshold, sum-error ceiling 1e-9',B,B*3//4,t,1+int(err*10**9))
        break
else:raise AssertionError
# Compare independent mixing and deterministic blind fractions.
assert F(1,2)*F(1,2)!=F(2,3)*F(3,4)*F(1,4)
# Check small capacity distribution by exhaustive word sum vs exact binomial.
for B,C in [(4,3),(8,6)]:
    for a in [F(1,2),F(5,8),F(3,4)]:
        u=[F(0)]*(C+1)
        for word in range(2**B):
            hits=word.bit_count()
            u[min(C,hits)]+=a**hits*(1-a)**(B-hits)
        for t in range(C+1):assert sum(u[:t])==low(B,t,a)
print('exhaustion B4,8 passes')
# Stable 0205 thermal bath control
from shell import score
assert score(1,1,10**7)[-2:]==[0,1]
assert score(1,2,10**7)[-2:]==[1,1]
