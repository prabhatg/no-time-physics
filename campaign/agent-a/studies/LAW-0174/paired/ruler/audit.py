"""Same PCG64 stream and labelled order as LAW-0173 polarization/ruler/read.py."""
import numpy as np
from flint import arb,ctx
import sympy as s
from math import comb,pi
from pathlib import Path
from scipy.optimize import brentq
r,t,a=s.symbols('r t a',positive=True)
b=(1+2*r*a+a*a)/2
I=s.integrate(t*t-(r+a)**2,(t,r+a,b))+s.integrate((1-t)**2-r*r,(t,b,1-r))
P=6*s.integrate(I,(r,0,(1-a)/2))
assert s.expand(P-(1-a)**4*(1+2*a)/8)==0
print('F,Fprime',s.factor(P),s.factor(s.diff(P,a)))
c=pi/24
rng=np.random.default_rng(173379)
prior=np.loadtxt('prior.dat',skiprows=1)
mmax=int(max(prior[:,3]))
den=(1,2,4,8,16,10)
for d in den:
    best=(1.e10,0)
    for m in range(1,mmax+1):
        p=sum(w*comb(m,j)*(d-1)**(m-j) for j,w in enumerate((1,-9,16,-8)) if j<=m)
        q=d**m
        assert abs(abs(p)-q)*10**8>q
        best=min(best,(abs(abs(p)-q)/q,m))
    print('1/e gap m maxN',d,'%.8g'%best[0],best[1],mmax)
ctx.prec=160
u=(2/arb(6).sqrt()).sin()**8
print('network e',u.str(15))
gaps=[]
for m in range(1,mmax+1):
    v=sum(w*comb(m,j)*u**j*(1-u)**(m-j) for j,w in enumerate((1,-9,16,-8)) if j<=m)
    gap=abs(abs(v)-1)
    assert gap>arb("1e-8")
    gaps.append(float(gap))
print('network gap m','%.8g'%min(gaps),1+int(np.argmin(gaps)))
den=(*den,1/float(u))
# Only covers can have normalized signed entry +1. Close that support once.
def reach(links):
    past=links.copy()
    indeg=links.sum(axis=1)
    todo=list(np.flatnonzero(indeg==0))
    seen=0
    while todo:
        v=todo.pop()
        seen+=1
        rows=np.flatnonzero(links[:,v])
        past[rows]|=past[v]
        indeg[rows]-=1
        todo.extend(rows[indeg[rows]==0])
    assert seen==len(links)
    return past
def read(P,marks):
    x,y,a,b=marks
    clock=(P[b]&P[:,a]).sum()-sum(int(P[b,i] and P[i,a]) for i in (x,y))
    pre=np.flatnonzero(P[x]&P[y])
    post=np.flatnonzero(P[:,x]&P[:,y])
    n=len(P)-6
    assert (P.sum(axis=0)==len(P)-1).sum()==(P.sum(axis=1)==len(P)-1).sum()==1
    # Remove the two outer tips and the two marked clock probes from the lens.
    common=len(pre)+len(post)-2-sum(int(i in pre or i in post) for i in (a,b))
    u=common/n
    rel=brentq(lambda z:(1-z)**4*(1+2*z)/8-min(u,1/8),0.,1.)
    lens=rel*(n/c)**.25
    counts=[]
    for R in (P,P.T):
        past=np.flatnonzero(R[x]&R[y])
        fut=np.flatnonzero(R[:,x]&R[:,y])
        for i in past:
            h,j=[(R[:,i]&R[m]).sum() for m in (x,y)]
            q=(R[fut]&R[:,i]).sum(axis=1).min()
            counts.append((h,j,q,(R[:,i]&R[x]&R[y]).sum()))
    l=np.array(counts)
    weight=(l[:,:2]<=1).all(axis=1)
    ans=[]
    for d in (*den,*den[1:]):
        e=1/d
        if d==1:
            A=weight.astype(float)
        else:
            m=l[:,:2]
            A=np.prod((1-e)**m*(1+m*e/(1-e)),axis=1)
            if len(ans)>=len(den):
                j=l[:,3]
                parts=m-j[:,None]
                A=np.prod(1+parts*e/(1-e),axis=1)*(1-e)**(m.sum(axis=1)-j)
                A+=j*e*(1-e)**(m.sum(axis=1)-j-1)
        # Conditional thinning gives e*N survivors in expectation for each original interior.
        v=np.average((l[:,2]/c)**.25,weights=A) if sum(A)>0 else -1
        ans.append(v)
    return [clock,weight.sum(),common,int(u<=0 or u>=1/8),lens,*ans]
rows=[]
for T in (8,10):
    for i in range(16):
        n=rng.poisson(c*T**4)
        base=[]
        while len(base)<n:
            pts=rng.uniform(-T/2,T/2,(8*n,4))
            base.extend(pts[np.abs(pts[:,0])+np.linalg.norm(pts[:,1:],axis=1)<T/2])
        for d in (2,4):
            f=np.vstack([base[:n],[-T/2,0,0,0],[T/2,0,0,0],[0,-d/2,0,0],[0,d/2,0,0],[-T/3,0,0,0],[T/3,0,0,0]])
            perm=f[:,0].argsort()
            f=f[perm]
            dt=f[:,0,None]-f[None,:,0]
            P=(dt>0)&(dt**2>sum((f[:,j,None]-f[None,:,j])**2 for j in (1,2,3)))
            M=P.astype(float)
            L=P&(M@M==0)
            shuffle=rng.permutation(len(f))
            labels=shuffle.argsort()[perm.argsort()[-4:]]
            mat=np.ix_(shuffle,shuffle)
            pred=reach(L[mat])
            assert np.array_equal(pred,P[mat])
            row=[T,d,i,len(f),L.sum(),*read(pred,labels)]
            ref=prior[len(rows)]
            assert np.array_equal(ref[:7],row[:7]) and abs(ref[7]-row[10])<1e-8
            rows.append(row)
A=np.array(rows)
np.savetxt('raw.dat',A,header='T d i n L clock anchors common clipped lens bare e2 e4 e8 e16 e10 network paired2 paired4 paired8 paired16 paired10 paired-network',fmt='%.10g')
def score(vec,d):
    m=vec>=0
    err=vec[m]/d-1
    return [sum(~m),np.mean(err),np.sqrt(np.mean(err**2)),np.sqrt((sum(err**2)+sum(~m))/len(m))]
for T in (8,10):
    Z=A[(A[:,0]==T)&(A[:,1]==2)]
    assert np.array_equal(Z[:,5],A[(A[:,0]==T)&(A[:,1]==4)][:,5])
    print('T clock RMS',T,'%.8f'%score((Z[:,5]/c)**.25,2*T/3)[-1])
    for d in (2,4):
        Z=A[(A[:,0]==T)&(A[:,1]==d)]
        print('d clips',d,int(sum(Z[:,8])))
        print('estimator missing bias conditional penalized')
        for k,name in enumerate(['lens','bare','e2','e4','e8','e16','e10','network','paired2','paired4','paired8','paired16','paired10','paired-network']):
            z=score(Z[:,k+9],d)
            print(name,z[0],*['%.7f'%u for u in z[1:]])
