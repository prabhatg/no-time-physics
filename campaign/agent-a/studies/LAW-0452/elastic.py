"""Affine loop elasticity and triangular plane-strain bench, lattice spacing 1."""
import numpy as np
from scipy.special import ndtr
from math import sqrt,pi,log
def say(*x):
    print(*[f'{v:.9g}' if isinstance(v,float) else v for v in x])
def loops():
    g=(1+sqrt(5))/2
    n=np.array([np.roll([0,1,s*g],i) for s in (-1,1) for i in range(3)])/sqrt(1+g*g)
    P=(np.eye(3)-n[:,:,None]*n[:,None,:])/2
    assert abs(P.mean(axis=0)-np.eye(3)/3).max()<1e-9
    rng=np.random.default_rng(452)
    for _ in range(64):
        q=rng.normal(size=3)
        q/=np.linalg.norm(q)
        E=rng.normal(size=(3,3))
        E=(E+E.T)/2
        A=np.einsum('ijk,k->ij',P,q)
        D=A.T@A/6
        v=np.linalg.eigvalsh(D)
        assert max(abs(v-np.array([1,1,8])/60))<1e-9
        assert abs((np.sum(P*E,axis=(1,2))**2).mean()-(6*np.trace(E)**2+2*np.trace(E@E))/60)<1e-9
        T=np.eye(3)-np.outer(q,q)
        for a in np.eye(3):
            s=np.outer(q,a)+np.outer(a,q)
            assert abs(T@s@T).max()<1e-9
    say('64 directions TT zero, cT cL ratio',*np.sqrt([1/60,8/60,8]))
def sheet(n,lam):
    # Triangular Bravais cells of unit edge, mass density and shear modulus one.
    # Up triangle gradient g, down gradient -exp(i(k1+k2)) g*.
    A=np.array([[1.,.5],[0,sqrt(3)/2]])
    area=np.linalg.det(A)
    j=np.arange(n)
    h=np.exp(2j*pi*j/n)
    s,t=np.meshgrid(h,h,indexing='ij')
    g=np.stack([s-1,t-1],axis=-1)@np.linalg.inv(A)
    f=-s[:,:,None]*t[:,:,None]*g.conj()
    outer=lambda x:(x[:,:,:,None]*x[:,:,None,:].conj()).real
    B=outer(g)
    K=np.trace(B,axis1=2,axis2=3)[:,:,None,None]*np.eye(2)+(lam+1)*B
    v=np.sqrt(np.linalg.eigvalsh(K[1,0]))/(4*pi/(sqrt(3)*n))
    # Unit integrated pressure distributed equally over the six triangles touching 0.
    # Corners of up are 0,1,2 and down 1,2,1+2, in lattice steps.
    source=((1+s+t)[:,:,None]*g.conj()+(s+t+s*t)[:,:,None]*f.conj())/(6*area)
    K[0,0]=np.eye(2)
    U=np.linalg.solve(K,source[:,:,:,None])[:,:,:,0]
    assert abs(U[0,0]).max()==0
    div=lambda a:np.fft.ifft2((a*U).sum(axis=2)).real
    x,y=np.meshgrid((j+n//2)%n-n//2,(j+n//2)%n-n//2,indexing='ij')
    coord=np.stack([x,y],axis=-1)
    def mask(z):
        return np.linalg.norm((coord+z)@A.T,axis=2)<n/8
    m1,m2=mask(1/3),mask(2/3)
    frac=(m1.sum()+m2.sum())/(2*n*n)
    flux=area*(div(g)[m1].sum()+div(f)[m2].sum())/2
    say('N lambda cT cL ratio area_fraction flux corrected',n,lam,*v,v[1]/v[0],frac,flux,flux/(1-frac))
    if n==96:assert abs(flux/(1-frac)-1/(lam+2))<.005
if __name__=='__main__':
    loops()
    for l in (6,1):
        for n in (24,48,96):sheet(n,l)
    a,b=sqrt(8),sqrt(3)
    z=((a-b)/2-.1)*sqrt(32)/.5
    # Cantelli bounds hold for finite variance independent blocks
    say('mid z size power Fisher closest_logBF Cantelli', (a+b)/2,z,ndtr(-z),ndtr(z)-.002,32/.5**2,2*z*z,1/(1+z*z))
    say('GW conservative bound normalized to cL=c*sqrt(8/60)',(1-sqrt(8/60))/3e-15)
    say('Cassini normalized residual',2.1/2.3)
    say('Double Pulsar normalized residual',(1-.999963)/.000063)
    say('lnL relative to saturated, Cassini DoublePulsar',-.5*(2.1/2.3)**2,-.5*((1-.999963)/.000063)**2)
