"""Polynomial guards on the analytic reductions, over the reals."""
from z3 import *
from fractions import Fraction as F
from shared import get
import numpy as np
def query(label,*eq,ans=unsat):
    s=SolverFor('QF_NRA')
    s.set(timeout=10000)
    s.add(*eq)
    v=s.check();print(label,v);assert v==ans
x,y,a,b,c,d,m,p,r,t,z=Reals('x y a b c d m p r t z')
query('positive boost flux',a*a-b*b==1,a>0,x*x+y*y>0,(a*x+b*y)**2+(a*y+b*x)**2<=0)
query('boost inverse',a*a-b*b==1,a*(a*x+b*y)-b*(a*y+b*x)!=x)
query('light-cone coordinate',a*a-b*b==1,(a+b)**2*(a-b)**2!=1)
query('mixed norm failure',a==5/RealVal(4),b==-3/RealVal(4),x==1,y==-1,(a*x+b*y)**2+(a*y+b*x)**2>x*x+y*y,ans=sat)
query('strict CAR lower bound',r>=0,r<1,d*(1+r)==1-r,m>=0,p>=0,m<=(1+r)**2*p,t>=(1-r*r)*p,t<d*m)
query('known defect',r>=0,r<1,d*(1+r)==1-r,m>=0,m<=1-d,1-m*m<d*(2-d))
query('PSD block compression',d>0,d<=1,m>1-d,2-2*m>=2*d)
query('lossless escape at boundary',d==0,m==1,2-2*m>=2*d,ans=sat)
query('rational square completion',a>0,a*b>c*c,x*x+y*y>0,a*x*x+2*c*x*y+b*y*y<=0)
query('interval operator error',x>=-1,x<=1,2*x*y*z>y*y+z*z)
query('dressed dual residual',x*x+y*y>0,(a*x+b*y)**2+(b*x-a*y)**2!=(a*a+b*b)*(x*x+y*y))
for q in [F(1,3),F(1,2),F(1),F(2),F(3)]:
    u=1/q; v=q
    for i in range(2):
        h=[u,v][i]
        assert h*h*[q*q,1/(q*q)][i]==1 and h*h>0 and u*v==1
        assert (1/h)**2*h*h==1
    print('null scales',q*q,1/(q*q),'positive input metric',u*u,v*v)
for n,k,w in [(128,24,9430),(256,30,9630),(512,49,9995),(1024,68,9996)]:
    P,R=get(4,n,0)
    source=np.where(~R.any(axis=0)&R.any(axis=1))[0]
    sink=np.where(R.any(axis=0)&~R.any(axis=1))[0]
    assert len(source)>0 and len(sink)>0
    assert not R[np.ix_(source,source)].any() and not R[np.ix_(sink,sink)].any()
    assert not R[np.ix_(sink,source)].any() and R[np.ix_(source,sink)].any()
    assert max(R[:,sink].sum(0))>=k
    rho=F(w,10000);floor=(1-rho)/(1+rho)
    assert floor>0 and (1-floor)**2+floor*(2-floor)==1
    print('n K boundary past future lower deficit',n,k,n-int((R.sum(0)>=k).sum()),len(source),len(sink),floor*(2-floor))
query('absent SJ channel',m>0,p==0,r==0,p+r>=m)
query('half kernel completion',p>=0,p<=1,r==1-p,Or(r<0,p+r!=1))
for n,expected in [(128,11),(256,6),(512,7),(1024,13)]:
    P,R=get(4,n,0)
    X=np.rint(P*10**7).astype(np.int64)
    T=X[:,0]
    r=T[None,:]-T[:,None]
    Q=(r>0)&(r*r>sum((x[None,:]-x[:,None])**2 for x in X.T[1:]))
    assert np.array_equal(R,Q)
    iso=np.flatnonzero(~np.any(Q|Q.T,axis=0))
    assert len(iso)==expected
    print('isolates and minimum missing spin rank',n,list(map(int,iso)),2*len(iso))
