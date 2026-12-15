from shared import *
from math import gcd
from flint import fmpz_mat
import json
n=1024
p,r=get(4,n,0)
L=covers(r).astype(int)
X,k=fmpz_mat((L-L.T).tolist()).nullspace()
x=[]
for j in range(k):
    v=[int(X[i,j]) for i in range(n)]
    x.append(np.array(v,object)//gcd(*v))
t,a,b=np.rint(p[:,:3]*10**7).astype(np.int64).T
I,J=np.where(L)
E=t[I]*a[J]-t[J]*a[I]
B=a[I]*b[J]-a[J]*b[I]
for q in x+[u+v for i,u in enumerate(x) for v in x[:i]]:
    m=q[I]*q[J]
    if (m@E)*(m@B):
        print(json.dumps({i:v for i,v in enumerate(q) if v},separators=(',',':')))
        break
else:raise AssertionError('no witness')
