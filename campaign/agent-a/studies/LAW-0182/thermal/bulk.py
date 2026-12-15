"""Bulk thermal controls and Wilson polarization continued in axial spatial momentum."""
from itertools import combinations_with_replacement
from scipy.special import expit
from scipy.optimize import brentq
from film import pi, np, leggauss
from fermion import s1,s2,s3
mf=.1
ms=.10652
K=1/(np.cosh(8*np.arcsinh(ms/2))-1)
L=256
def photons():
    j=np.array(list(combinations_with_replacement(range(L//2+1),3)))
    a,b,c=j.T
    wt=np.where(a==c,1,np.where((a==b)|(b==c),3,6))*np.prod(1+((j>0)&(j<L//2)),axis=1)
    assert wt.sum()==L**3
    k=2*np.sqrt((np.sin(j[1:]*(pi/L))**2).sum(axis=1))
    v=(2/(1+.9**-3))**(1/3)
    print('L',L,'matched speed %.9f'%v,'continuum %.8f'%(pi*pi/15))
    print('Nt continuous discrete excess_fraction both.9 split matched split/matched-1')
    for t in (12,16,24,32,48,64,96,128,256,512):
        def gas(w):
            z=np.exp(-t*w)
            return 2*t**4/L**3*(wt[1:]@(w*z/(1-z)))
        def disc(c):
            return gas(2*np.arcsinh(k*c/2))
        C,D,S,R=gas(k),disc(1),disc(.9),disc(v)
        mix=.5*(S+D)
        print(t,'%.8g %.8g %.7g %.8g %.8g %.8g %.7g'%(C,D,D*15/pi**2-1,S,mix,R,mix/R-1))
        if t==16:
            assert abs(C-.66369)<.0001 and abs(D-.67419)<.0001
def grid(N):
    x,w=leggauss(N)
    return (x+1)*pi/2,w/2
def chi(t,N):
    x,w=grid(N)
    v=lambda a:a[:,None,None]+a[None,:,None]+a[None,None,:]
    A=1+mf+v(1-np.cos(x))
    E=2*np.arcsinh(.5*np.sqrt(((A-1)**2+v(np.sin(x)**2))/A))
    return 4*t*np.einsum('i,j,k,ijk',w,w,w,expit(t*E)*expit(-t*E))
def kernel(t,N):
    k,w=grid(N)
    f=(2*np.arange(t//2)+1)*pi/t
    y,z,om=k[:,None,None],k[None,:,None],f[None,None,:]
    A=4+mf-np.cos(y)-np.cos(z)-np.cos(om)
    r=np.sin(y)**2+np.sin(z)**2
    E=2*np.arcsinh(.5*np.sqrt(((A-1)**2+r+np.sin(om)**2)/A))
    b=2*(r+(np.sin(om)**2-(A-np.cosh(E))*np.cos(om))**2)/(A*np.sinh(E))**2
    B=4*np.sinh(E)**2
    R=b/np.tanh(E)*np.outer(w,w)[:,:,None]*(2/t)
    return chi(t,N),B,R
def pole(t,N):
    zero,B,R=kernel(t,N)
    def inv(d):
        return zero+d*(K+np.sum(R/(B+d)))
    assert zero/K<B.min()
    x=brentq(inv,-zero/K,0,xtol=1.e-20)
    assert abs(inv(x))<1e-11*zero
    z=1/(K+np.sum(R*B/(B+x)**2))
    loc=2*np.arcsinh(.5*np.sqrt(zero/K))
    kap=2*np.arcsinh(.5*np.sqrt(-x))
    assert 0<kap<loc and 0<z<1/K
    return np.array([zero,kap,1/kap,z,loc,kap/loc-1,kap*L/(2*pi)])
def matrix(t,N,q,pair=False):
    # Sum contact minus connected term using explicit Euclidean gamma matrices
    I=np.eye(2)
    X,Y,Z,U=[np.kron(s1,r) for r in (s1,s2,s3)]+[np.kron(s3,I)]
    k,w=grid(N)
    x,y,z=np.meshgrid(k,k,k,indexing='ij')
    def g(a,M=np.eye(4)):
        return a[...,None,None]*M
    total=0
    for o in (2*np.arange(t//2)+1)*pi/t:
        def prop(p):
            M=4+mf-np.cos(p)-np.cos(y)-np.cos(z)-np.cos(o)
            return np.linalg.inv(g(M)+1j*(g(np.sin(p),X)+g(np.sin(y),Y)+g(np.sin(z),Z)+np.sin(o)*U))
        V=-1j*np.sin(o)*np.eye(4)+np.cos(o)*U
        D=-np.cos(o)*np.eye(4)+1j*np.sin(o)*U
        G=prop(x)
        Gq=(prop(x+q)+prop(x-q))/2 if pair else prop(x+q)
        h=np.trace(G@D-G@V@Gq@V,axis1=-1,axis2=-2)
        if np.isreal(q): assert abs(h.imag).max()<1e-10
        total+=np.einsum('i,j,k,ijk',w,w,w,h.real)
    return 2*total/t
if __name__=='__main__':
    print('m_sq mf K tree_inv_alpha',ms,mf,'%.9f %.9f'%(K,4*pi*K))
    photons()
    print('Nt chi kappa xi residue_d local_kappa kappa/local-1 kappa/qmin refinement<1e-4')
    for t in (12,16,24,32,48,64):
        a=pole(t,56)
        b=pole(t,32)
        print(t,' '.join('%.8g'%v for v in a),max(abs(a[:5]/b[:5]-1))<1.e-4)
    c,B,R=kernel(12,56)
    for q in (0,pi):
        d=4*np.sin(q/2)**2
        expected=c+d*np.sum(R/(B+d))
        actual=matrix(12,24,q)
        print('Wilson matrix q/pi %.0f projected %.9f direct %.9f agree to 1e-7'%(q/pi,expected,actual),abs(expected-actual)<1.e-7)
