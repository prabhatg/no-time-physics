"""J=1, oriented cubic contact array with a neutralizing uniform background."""
import sys,os,json,tempfile,shutil,subprocess
from pathlib import Path
import numpy as np
import scipy.sparse as s
from scipy.sparse.linalg import expm_multiply
from math import pi,sqrt,log
dest=Path(sys.argv[1])
rng=np.random.default_rng(180392)
def read(mode,z):
    idx=rng.permutation(len(z))
    with tempfile.TemporaryDirectory() as d:
        shutil.copy('blind.py',d)
        raw=json.dumps([z[i] for i in idx])
        u=subprocess.check_output([sys.executable,'-I','blind.py',mode],cwd=d,text=True,input=raw)
    return np.array(list(map(float,u.splitlines())))[np.argsort(idx)]

X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
hop=np.array([X,Y,Z])
r=-np.roll(np.eye(4),1,axis=0)
h=r+r.T
g=np.ones(4)/2
dark=np.array([0,1,0,-1])/sqrt(2)
P=np.diag([1,0,0,0])
assert np.allclose(h@dark,0) and np.allclose(P@dark,0) and np.allclose(h@g,-2*g)
# Neutral defect at one site; first spin component
def band(L):
    q=4*np.sin(2*pi*np.arange(L)/L)**2
    d=np.sqrt(q[:,None,None]+q[None,:,None]+q[None,None,:]).ravel()
    # Equal weighting of the two spin branches by inversion at fixed site
    d,c=np.unique(d,return_counts=True)
    d=np.r_[d,-d]
    weights=np.r_[c,c]/(2*L**3)
    e,v=np.linalg.eigh(h+P*d[:,None,None])
    p=(g@v)**2*weights[:,None]
    return (e+2).ravel(),p.ravel()
def actual(L):
    L3=L**3
    indices=np.arange(L3).reshape((L,)*3)
    H=s.kron(s.eye(2*L3),h+2*np.eye(4),format='csr').astype(complex)
    for j,mat in enumerate(hop):
        rows=np.roll(indices,-1,axis=j).ravel()
        S=s.coo_matrix((np.ones(L3),(rows,indices.ravel())),shape=(L3,L3))
        H=H+s.kron(S-S.T,s.kron(1j*mat,P),format='csr')
    v=np.zeros(8*L3,complex)
    v[:4]=g
    return H,v
ts=np.array([0,.025,.25,1,2,pi,4,2*pi])
H,v=actual(8)
neutral={}
exact=np.array([v.conj()@expm_multiply(-1j*t*H,v) for t in ts])
vs=[v]
for j in range(4): vs.append(H@vs[-1])
print('real site moments',np.round(np.array([v.conj()@x for x in vs]).real,10))
with open(dest/'phases.tsv','w') as f:
    print('L t realF imagF magnitude phase_read circular_bias',file=f)
    for L in (8,16,32,64):
        e,p=band(L)
        moments=np.array([p@(e**j) for j in range(5)])
        assert np.max(abs(moments-[1,0,1.5,3,19.5]))<1e-10
        F=np.exp(-1j*np.outer(ts,e))@p
        neutral[L]=F[1].imag
        if L==8:
            assert max(abs(F-exact))<1e-10
        assert abs(F[3])<.99999
        ramsey=np.exp(2j*ts)*F
        estimates=read('phase',[(c.real,c.imag) for c in ramsey])
        circ=np.angle(np.exp(2j*(estimates-ts)))/2
        print('L',L,'|F(1)| %.9f bias %.9f |F(pi)| %.9f'%(abs(F[3]),circ[3],abs(F[5])))
        for t,c,a,b in zip(ts,F,estimates,circ):
            print(L,*('%.12g'%x for x in (t,c.real,c.imag,abs(c),a,b)),file=f)

def green(L):
    d=4*np.sin(pi*np.arange(L)/L)**2
    x,y,z=d[:,None,None],d[None,:,None],d[None,None,:]
    symbol=x+y+z-3/16*(x*y+y*z+x*z)
    symbol[0,0,0]=1
    np.reciprocal(symbol,out=symbol)
    symbol[0,0,0]=0
    return np.fft.ifftn(symbol).real
def direct(L):
    ix=np.arange(L**3).reshape((L,)*3)
    vertices=[];edges=[];signs=[]
    for a,b in [(0,1),(1,2),(2,0)]:
        ia=np.roll(ix,-1,a);ib=np.roll(ix,-1,b)
        vertices.append(np.stack([ix,ia,np.roll(ia,-1,b),ib],axis=-1))
        edges.append(np.stack([ix*3+a,ia*3+b,ib*3+a,ix*3+b],axis=-1))
    vert=np.stack(vertices).ravel()
    edge=np.stack(edges).ravel()
    order=np.arange(len(vert))
    F=s.csr_matrix((np.ones(len(vert)),(vert,order)),shape=(L**3,len(vert)))
    R=s.csr_matrix((np.tile([1.,1.,-1.,-1.],len(vert)//4),(order,edge)),shape=(len(vert),3*L**3))
    B=s.kron(s.eye(len(vert)//4),np.roll(np.eye(4),-1,axis=0)-np.eye(4),format='csr')
    D=s.kron(s.eye(len(vert)//4),np.linalg.pinv(h+2*np.eye(4)),format='csr')
    S=F@D@F.T
    for displacement in [(1,0,0),(2,3,1)]:
        rho=np.zeros(L**3)
        rho[0]=-1
        rho[ix[displacement]]=1
        sol=np.r_[0.,s.linalg.spsolve(S[1:,1:].tocsc(),rho[1:])]
        n=D@(F.T@sol)
        assert abs(F@n-rho).max()<1e-10
        G=green(L)
        E=2*(G.flat[0]-G[displacement])
        assert abs((B@n)@(B@n)-E)<1e-10
        if displacement==(1,0,0):
            j=np.zeros(3*L**3);j[0]=1;j[::3]-=1/(L**3)
            u=B.T@(R@j)/4
            assert abs(F@u-rho).max()<1e-10
            assert abs((B@(u-n))@(B@(u-n))-(1.5-1/L**3-E))<1e-10
    print('direct constrained corner and one-edge check passed')
direct(8)
with open(dest/'moments.tsv','w') as f:
    print('L charge pairCost W mu3 mu4upper ImFmin ImFmax',file=f)
    for L in (8,16,32,64):
        G=green(L);pair=2*(G.flat[0]-G[1,0,0])
        for charge in (0,.5,1):
            W=charge**2*(1.5-1/L**3-pair)
            b=1.5*(2+W)
            k=22.5+1.5*(6+8*W+W*W)
            t=.025
            low=b*t**3/6-k*t**4/24
            high=b*t**3/6+k*t**4/24
            if charge==0:
                upper0=high
                assert low<neutral[L]<high
            if charge==1:
                gap=low-upper0
                assert gap>0
                print('L',L,'W %.10f mu3 %.10f gap %.10g shots %.5g'%(W,b,gap,8*log(40)/gap**2))
            print(L,charge,*('%.13g'%x for x in (pair,W,b,k,low,high)),file=f)
with open(dest/'spans.tsv','w') as f:
    print('L x y z E r predicted relative_percent',file=f)
    for L in (64,128,256):
        G=green(L)
        E=lambda v:2*(G.flat[0]-G[v])
        target=[(a,sig*b,c) for a,b,c in [(3,4,12),(5,12,0),(7,6,6),(8,8,4),(9,12,0),(1,1,0)] for sig in (-1,1)]+[(1,0,0)]
        ref=E((16,0,0))
        z=read('span',[(ref-E(v),ref-E((8,0,0))) for v in target])
        r=np.linalg.norm(target,axis=1)
        err=100*(z/r-1)
        print('L',L,'max long %.8f%% near %.8f%%'%(max(abs(err[r>=10])),err[-1]))
        if L==256:
            assert max(abs(err[r>=10]))<1 and abs(err[-1])>5
        for v,a,b,c in zip(target,r,z,err):
            print(L,*v,*('%.10g'%x for x in (E(v),a,b,c)),file=f)
