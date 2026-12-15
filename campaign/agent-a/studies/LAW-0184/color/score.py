from controls import *
from pathlib import Path
import sys
a=np.vstack([np.loadtxt(Path(sys.argv[1])/str(h)) for h in [0,1]])
assert a.shape==(48,24)
def summarize(y):
    C=y[8:].reshape(4,3)
    R=C[:,2]/C[:,1]
    E=np.arccosh(1/R)
    return np.r_[y[:3],y[4:7+1],R,E,(R/np.array([ratio(j) for j in range(4)])-1)*100,E[1:]-E[0]]
def estimate(d,sea):
    w=np.exp((d[:,11]-max(d[:,11]))*sea)
    w/=sum(w)
    print('sea ESS max',fmt([sea,1/(w@w),max(w)]))
    b=np.column_stack([d[:,3:11],d[:,12:]])
    y=w@b
    print('estimate',fmt(summarize(y)))
    for n in [2,4,8]:
        z=(b*w[:,None]).reshape(-1,n,b.shape[1]).sum(1)
        bwt=w.reshape(-1,n).sum(1)
        j=np.array([summarize(x) for x in ((y-z)/(1-bwt[:,None]))])
        print('SE',n,fmt(j.std(0)*np.sqrt(len(j)-1)))
print('P1 P3 P31 line nearest adj adjnearest R(0..3) E(0..3) deviation%(0..3) E−E0(1..3)')
for k in (0,1):
    u=a[a[:,0]==k]
    print('start moves(all and scored) lagP1 lagD',k,*[int(u[-1,2]),int(u[-1,2]-u[0,2])],fmt([np.corrcoef(u[1:,i],u[:-1,i])[0,1] for i in [3,11]]))
    estimate(u,1)
for sea in [0,1]:estimate(a,sea)
