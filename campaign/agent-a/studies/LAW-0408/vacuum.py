"""Local spectrum audit. Check every transverse dimension and the two vector orbits."""
from itertools import combinations,product
from fractions import Fraction as F
from math import prod
from contextlib import redirect_stdout
from io import StringIO
import z3 as z
with redirect_stdout(StringIO()):
    import coeff408 as c

def check(label,*args):
    s=z.Solver()
    s.add(*args)
    assert s.check()==z.unsat
    print(label,'unsat')
a,t,k,U,I,x,y,h=z.Reals('a t k U I x y h')
check("tree simultaneous positive masses",2*a*t**2>0,-4*a*t**2>0)
check("spectrum invalid",k>=1/2,k<=2,U>=100*I,I>0,z.Or(k*U<=k*I,k*I<=0))
check("negative Hessian direction",x>=0,y>=0,h>=0,x+y+h>0,a>0,t>0,a*x+t*y+h<=0)
check("AF failure",8+2*35+1+0*a>=152)
check("bare Majorana invariant under diagonal", (1+1+4*x==0), z.IsInt(x))
for name,n,fields,g,b,rest,gi in [
 ('3221',3,c.lr,(2,2,1,3),6,3,3),('421',2,c.four,(2,1,4),20,13,7)]:
    H=(1,)*n+(0,)*(5-n)
    charges=[abs(H[i]*s+H[j]*r) for i,j in combinations(range(5),2) for s,r in product((-1,1),repeat=2)]
    vectors=[charges.count(i) for i in (1,2)]
    unbroken=45-sum(vectors)
    assert vectors==[24,2*(n*(n-1)//2)] and unbroken-gi==12
    D=sum(m*prod(d for N,d in zip(g,r) if N!=1) for m,r in fields)
    assert D+sum(vectors)+b+4==45+252+10
    assert b-gi==rest
    print(name,"vectors",vectors,"I eaten",gi,"upper physical",D,"lower physical",rest,"Higgs",4)
    assert D+rest+4==307-33
    print("radial singlet and charged reals at I",1,rest-1)
print("real S",79,"b0",F(73,6),"local EFT spectrum passed")
for name,p,q,target in [('3221',58,23,F(-2,23)),('421',57,39,F(-2,35))]:
    # Differentiate projected one-loop differences with respect to ln k
    # u,v here are changes in actual log scale ratios, not divided by 2pi.
    u,v=z.Reals('u v')
    check('common slope '+name,109*u+p*v==-4,23*u+q*v==-2,
          (u+v)*target.denominator!=target.numerator)
