"""LAW-0369. Independent implementation of the pump protocol and its controls."""
from math import pi,cos,sqrt,ceil
import numpy as np
from scipy.linalg import expm
from scipy.stats import beta
from numpy.polynomial.legendre import leggauss

I=np.eye(4)
D=np.diag([1.,-1.,1.,1.])
L=40.
k=1e-4
coh=np.array([1,1,0,0])/sqrt(2)
def fmt(xs):
    return ' '.join(f'{x if abs(x)>1e-11 else 0:.9f}' for x in xs)
def adj(u):
    return u.conj().swapaxes(-1,-2)
def H(w,m,grav=k,scale=1.):
    # channels scalar, photon, plus, heavy. Positive-frequency solution dY/du=iHY.
    x=np.zeros(np.shape(w)+(4,4),complex)
    if m:
        x[...,0,3]=1j*m*scale*.1
        x[...,1,3]=1j*m*scale*.05
        x[...,3,3]=-m*m/(4*w)
    else:   # algebraic contact model
        x[...,0,0]=w*.01*scale**2
        x[...,1,1]=w*.0025*scale**2
        x[...,0,1]=w*.01*scale**2
    x[...,1,2]=-1j*grav
    return x+adj(x)
def slab(h,dh=None):
    a,v=np.linalg.eigh(h)
    u=(v*np.exp(1j*L*a)[...,None,:])@adj(v)
    if dh is None: return u
    y=L*(a[None,:]-a[:,None])/2
    t=v@((adj(v)@dh@v)*L*np.exp(1j*y)*np.sinc(y/pi))@adj(v)
    return u,t
def pair(u):
    return (D@u@D)@u
def probs(u):
    return abs(u@coh)**2
def contrast(u):
    return probs(u)[1]-probs(D@u@D)[1]
def norm(x):
    return np.max(abs(x))
def test(m):
    h=H(pi,m)
    dh=(I[:,3:]*I[:,3:].T*m**2/(2*pi*pi) if m else H(1.,0,0.))
    v,t=slab(h,dh)
    u=pair(v)
    T=t+adj(v)@(D@t@D)@v
    ab=expm(1j*L*np.block([[h,dh],[0*h,h]]))
    e=ab[:4,:4]
    d=ab[:4,4:]
    err=norm(pair(e)-u)
    dt=-1j*adj(pair(e))@((D@d@D)@e+(D@e@D)@d)
    assert norm(dt-T)<1e-8*(1+norm(T)) and err<1e-8
    assert norm(adj(u)@u-I)<1e-9
    assert norm(adj(T)-T)<1e-9
    target=80*m*m/(2*pi*pi) if m else 2.
    ev=np.linalg.eigvalsh(T)
    assert ev[0]>-1e-9 and abs(np.trace(T)-target)<1e-9
    vis=u[:2,:2]
    slope=np.trace(np.linalg.solve(vis,(u@T)[:2,:2])).real
    print('M',m,'U_gs (re im), contrast, unitarity, expm error',fmt([u[1,0].real,u[1,0].imag,contrast(u)]),f'{norm(adj(u)@u-I):.1e} {err:.1e}')
    print('  delay eigenvalues, full trace, light input sum, visible determinant slope',fmt([*ev,ev.sum(),np.trace(T[:2,:2]).real,slope]))
    print('  coherent +-, -+ outputs s gamma h chi',fmt([*probs(u),*probs(D@u@D)]))
    # Equal occupation of just the two light ports. One excitation in total on average.
    thermal=(abs(u[:,:2])**2).sum(axis=1)/2
    assert norm(thermal-(abs((D@u@D)[:,:2])**2).sum(axis=1)/2)<1e-11
    assert norm(abs(u[:,0])**2-abs((D@u@D)[:,0])**2)<1e-11
    assert norm(abs((D@u@D)@(D@coh))**2-probs(u))<1e-11
    assert abs(contrast(pair(slab(H(pi,m,k,0)))))<1e-12
    print('  incoherent +-, -+ identical',fmt(thermal))
    if m==30: assert abs(contrast(u)-.5376)<.01

def packet(m,n):
    # composite Gauss-Legendre in pi/omega. Limit the fastest two-slab
    # unperturbed phase change per panel to 8 radians for the massive case.
    a,b=2/3,2.
    j=max(16,ceil((b-a)*L*m*m/(pi*8)))
    z,p=leggauss(n)
    out=np.zeros(13)
    for start in range(0,j,256):
        x=a+(b-a)/j*(np.arange(start,min(start+256,j))[:,None]+(z+1)/2)
        w=pi/x.ravel()
        weights=np.tile(p,len(x))*np.exp(-.5*((w/pi-1)/.1)**2)*(w/pi)**2
        u=pair(slab(H(w,m)))
        pos,neg=probs(u),probs(D@u@D)
        balanced=(abs(u[:,:,:2])**2).sum(axis=2)/2
        wgt=m*m/(2*w*w)
        out+=weights@np.column_stack((np.ones_like(w),pos,neg,balanced[:,1],wgt*pos[:,3],wgt*neg[:,3],wgt*balanced[:,3]))
    return out[1:]/out[0]
assert cos(80*sqrt(2)*k)>0
ideal=pair(slab(H(pi,0,0.)))
assert abs(ideal[1,0]+24/25)<1e-12 and abs(contrast(ideal)-.5376)<1e-12
print('M=0 labels contact. Ideal contact (no gravity), amplitude and contrast',fmt([ideal[1,0].real,contrast(ideal)]))
for m in (0,3,10,30,100): test(m)
print('packet M, contrast, outputs (+-), outputs (-+), thermal photon, fractional extra local energy (+-, -+, thermal), max refinement error')
rng=np.random.Generator(np.random.PCG64(369001))
for m in (0,3,10,30,100):
    a=packet(m,10)
    b=packet(m,16)
    err=norm(a-b)
    print(m,fmt([b[1]-b[5],*b]),f'{err:.1e}')
    assert err<1e-8 and abs(sum(b[:4])-1)<1e-9 and abs(sum(b[4:8])-1)<1e-9
    if m==30:
        assert b[1]-b[5]>=.4
        for prob in (b[1],b[5]):
            n=4096
            y=int((rng.random(n)<prob).sum())
            print('  M30 yes no 99% Clopper-Pearson',y,n-y,fmt([beta.ppf(.005,y,n-y+1),beta.ppf(.995,y+1,n-y)]))
# Exploratory boundary test. Turn gravity off in BOTH rivals. The carrier
# only sees one bright combination in either segment. Smoothly start and end
# each pump with rms one, leaving its integrated contact generator unchanged.
from scipy.integrate import solve_ivp
def edge(m,tol):
    nu=m*m/(2*pi)
    c=m*sqrt(.05)/2
    def rhs(u,y):
        x=c*sqrt(2)*np.sin(pi*u/L)
        return [-x*y[1],x*y[0]-1j*nu*y[1]]
    sol=solve_ivp(rhs,[0,L],[1.+0j,0j],method="DOP853",rtol=tol,atol=tol*1e-3)
    assert sol.success
    a,b=sol.y[:,-1]
    phase=np.exp(-1j*nu*L)
    bright=np.array([2,1,0,0])/sqrt(5)
    chi=I[3]
    v=(I+(a-1)*np.outer(bright,bright)+(phase*a.conjugate()-1)*np.outer(chi,chi)
       +b*np.outer(chi,bright)-phase*b.conjugate()*np.outer(bright,chi))
    return pair(v)
print('exploratory M no gravity extra energy per incident energy (+-), square and sine, sine contrast, max map discrepancy coarse and refined')
for m in (3,10,30):
    sq=pair(slab(H(pi,m,0)))
    z=edge(m,2e-10)
    err=norm(edge(m,2e-8)-z)
    original=err
    err=norm(edge(m,2e-9)-z)
    assert err<1e-7
    print(m,fmt([(probs(u)[3]*m*m/(2*pi*pi)) for u in (sq,z)]+[contrast(z)]),f'{original:.1e} {err:.1e}')
