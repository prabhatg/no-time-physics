import numpy as np
import evaluate as ev
from extra_predict import pairs,poles,run,sigma,Q
import json,itertools,cmath
bare=ev.reflect
def full(x,u,d):
    if u<2: return bare(x,u,d)
    k=np.arccos(-x/2)
    levels=[0,.2,-.2,.5,-.5,.8,-.8]
    v=np.sqrt(np.r_[.25,np.repeat(np.array(pairs[u-2],float)/2,2)])
    M=np.zeros((9,9),complex)
    M[0,:2]=[-1,1]
    M[1,:2]=[np.exp(1j*k),x]
    M[1,2:]=-v
    M[2:,1]=-v
    M[2:,2:]=np.diag(x-np.array(levels))
    b=np.zeros(9,complex)
    b[:2]=[1,-np.exp(-1j*k)]
    sol=np.linalg.solve(M,b)
    assert abs(abs(sol[0])-1)<1e-11
    return sol[0]
ev.reflect=full
table={}
for j,w,expect in json.load(open('extra.json')):
    table[j,w]=ev.evaluate((2+j,w,'closed',0,1,0),0)[0]
    err=abs(table[j,w]-expect).max()
    print(j,w,'max err',err,'C3',table[j,w][2,5])
    assert err<1e-9
json.dump([[j,w,a.round(13).tolist()] for (j,w),a in table.items()],open('seven.json','w'))
print('at .6',table[0,.6][2],table[1,.6][2])
for x in [0,.4,-.4,.6,.2,.5,.8]:
    r=[full(x,u,0)/bare(x,0,0) for u in (2,3)]
    print(x,r,'difference',abs(r[0]-r[1]))
def recover(j,errors):
    M=[[1,1,1]]
    b=[1]
    for x,e in zip([.4,.6],errors):
        z=cmath.exp(1j*np.arccos(-x/2))
        R=full(x,j+2,0)/bare(x,0,0)*cmath.exp(1j*e)
        s=(1-R)/(R*z-1/z)
        M.append([x/(x*x-float(t)**2) for t in poles])
        b.append(s.real-.25/x)
    return np.linalg.solve(M,b)
for j in (0,1):
    for errors in [(0,0),*itertools.product([-.001,.001],repeat=2)]:
        weights=recover(j,errors)
        err=np.array([abs(run(weights,w)-table[j,w]) for w in [0,.1,.3,.6,1]])
        print(j,errors,weights,'worst',err.max(),'failed rows',sum(err.max(2).ravel()>.01),'contrast misses',(err[:,:,5]>.01).sum())
def real(x,s):
    return ((1-s*x/2)**2-s*s*(1-x*x/4))/(1-s*x+s*s)
x,y=Q(3,5),Q(3,10)
def third(a):
    return Q(63,64)**4*(real(x,a)-1)*(real(y,Q(16,25)/y)-1)/8
for q in [Q(1),Q(1,4),*pairs]:
    s=q/x if isinstance(q,Q) else sigma(x,q)
    print('exact',q,'Sigma(.6)',s,'C3',third(s),float(third(s)))
