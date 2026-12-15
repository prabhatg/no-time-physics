from z3 import SolverFor,unsat,sat,Reals
from shared import get
import numpy as np,json,sys

def guard(title,*xs,expected=unsat):
    s=SolverFor('QF_NRA')
    s.add(*xs)
    y=s.check()
    assert y==expected
    print(title,y)
n,h,k,m,u,v,r=Reals('n h k m u v r')
guard('subspace exclusion',2*h-1>n-20,m>=20,r<=n-m,r>=2*h-1)
guard('signed block shift',r>=h,u>=h-1,v==r+u,v<2*h-1)
guard('leakage price',r>=k+h-n,u+v>=r,u+v<k+h-n)
guard('projected eigenvalue',k*k*u==0,k!=0,u!=0)
guard('diagonal tilt',u*(h+k*v)-v*(m+k*u)!=u*h-v*m)
guard('small residual may violate conservation',h>0,h*10000<1,k==2,h*k*k!=0,expected=sat)
for d,n,cyc,_,_ in json.load(open(sys.argv[1])):
    X=np.rint(get(d,n,0)[0]*1e7).astype('int64').tolist()
    a=sum(X[i][0]*X[j][1]-X[j][0]*X[i][1] for i,j in zip(cyc,cyc[1:]+cyc[:1]))
    assert a
    print('twice projected area x 1e14',d,n,a)
