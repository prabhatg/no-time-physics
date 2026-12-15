"""Second adversarial calculation. Coordinates and per-layer tables visible to evaluator."""
import numpy as np
from shared import get,D,Ns,reps
import csv
def check(d,n,r,writer):
    P,R=get(d,n,r)
    lev=np.zeros(n,int)
    for a in range(n):
        lev[a]=1+np.max(lev[R[:,a]],initial=0)
    mass=(lev==1).astype(float)
    results=[]
    for l in range(1,max(lev)):
        send=np.where(lev==l)[0]
        recv=np.where(lev==l+1)[0]
        E=R[np.ix_(send,recv)]
        send=send[E.any(axis=1)]
        E=R[np.ix_(send,recv)]
        a=mass[send]
        flux=E*(a/E.sum(axis=1))[:,None]
        b=flux.sum(axis=0);mass[recv]=b
        assert np.min(b)>0 and abs(a.sum()-b.sum())<1e-10
        vol=a.sum();a=a/vol;b=b/vol
        dt=P[recv,0][None,:]-P[send,0][:,None]
        dx=P[recv,1][None,:]-P[send,1][:,None]
        tau=b@P[recv,0]-a@P[send,0]
        assert tau>0
        gaps=[];cap=[];best=[]
        for sign in [1,-1]:
            u=P[:,0]-sign*P[:,1]
            mu=a@u[send];nu=b@u[recv]
            assert nu-mu>0
            gap=nu-mu
            v=a@(u[send]-mu)**2
            w=b@(u[recv]-nu)**2
            # generalized eigenvalue for matching both 1 and u
            t=v+w+gap**2
            alpha=2*v/(t+np.sqrt(max(0,t*t-4*w*v)))
            assert 0<=alpha<1+1e-12
            assert abs((1-alpha)*(v-alpha*w)-alpha*gap**2)<1e-10
            assert (1-alpha)*v-alpha*gap**2>=-1e-12
            vel=sign*np.divide(dx,dt,out=np.zeros_like(dx),where=E)
            best.append(np.max(np.where(E,vel,-2),axis=0))
            gaps.append(gap/tau)
            cap.append(alpha)
        assert abs(sum(gaps)-2)<1e-10
        grid=1 if d==2 else 2
        vrms=np.linalg.norm(gaps[:grid])/np.sqrt(grid)
        if d==4:assert vrms>=1-1e-9
        sole=np.count_nonzero(E.sum(axis=0)==1)
        winner=np.mean(np.array(best)[:grid],axis=0)
        amax=min(cap[:grid])
        results.append([vol,len(recv),sole,vol*amax,vol*vrms,np.sum(winner)])
        writer.writerow([d,n,r,l,len(send),len(recv),sole,*['%.11g'%x for x in (vol,tau,*gaps,*cap,np.mean(winner))]])
    vol,count,sole,cap,bound,fast=np.sum(results,axis=0)
    return [sole/count,cap/vol,bound/vol,fast/count]
with open('layers.csv','w') as f, open('bounds.csv','w') as b:
    table=csv.writer(b);table.writerow('d n r sole retained bound fastest'.split())
    writer=csv.writer(f)
    writer.writerow('d n r l in out sole volume tau right left alphaR alphaL fastest'.split())
    for d in D:
        for n in (*Ns,2048):
            rows=np.array([check(d,n,r,writer) for r in (reps if n!=2048 else range(4))])
            for r,row in enumerate(rows):table.writerow([d,n,r,*['%.11g'%x for x in row]])
            print('d N',d,n,'sole %.6g maxRetained %.6g errLB %.6g fastest %.6g'%tuple(np.median(rows,axis=0)),'any sole',sum(rows[:,0]>0))
print('shift control')
for m in [8,32,128,512]:
    # Two helicities on a line. Contact at input m, output m-2. All interior outputs covered.
    a=1/m;dt=(1+1/m)*a
    x=np.arange(m)*a
    good=np.arange(1,m-1)
    ports=np.array([2*(good-1),2*(good+1)+1]).T.flatten()
    assert len(set(ports))==len(ports)
    for s in [1,-1]:
        assert np.max(abs(dt-s*x[good]+s*x[good-s]-(dt-a)))<1e-13
    print(m,'retention %.9g normalized defect %.9g'%((m-2)/m,(dt-a)/dt))
