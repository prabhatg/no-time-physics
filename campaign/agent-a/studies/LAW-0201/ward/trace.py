"""Exact chiral projector calculation of the hypermultiplet contribution."""
from sympy import I, eye, Matrix, zeros, diag, trace, symbols, expand
import z3
id2=eye(2)
zero=zeros(2)
p=Matrix
sigma=[p([[0,1],[1,0]]),p([[0,-I],[I,0]]),p([[1,0],[0,-1]])]
gammas=[Matrix.vstack(Matrix.hstack(zero,-I*s),Matrix.hstack(I*s,zero)) for s in sigma]
gammas.append(Matrix.vstack(Matrix.hstack(zero,id2),Matrix.hstack(id2,zero)))
l=diag(1,1,0,0);r=eye(4)-l
for i,g in enumerate(gammas):
    assert l*g==g*r
    for j,u in enumerate(gammas):
        assert g*u+u*g==2*int(i==j)*eye(4)
p=symbols('p0:4');q=symbols('q0:4');m=symbols('m')
def num(v):return m*eye(4)-I*sum((g*y for g,y in zip(gammas,v)),zeros(4))
a=num(p);b=num(q)
pq=sum(x*y for x,y in zip(p,q))
assert expand(2*trace(a*l*b*r))==-4*pq
assert expand(trace(a*l*b*l))==2*m*m
assert expand(trace(a*r*b*r))==2*m*m
print('Clifford 4x4, mixed vertex -4pq, holomorphic 2m²')
x,y,z,v,w,k,s,t,a,b=z3.Reals('x y z v w k s t a b')
def check(name,*args):
    S=z3.SolverFor('QF_NRA')
    S.add(*args)
    S.set(timeout=10000)
    result=S.check()
    print(name,result)
    assert result==z3.unsat
check('reduction',z==x+y-2*v, -4*v!=-2*((x+k)+(y+k))+(4*k+2*z))
check('balance',4*t-4*x*b-4*t+(4*x+2*z)*b!=2*z*b)
check('split R I',x==4*v+4*(a-b), y==2*(a-b), z==x+2*y, w==x-2*y,
      z3.Or(z!=4*v+8*(a-b), w!=4*v))
check('light',x>0,y>0,x*(a-b)==0,y*(v-b)==0,a!=v)
check('two cuts',s>4,x>=0,x*x*s==s-4,2*x**3+4*x*(1+2/s)!=6*x)
check('split cuts',x>=0,y>=0,x<=1,y<=1,2*x**3+2*y*(3-y*y)<0)
check('fitted cost',a>0,b>0,-a/2==b)
check('vector pole',a>0,b>0,s>0,-s*(a+2*b)==0)
check('positive vacuum spectrum',x>0,y>0,s>0,k>=0,(k+x)**2+y*y<=0)
check('stability hole',v<0,2*v*x*x>0)
