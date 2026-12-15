"""Physical common holonomy conditioning versus a uniform valence change, L=4."""
import sys
from itertools import product
from pathlib import Path
from scipy.sparse import csr_matrix
from scipy.linalg import cho_factor,cho_solve
import numpy as np
from math import pi
fmt=lambda *items:' '.join('%.7g'%x if abs(x)>1.e-15 else 'tiny' for x in items)

def analyze(T):
    L=4
    shape=(T,L,L,L)
    n=np.prod(shape)
    d=np.array(shape)*2
    V=n*16
    S=L**3
    coarse=np.indices(shape).reshape(4,-1)[::-1]
    at=lambda x:np.ravel_multi_index(tuple(x[::-1]),d,mode='wrap')
    step=np.eye(4,dtype=int)[:,:,None]
    plus=np.array([at(np.indices(tuple(d)).reshape(4,-1)[::-1]+step[i]) for i in range(4)])
    pieces=[]
    for z in sorted(product((0,-1,1),repeat=4),key=lambda z:sum(map(abs,z))):
        k=sum(map(abs,z))
        if not k:continue
        p=2*coarse+np.array(z)[:,None];dest=at(p)
        adj=[]
        for j,v in enumerate(z):
            if v:
                s=list(z);s[j]=0
                adj.append((tuple(s),j,at(p-step[j]) if v>0 else dest,v>0))
        pieces.append((z,adj,dest,np.sqrt(1.5*2**k/81)/2**k))
    rows=np.concatenate([x[2] for x in pieces])
    cols=np.tile(np.arange(n),len(pieces))
    def form(u):
        table={(0,0,0,0):np.ones(n,complex)}
        values=[]
        for z,adj,_,w in pieces:
            g=sum(table[s]*(u[x,j].conj() if conj else u[x,j]) for s,j,x,conj in adj)/len(adj)
            table[z]=g
            values.append(w*g)
        A=csr_matrix((np.concatenate(values),(rows,cols)),shape=(V,n))
        return (.01+1.5*80/81)*np.eye(n)-(A.conj().T@A).toarray()
    flat=form(np.ones((V,4),complex))
    q=2*pi*coarse/np.array(shape[::-1])[:,None]
    symbol=.01+1.5*(1-np.prod((2+np.cos(q))/3,axis=0))
    assert np.max(abs(np.fft.fftn(flat[0].reshape(shape)).ravel()-symbol))<1.e-11
    B=np.r_[0:S,n-S:n]
    lags=[2,3,4,T//2]
    W=np.r_[tuple(np.arange(h*S,(h+1)*S) for h in lags)]
    waves=np.cos(pi*np.array([[0,0,0],[1,0,0],[1,1,0]])@coarse[:3,:S])
    for beta in ([2] if T==12 else [2,4]):
        for start in range(2):
            prefix=('%s-'%beta if T==16 else '')+str(start)
            links=np.fromfile(Path(sys.argv[1])/(prefix+'.bin'),np.complex128).reshape(2,V,4)
            results=[]
            for k,u in enumerate(links):
                H=form(u)
                ch=cho_factor(H)
                G=cho_solve(ch,np.eye(n)[:,B])
                F=G[B]
                J=np.zeros_like(F)
                J[S:,:S]=H[-S:,:S]
                C=[];ld=[]
                for r in range(16):
                    delta=np.expm1(2j*pi*r/16)*J
                    delta=delta+delta.conj().T
                    M=np.eye(2*S)+delta@F
                    sign,log=np.linalg.slogdet(M)
                    assert abs(sign-1)<1.e-10
                    Y=G[W,:S]-G[W]@np.linalg.solve(M,delta@F[:,:S])
                    if k==0 and r==3:
                        twist=u.copy()
                        seam=np.indices(tuple(d)).reshape(4,-1)[0]==2*T-1
                        twist[seam,3]*=np.exp(2j*pi*r/16)
                        Z=form(twist)
                        assert np.max(abs(Z[np.ix_(B,B)]-H[np.ix_(B,B)]-delta))<1.e-10
                        check=cho_solve(cho_factor(Z),np.eye(n)[:,:S])
                        assert np.max(abs(check[W]-Y))<1.e-11
                    ld.append(-2*log)
                    C.append(np.einsum('pix,kx,ki->kp',abs(Y.reshape(-1,S,S))**2,waves,waves)/S)
                C=np.array(C);w=np.exp(ld)
                def av(t):return np.tensordot(w[::t]/sum(w[::t]),C[::t],axes=1)
                dw=av(1);flat=C.mean(axis=0)
                results.append([C[0],flat,dw])
                print('snapshot T beta start i weightRangeRelative maxRelative(U-D) maxRelative8vs16',T,beta,start,k,fmt(np.ptp(w)/w.mean(),np.max(abs(dw-flat)/abs(dw[0])),np.max(abs(dw-av(2))/abs(dw[0]))))
            final=np.mean(results,axis=0)
            for j,ray in enumerate(('000','200','220')):
                print('raw uniform conditional',ray,*[fmt(*m[j]) for m in final])
            for t in range(2):
                for method,cs in zip(('raw','uniform','conditional'),final):
                    part=cs[:,t:t+2]
                    if np.any(part<=0) or np.any(part[:,1]>=part[:,0]):
                        print('window',t+2,method,'unresolved signs or order')
                    else:
                        e=np.log(part[:,0]/part[:,1])
                        sq=(e[1:]**2-e[0]**2)/np.array([pi*pi,2*pi*pi])
                        print('window',t+2,method,'slopes signedSquaredSpeed',fmt(*e,*sq))
for T in (12,16):analyze(T)
