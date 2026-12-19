"""Dirichlet scalar in [1,2]. Ordered bilinears for each signed-frequency pair.
Absorb sqrt(4π) in modes so stress columns below contain 4π.
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
from math import pi
def modes(n,mu):
    k=np.arange(1,n+1)*pi
    E=np.hypot(k,mu)
    w=np.r_[E,-E];k=np.tile(k,2)
    I,J=np.triu_indices(2*n)
    A=w[I,None];B=w[J,None];O=A+B
    mult=(1+(I!=J)).astype(float)
    def weight(beta):
        nb=0*w if beta==0 else 1/np.expm1(beta*abs(w))
        p=nb+(w>0)
        return 2*mult*p[I]*p[J]
    def stress(r,checks=False):
        z=r-1
        f=np.sin(k[:,None]*z)/(r*np.sqrt(abs(w[:,None])))
        g=(k[:,None]*np.cos(k[:,None]*z)/np.sqrt(abs(w[:,None]))-f)/r
        X,Y=f[I],f[J];U,V=g[I],g[J]
        F=X*Y;Fp=U*Y+X*V
        Fpp=2*U*V-2*Fp/r-(A*A+B*B-2*mu**2)*F
        rho=((mu**2-A*B)*F+U*V)/2
        j=(A*X*V+B*U*Y)/2
        p=rho-mu**2*F
        pt=p-U*V
        mass=r*r*j/np.where(O==0,1,O)
        idx=(O==0).ravel()
        e=abs(A[idx]);m=k[I[idx],None]
        mass[idx]=e*(z/2-np.sin(2*m*z)/(4*m))+r**2*X[idx]*U[idx]/2
        H=mass/r;grad=H/r+r*p
        K=rho-p+2*pt-2*H/r**2
        if checks:
            xx=-2*U/r-(A*A-mu**2)*X
            yy=-2*V/r-(B*B-mu**2)*Y
            jp=(A*(U*V+X*yy)+B*(xx*Y+U*V))/2
            pp=((-mu**2-A*B)*Fp+xx*V+U*yy)/2
            err=max(abs(jp+2*j/r-O*rho).max(),abs(O*j+pp+2*(p-pt)/r).max())
            assert err<1e-7
        return rho,H,grad,K,F,Fp,Fpp
    # exchange the order of integration to remove the nested lapse integral
    def read(b):
        r,t=roots_legendre(4*n+24)
        r=1+(b-1)*(1+r)/2;t=t*(b-1)/2
        val=np.zeros((len(A),8))
        for ix in np.array_split(np.arange(len(r)),(len(r)+19)//20):
            y=r[ix];weights=t[ix]
            rho,H,grad,K,F,Fp,Fpp=stress(y)
            x=b-y
            C=np.cos(O*x);S=x*np.sinc(O*x/pi)
            for i,f in enumerate([H*C-grad*S,H,-y*Fp*C-(Fp+y*O**2*F)*S,-y*Fp,y*y*rho,F,H*C,-grad*S]):
                val[:,i]+=f@weights
        edge=stress(np.array([b]))[4].ravel()
        assert abs(val[:,2]+b*edge).max()<1e-7
        assert abs(val[:,3]+b*edge-val[:,5]).max()<1e-7
        return val
    T=read(2.);Y=read(1.5)
    assert abs(T[:,4]-np.where(O[:,0]==0,abs(A[:,0])/2,0)).max()<1e-7
    rho,H,g,K,F,Fp,Fpp=stress(np.array([1.37]),True)
    base=np.c_[T[:,:2],Y[:,0],K[:,0]]
    shift=np.c_[T[:,2:4],Y[:,2],(Fpp+O**2*F)[:,0]]
    # Build full symmetric line array by duplicating positive and negative frequency indices in advance.
    return E,O.ravel(),weight,T,base,shift
def detector(om,C,W,gap,T):
    # Hann gate on [-T/2,T/2], normalized integral one
    def line(x):
        z=x*T/(2*pi)
        return (np.sinc(z)+.5*np.sinc(z+1)+.5*np.sinc(z-1))**2
    return (W*C**2)@line(om+gap)/((W*C**2)@line(om-gap))
def run(n,mu):
    E,om,weights,T,B,X=modes(n,mu)
    rows=[]
    for beta in [0.,.8]:
        W=weights(beta)
        nb=E*0 if not beta else 1/np.expm1(beta*E)
        assert abs(W@T[:,4]**2-sum(E**2*nb*(1+nb)))<1e-8
        for xi in [0.,1/6]:
            C=B+xi*X
            D=W/(1+(.12*om)**2)**6
            V=(C.T*D)@C
            rms=np.sqrt(V.diagonal())
            R=V/np.outer(rms,rms)
            assert np.linalg.eigvalsh(R).min()>-1e-9
            ratio=[detector(om,C[:,3],W,2*E[0],t) for t in [2.,8.]]
            # Scattering and static terms included, beta=0 denotes vacuum
            print(n,mu,beta,xi,'rms',*rms,'corr',R[0,1],'detector',*ratio)
            rows.append([n,mu,beta,xi,*rms,*ratio,*R.ravel()])
            if n==32 and mu==2. and beta==.8:
                y=np.random.default_rng(32901).multivariate_normal(np.zeros(4),V,8192)
                M=y.T@y/len(y)
                sd=np.sqrt((V**2+np.outer(rms**2,rms**2))/len(y))
                assert np.max(abs(M-V)/sd)<5
                print('max covariance z, KMS',np.max(abs(M-V)/sd),np.exp(-beta*2*E[0]))
    return rows
if __name__=='__main__':
    rows=[]
    for mu in (0.,2.):
        old=None
        for n in (8,16,32,64):
            a=run(n,mu);rows.extend(a)
            r=np.array(a)[:,4:8]
            if old is not None: print('max relative RMS change',abs(r/old-1).max(),flush=True)
            old=r
    np.savetxt('cavity.dat',rows,fmt='%.13g')
