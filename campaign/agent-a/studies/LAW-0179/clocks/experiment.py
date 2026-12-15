import numpy as np, sys, os, json, subprocess, shutil, tempfile
from math import pi,sqrt
from itertools import product
from scipy.sparse import coo_matrix, block_diag, kron, identity
from pathlib import Path
rng=np.random.default_rng(179237)
out=Path(sys.argv[1])
def read(inputs):
    order=rng.permutation(len(inputs))
    with tempfile.TemporaryDirectory() as d:
        shutil.copy('reader.py',d)
        z=subprocess.check_output([sys.executable,'-I','reader.py'],text=True,cwd=d,
            input=json.dumps([inputs[i] for i in order]))
    z=np.array(list(map(float,z.splitlines())))
    assert z.size==len(inputs) and np.all(np.isfinite(z))
    return z[np.argsort(order)]

def geometry(N,L=8):
    # rows of F label vertices, R maps edge fields to directed ring bonds
    def ix(p): return np.ravel_multi_index(tuple(p%L),(L,)*3)
    f,r,sg=[],[],[]
    modes=[]
    axes=np.eye(3,dtype=int)
    for p in np.ndindex((L,)*3):
        x,y,z=p
        p=np.array(p)
        for i,j in [(0,1),(0,2),(1,2)]:
            a,b=axes[i],axes[j]
            for m in range(N):
                f.extend(ix(q) for q in (p,p+a,p+a+b,p+b))
                r.extend([i*L**3+ix(p),j*L**3+ix(p+a),i*L**3+ix(p+b),j*L**3+ix(p)])
                sg.extend([1,1,-1,-1])
                h=0
                if i==0 and x==0:
                    if j==1 and y==0 and z<2: h=1
                    if j==2 and z==0 and y<2: h=-1
                g=int(z==3 and i==0 and j==1)
                c=(1-2*m) if i==0 and j==1 and x==y==z==0 and N==2 else 0
                modes.append([np.array([1,-1,-1,1])*t for t in (h,c)]
                             +[np.array([1,-1,1,-1])*t for t in (g,c)])
    modes=np.array(modes).transpose((1,0,2)).reshape(4,-1).astype(float)
    ix4=np.arange(len(f))
    F=coo_matrix((np.ones(len(f)),(f,ix4)),shape=(L**3,len(f))).tocsr()
    R=coo_matrix((sg,(ix4,r)),shape=(len(f),3*L**3)).tocsr()
    B=np.roll(np.eye(4),-1,axis=0)-np.eye(4)
    B4=kron(identity(len(f)//4),B,format='csr')
    return F,R,B4,modes,B.T@B
def check_modes(N):
    F,R,B,v,_=geometry(N)
    # n dot = -1/2 B†(Bθ-RA); θ dot = 2 B†B n at J=1
    for i,m in enumerate(v):
        if not np.any(m):continue
        m/=np.linalg.norm(m)
        w=2 if i<2 else 4
        A=R.T@(B@m)/(4*N)
        dn=-.5*(B.T@(B@m-R@A))
        dd=2*B.T@(B@dn)
        assert np.max(abs(dn+w*m/2))<1e-11
        assert np.max(abs(F@m))<1e-11 and np.max(abs(F@dn))<1e-11
        assert np.max(abs(dd+w*w*m))<1e-11 and np.max(abs(A))<1e-11
        print('N mode faces w',N,i,np.count_nonzero(m)//4,w)
    assert abs(v[0]@v[2])<1e-11 and abs(v[1]@v[3])<1e-11
check_modes(1);check_modes(2)

def clock():
    inputs=[]; truth=[]; outcomes=[]; sample=49152
    U=np.array([np.exp(2j*pi*j*np.arange(3)/3) for j in range(3)])/sqrt(3)
    V=np.array([[1,1],[1,-1]])/sqrt(2)
    W=np.kron(U,V)
    en=np.array([2*n+4*m for n in range(3) for m in range(2)])
    assert np.max(abs(W.conj().T@W-np.eye(6)))<1e-11
    for delta,vis in product([0,pi/2,pi],[1,.5,0]):
        psi=np.zeros(6,complex)
        psi[4]=1/sqrt(2)
        psi[1]=np.exp(1j*delta)/sqrt(2)
        rho=vis*np.outer(psi,psi.conj())+(1-vis)*np.diag(abs(psi)**2)
        for t in (0,.179,pi,17.35,201):
            Z=np.diag(np.exp(-1j*t*en))
            prob=np.diag(W.conj()@Z@rho@Z.conj()@W.T).real.reshape(3,2)
            assert np.max(abs(prob.sum(axis=1)-1/3))<1e-11
            if not t: saved=prob.copy()
            assert np.max(abs(prob-saved))<1e-11
        counts=rng.multinomial(sample,np.maximum(0,prob.ravel())).reshape(3,2)
        for j in range(3):
            inputs.append([j,delta,vis])
            truth.append(prob[j,0]*3)
            outcomes.append(counts[j])
    p=read(inputs)
    assert abs(p-truth).max()<1e-11
    n=np.array(outcomes)
    assert n.sum()==sample*9 and n.sum(axis=1).min()>0
    err=abs(p-n[:,0]/n.sum(axis=1))
    assert err.max()<.03
    with open(out/'clock.tsv','w') as f:
        print('j delta visibility p_pred p_exact plus minus',file=f)
        for z,a,b,c in zip(inputs,p,truth,n):
            print(*z,'%.12g %.12g'%(a,b),*c,file=f)
    print('clock max abs frequency error %.8f'%err.max())
    for vis in (1,.5,0):
        select=np.array(inputs)[:,2]==vis
        N=n[select]; P=p[select]
        hit=np.where(P>=.5,N[:,0],N[:,1]).sum()
        brier=((1-P)**2@N[:,0]+P**2@N[:,1])/N.sum()
        print('vis',vis,'shots',N.sum(),'correct',hit,'wrong',N.sum()-hit,'Brier %.8f'%brier)
    # matched classical mixture of product states with a common unknown phase.
    for delta in [0,pi/2,pi]:
        mixture=np.zeros((6,6),complex)
        for j in range(5):
            a=2*pi*j/5
            z=np.kron(np.array([1,0,np.exp(1j*a)]),np.array([1,np.exp(1j*(a+delta))]))/2
            mixture+=np.outer(z,z.conj())/5
        p=np.diag(W.conj()@mixture@W.T).real.reshape(3,2)
        assert abs(p[:,0]*3-(1+.5*np.cos(4*pi*np.arange(3)/3+delta))/2).max()<1e-11
        print('product phase mixture energy outside total 4',round(np.diag(mixture)[en!=4].sum().real,7))
clock()
def fourier(L):
    d=2-2*np.cos(2*pi*np.arange(L)/L)
    x,y,z=d[:,None,None],d[None,:,None],d[None,None,:]
    K=x+y+z-3/16*(x*y+y*z+x*z)
    K[0,0,0]=1
    K=1/K
    K[0,0,0]=0
    return np.fft.ifftn(K).real
def verify():
    F,R,B,v,Lf=geometry(1)
    inv=kron(identity(F.shape[1]//4),np.linalg.pinv(Lf),format='csr')
    G=fourier(8)
    for i in [(1,0,0),(2,2,1),(4,3,1)]:
        rho=np.zeros_like(G);rho[0,0,0]=1;rho[i]=-1
        phi=G-np.roll(G,i,axis=(0,1,2))
        n=inv@(F.T@phi.ravel())
        residual=max(abs(F@n-rho.ravel()))
        assert residual<1e-10 and abs(np.sum((B@n)**2)-2*(G.flat[0]-G[i]))<1e-10
        assert abs(n.reshape(-1,4).sum(axis=1)).max()<1e-10
    print('constrained KKT and energy checks pass')
verify()
def distance():
    targets=[(r,0,0) for r in (1,2,3,4,5,6,7,8,9,10,12,16)]
    targets+=[(4,4,2),(4,-4,2),(6,8,0),(6,-8,0),(8,4,1),(6,6,3),(1,1,0),(1,-1,0),(2,2,1)]
    V=[]
    for L in (64,128,256):
        G=fourier(L)
        V.append(2*np.array([G.flat[0]-G[i] for i in targets]))
        del G
    V.append((8*V[2]-V[1])/7)
    records=[]
    for energy in V:
        E16=energy[targets.index((16,0,0))]
        E8=energy[targets.index((8,0,0))]
        records.extend([[E16-e,E16-E8] for e in energy])
    pred=read(records).reshape(len(V),len(targets))
    truth=np.linalg.norm(np.array(targets),axis=1)
    ix=np.array([(r>=5 and r<=12 and v!=(8,0,0)) for r,v in zip(truth,targets)])
    with open(out/'distance.tsv','w') as f:
        print('L x y z E r r_hat rel_percent',file=f)
        for L,rhat,E in zip([64,128,256,'limit'],pred,V):
            err=100*(rhat/truth-1)
            print('L',L,'max abs held-out %.7f%% nearest %.7f%%'%(max(abs(err[ix])),err[0]))
            for v,a,b,c,d in zip(targets,E,truth,rhat,err):
                print(L,*v,'%.12f %.8f %.8f %.8f'%(a,b,c,d),file=f)
            if L==256:
                print('pass 5 percent',max(abs(err[ix]))<5)
distance()
