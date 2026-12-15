import numpy as np,sys,csv
from shared import get,covers
from certify import certify
def cycles(R,C):
    # all inclusive predecessor cones are connected
    return [int(C[:,R[:,i]].sum()+C[:,i].sum()-R[:,i].sum()) for i in range(len(R))]
def run(n):
    P,R=get(4,n,0)
    X=np.rint(P*10**7).astype(np.int64)
    t=X[:,0]
    d=t-t[:,None]
    assert np.array_equal(R,(d>0)&(d*d>sum((u-u[:,None])**2 for u in X.T[1:])))
    C=covers(R)
    p=cycles(R,C);q=cycles(R.T,C.T)
    K=1j*(C.astype(int)-C.T.astype(int))
    w,V=np.linalg.eigh(K)
    S=10**14
    Q=np.rint(((V*np.sqrt(abs(w)))@V.conj().T).real*S).astype(np.int64)
    Y,e=certify(C,Q,S)
    # Form conservative displayed intervals on a fixed 10^-4 grid.
    # Two incomparable arms of the inherited first diamond.
    for i,j in zip(*np.where(R)):
        mid=np.flatnonzero(R[i]&R[:,j])
        if len(mid)==2 and not R[mid[0],mid[1]]:break
    a,b=map(int,mid)
    assert not R[a,b] and not R[b,a]
    def box(i,j):
        z=int(Y[int(i),int(j)])
        return (z-e)*10000//S**2,-((-(z+e)*10000)//S**2)
    print('diamond',n,i,a,b,j,'spacelike',box(a,b),'local',box(a,a),box(b,b),flush=True)
    assert abs(int(Y[a,b]))>e
    N=0;pos=0;neg=0;eligible=0
    for u,v in zip(*np.where(C)):
        if p[u] and q[v]:
            a=int(Y[int(u),int(v)])
            lo=(a-e)*10000//S**2
            hi=-((-(a+e)*10000)//S**2)
            # publish a stable one-sided witness with fixed grid on both sides
            eligible+=1
            if lo>0:pos+=1
            if hi<0:neg+=1
            if N==0:print('first',n,u,v,p[u],q[v],lo,hi,flush=True)
            N+=1
            yield [n,u,v,p[u],q[v],lo,hi]
    print('order',n,'covers',int(C.sum()),'eligible',eligible,'positive',pos,'negative',neg,'unresolved',eligible-pos-neg,'max error',e/S**2,flush=True)
with open(sys.argv[1],'w') as f:
    wr=csv.writer(f,lineterminator='\n')
    wr.writerow('N u v before after lower1e4 upper1e4'.split())
    for n in [128,256,512,1024]:
        wr.writerows(run(n));f.flush()
