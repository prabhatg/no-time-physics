"""Finite current moments of the Minkowski vacuum. Run with one BLAS thread."""
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name]='1'
from fractions import Fraction as Q
from math import comb
import numpy as np
import mpmath as mp
from numpy.polynomial import legendre as leg
from numpy.linalg import norm,lstsq
from scipy.linalg import eigh
pi=np.pi

def covariance(i,j):
    # First entry is pi times symmetric covariance, second is real commutator.
    c=Q(-2,((i-j)**2-1)*((i+j+1)**2-1)) if (i-j)%2==0 else Q(0)
    d=Q(j-i,(2*i+1)*(2*j+1)) if abs(i-j)==1 else Q(0)
    return c,d

def moments_check(m=12):
    # Independent rational integration on the two ordered triangles.
    def monomial(a,b):
        v=Q(1,(b+1)*(a+b+2))
        return -v*(Q(1,a+b+2)+sum(Q(1,k) for k in range(1,b+2))),v
    L=np.empty((m+1,m+1),dtype=object)
    S=L.copy()
    P=np.zeros_like(L)
    for i,j in np.ndindex(L.shape):
        L[i,j],S[i,j]=monomial(i,j)
        if j<=i:P[i,j]=(-1)**(i-j)*comb(i,j)*comb(i+j,j)
    L=P@L@P.T;S=P@S@P.T
    for i in range(1,m+1):
        for j in range(1,m+1):
            assert covariance(i,j)==(-L[i,j]-L[j,i],S[j,i]-S[i,j])

def floating(m,floor):
    C=np.zeros((m,m));D=C.copy()
    for i,j in np.ndindex(C.shape):
        C[i,j],D[i,j]=covariance(1+i,1+j)
    C/=pi
    w,Qm=eigh(C,driver='evd')
    assert min(w)>0
    R=(Qm*np.sqrt(w))@Qm.T;I=(Qm/np.sqrt(w))@Qm.T
    A=I@D@I
    d,U=eigh(.5j*(A-A.T),driver='evd')
    assert 0<min(abs(d)) and max(abs(d))<2+1e-10
    b=1/abs(d)-.5
    f=np.sign(d)*np.log1p(1/np.maximum(floor,b))
    G=R@((-1j*U*f)@U.conj().T).real@I
    assert norm(G@C+C@G.T)<1.e-10*norm(C) and norm(G@D+D@G.T)<1.e-10*norm(D)
    q=2/(2*np.arange(1,m+1)+1)
    return (G*q)/q[:,None],int(sum(b[d>0]<floor)),max(f)

def high(m,dps):
    # Real Cholesky whitening and parity-block SVD. No occupation floor.
    with mp.workdps(dps):
        def real(q):return mp.mpf(q.numerator)/q.denominator
        C=mp.matrix(m);D=mp.matrix(m)
        for i,j in np.ndindex((m,m)):
            c,d=covariance(1+i,1+j)
            C[i,j]=real(c)/mp.pi
            D[i,j]=real(d)
        L=mp.cholesky(C);I=L**-1;A=I*D*I.T
        n=m//2
        B=mp.matrix([[A[2*i,2*j+1] for j in range(n)] for i in range(n)])
        U,s,Vt=mp.svd_r(B)
        assert 0<min(s)<=max(s)<2
        freq=[mp.log((2+x)/(2-x)) for x in s]
        F=U*mp.diag(freq)*Vt
        J=mp.matrix(m)
        for i,j in np.ndindex((n,n)):
            J[2*i,2*j+1]=F[i,j]
            J[2*j+1,2*i]=-F[i,j]
        h=mp.diag([mp.mpf(2)/(2*i+3) for i in range(m)])
        G=(h**-1)*L*J*I*h
        return np.array(G.tolist(),float),0,float(max(freq))

def coeff(q,m):
    v=leg.poly2leg(q)
    return np.pad(v,(0,max(m+1-len(v),0)))[:m+1]

def geometric(m):
    H=np.zeros((m,m))
    for j in range(m):
        v=leg.legder(np.eye(m+1)[j+1])
        q=leg.legmul(v,leg.poly2leg([pi,0.,-pi]))
        H[:,j]=np.pad(q,(0,max(m+1-len(q),0)))[1:m+1]
    return H

def local(t,x,Y,H):
    tr=np.arange(len(t))%2==0
    B=np.c_[-2*(t*t-x*x),-2*x,t]
    r=(B*Y[:,:3]).sum(1)
    g=lstsq(B[tr],-r[tr],rcond=None)[0]
    a,b=(Y[:,:2]+g[:2]).T
    E=3*(t*t-x*x)*a+6*x*b
    h=lambda a:a[~tr]-a[~tr].mean()
    return norm((r+B@g)[~tr])/norm((B*H[:,:3])[~tr]),norm(h(E-Y[:,3]))/norm(h(H[:,3]))

def scores(G):
    m=len(G)
    a=((np.arange(64)+.5)/32-1)*.8
    u,v=np.meshgrid(a,a,indexing='ij')
    u=u.ravel();v=v.ravel(); t=(u+v)/2;x=(u-v)/2
    poly=([0,1],[0,0,1],[0,0,0,1],[1,0,-3,0,3,0,-1])
    X=np.stack([coeff(p,m)[1:] for p in poly],axis=1)
    R=leg.legvander(a,m)[:,1:]@(G@X)
    p=np.repeat(R,64,axis=0);q=np.tile(R,(64,1))
    Y=np.c_[(p[:,0]+q[:,0])/2,(p[:,1]-q[:,1])/4,(p[:,1]+q[:,1])/2,
            (p[:,2]+q[:,2])/2,(p[:,2]-q[:,2])/2,p[:,3],q[:,3]]
    M=1-u*u;N=1-v*v
    H=pi*np.c_[(M+N)/2,(M*u-N*v)/2,M*u+N*v,
          1.5*(M*u*u+N*v*v),1.5*(M*u*u-N*v*v),-6*u*M**3,-6*v*N**3]
    assert max(local(t,x,H,H))<1e-12
    K=H.copy();K[:,3]*=1.5
    assert abs(local(t,x,K,H)[1]-.5)<1e-12
    centered=lambda w:w-w.mean(0)
    g=(centered(Y)*centered(H)).sum(0)/(centered(H)**2).sum(0)
    err=norm(centered(Y-H),axis=0)/norm(centered(H),axis=0)
    return np.array([*local(t,x,Y,H),*g,*err])

def main():
    moments_check()
    print('m mode clipped maxfreq consistency cubic g_t g_tx g_sq g_cub g_odd g_Fu g_Fv err_t err_tx err_sq err_cub err_odd err_Fu err_Fv')
    def show(m,mode,v):
        G,k,f=v;y=scores(G)
        print(m,mode,k,*('%.10g'%e for e in [f,*y]),flush=True)
        return y
    for m in (4,8,12,16,24,32,48,64,96,128):
        y=show(m,'projection',(geometric(m),0,0.))
        if m>=8: assert max(abs(y[2:9]-1))<1e-10 and max(y[9:])<1e-10
        for exp in (6,10,13):show(m,'floor'+str(exp),floating(m,10.**(-exp)))
    for m in (4,8,16,24,32):
        G=high(m,90);y=show(m,'mp90',G)
        if m==32:
            R=high(m,135);z=show(m,'mp135',R)
            assert np.max(abs(y-z))<1e-10 and norm(G[0]-R[0])<1e-9

if __name__=='__main__':main()
