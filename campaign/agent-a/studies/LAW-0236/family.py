"""Factorial conventions and order-load vacuum cone test."""
import sympy as S
from itertools import combinations
from flint import arb as F,ctx
from z3 import Reals, SolverFor, Or, sat, unsat
ctx.prec=144
a,b=S.symbols('a b')
l=S.symbols('l:4')
def e(v,n):
    return sum(S.prod(row) for row in combinations(v,n))
def U(v,a,b):return e(v,2)+a*e(v,3)+b*e(v,4)
A=-1-a
B=a+b
V=U([-i for i in l],a,b)
assert S.expand(V-(1+l[0])*V.diff(l[0])+e(l[1:],1)+A*e(l[1:],2)+B*e(l[1:],3))==0
assert S.cancel(S.prod(1-i for i in l)*U([-i/(1-i) for i in l],a,b)-U(l,-3-a,6+4*a+b))==0
assert S.expand(-1-(-3-a)-(1-A))==0 and S.expand(3+3*a+b-(1-2*A+B))==0
print('leaf and hub interaction variations exact')
# Fourier symbol for E(dπ dπ) with π=tensor quadratic, at any diagonal Hessian
x=S.symbols('x:4')
sign=[-1,1,1,1]
H=S.diag(*[sign[j]*l[j] for j in range(4)])
P=H*S.Matrix(x)
h=P*P.T
for i in range(4):
    for j in range(4):
        r=sum(sign[k]*(h[k,j].diff(x[k],x[i])+h[k,i].diff(x[k],x[j])-h[i,j].diff(x[k],2)-h[k,k].diff(x[i],x[j])) for k in range(4))
        if i==j:
            r-=sign[i]*sum(sign[k]*sign[t]*(h[k,t].diff(x[k],x[t])-h[t,t].diff(x[k],2)) for k in range(4) for t in range(4))
        assert S.expand(r+2*int(i==j)*sign[i]*e(l[:i]+l[i+1:],2))==0
print('quadratic source is minus Einstein image of gradient dyad on diagonal backgrounds')
# cubic Euler derivative from Galileon identity, with separate coefficients, plus leaf pullback
p=S.symbols('p',positive=True)
c=p/(1-2*p)
a=1-p
d=-p
L=[a,d]
K=S.eye(2)+c*S.ones(2)
C=S.diag(a,d)+c*S.Matrix(2,2,lambda i,j:L[i]+L[j]+int(i==j)*sum(L))/3
assert S.cancel(C[1,1]+2*p*(1-p)/(3*(1-2*p)))==0
assert S.cancel((a*K-C).det()/K.det()+p**2/(9*(1-2*p)))==0
print('C diagonals',S.factor(C[0,0]),S.factor(C[1,1]))
# Unequal couplings
h,j=S.symbols('h j')
H=[h,j]
M=a*K-S.diag(*H)-c*S.Matrix(2,2,lambda i,k:H[i]+H[k]+int(i==k)*sum(H))/3
for z in (1,-1):
    r=S.Matrix([1,z])
    assert S.cancel((r.T*M*r)[0]/(r.T*K*r)[0]-a+(1+(1-z)*c/3)*(h+j)/2)==0
print('symmetric and antisymmetric Rayleigh tests exact')
P=F('.0086543123993')
r=1-2*P
c0=P/r
a0=1-P
d0=-P
C1=a0+c0*(3*a0+d0)/3
C2=d0+c0*(3*d0+a0)/3
off=c0*(a0+d0)/3
tr=((1+c0)*(C1+C2)-2*c0*off)/(1+2*c0)
det=(C1*C2-off**2)/(1+2*c0)
l1=(tr+(tr**2-4*det).sqrt())/2
l2=tr-l1
lo=max(d0/l1,a0/l2)
hi=min(a0/l1,d0/l2)
print('eigenvalues',l1,l2)
print('fastest metric necessary interval for 1-A',lo,hi)
print('visible angular speed squared excess lower coefficient',2*a0/3)
print('fastest radial excess at A=0',4*(l1-a0)/3)
assert lo<0 and hi<1 and l2<0
def check(name,*eqs,want=unsat):
    solver=SolverFor('QF_NRA')
    solver.add(*eqs)
    ans=solver.check()
    print(name,ans)
    assert ans==want
a,c,h,m,k,d,j,t,T,g,B=Reals('a c h m k d j t T g B')
check('healthy opposite angular diagonal excluded',a>0,d<0,k>0,h*a>0,h*d>0)
check('unequal cubic couplings fail common light',a>0,c>0,m==a-h,k==a-(1+2*c/3)*h,m==0,k==0)
check('unequal quantitative gap',a>0,c>0,m==a-h,k==a-(1+2*c/3)*h,(3+c)*m<a*c,-(3+c)*k<a*c)
check('finite decreasing strain needs B above one',d>0,d<1,B*d*d==1,B<=1)
check('finite positive strain cannot remove both tides',d!=0,B*d*d==1,B*d==0)
check('stable flat tensor and two equal scalar speeds',a==1,c>0,h==0,m==a-h,k==a-(1+2*c/3)*h,k==m,want=sat)
check('coincident principal modes still split below principal order',g==1,k==5,t>0,t*t-k*k==g*t,t!=k,want=sat)
check('positive sound kinetic on cold branch',a>0,c>a,(c-a)*c<=0)
check('vector speed bounded by two local cones',a>0,Or((a<=1)&(a*(1+a)>2),(a>=1)&(a*(1+a)>2*a*a)))
