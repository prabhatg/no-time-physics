"""Conditional finite scattering law. Input masses and geometries follow LAW-0336."""
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from scipy.special import roots_legendre,sici,gamma
from scipy.integrate import quad
from math import factorial,pi,ceil
N=7478
m=21.424
M=N*m
H=6.58212e-25
HC=1.97327e-16
W=.01e-9
radius=4e-9/HC
cross=1e-40
aperture=1e-6
c=299792458.
G=6.67430e-11
GeV=1.602176634e-10
energies=[.1,1,3,10,30,100,300,1000]

def kstep(m,L):
    ell=1/np.sqrt(L)/1.22089e19
    return gamma(5/3)*(16/(5*pi))**(2/3)*m**(17/3)*ell**(8/3)/(6*62/75)

def loss(z):
    # Mean loss for uniform arrival and triangular separation.
    x=np.maximum(z,1.e-25)
    return np.where(x<.1,x*x*(1/18-x*x*(1/600-x*x*(1/35280-x*x/3265920))),1-sici(x)[0]/x)

def factor(q):
    z=q*radius
    return np.where(abs(z)<.1,1-z*z*(1/10-z*z*(1/280-z*z/15120)),3*(np.sin(z)-z*np.cos(z))/z**3)**2

def S(q,n,model):
    f=[np.zeros_like(q),np.ones_like(q),factor(q)][model]
    a=q*q/(2*m*W);b=a*(1-1/N)
    return np.exp(-b)*(N*b**n+N*(N-1)*f*(-a/N)**n)/factorial(n)

def event(E,mu,body,n):
    d=n*W
    r=E*(1-mu)/body
    outgoing=(E-d-d*d/(2*body))/(1+r)
    assert outgoing.min()>0
    q2=(E-outgoing)**2+2*E*outgoing*(1-mu)
    recoil=q2/(np.sqrt((body+d)**2+q2)+body+d)
    np.testing.assert_allclose(E,outgoing+recoil+d,atol=0,rtol=1e-14)
    # Incoming along z, outgoing in xz. Cross-check vector and energy individually.
    np.testing.assert_allclose(q2,(E-mu*outgoing)**2+(1-mu**2)*outgoing**2,atol=0,rtol=2e-11)
    return np.sqrt(q2),recoil,(outgoing/E)**2

def beam(E,mu,w,k,body):
    q,_,a=event(E,mu,body,0)
    return 6*k/(w@(q*q*a))

def case(nodes,i,L,Ee,v,model):
    E=Ee*1e-9
    mu,w=nodes;w=w/2
    T=.983/v/H
    sep=2*pi*T/(M*(133e-9/HC))
    g=beam(E,mu,w,kstep(M if model==3 else m,L),M if model==3 else m)
    # Incident trials, including all silences. Time and direction independent, isotropic.
    count=ceil((2*T*g)*aperture/cross)
    p=2*T*g/count
    vals=np.zeros(6)
    for n in range(9 if model<3 else 1):
        if E<=n*W+(n*W)**2/(2*M):continue
        q,r,a=event(E,mu,M,n)
        wt=w*a*(S(q,n,model) if model<3 else 1.)
        assert wt.min()>=-1e-14
        vals+=np.array([wt.sum(),wt@(q*q),wt@loss(q*sep),wt.sum()*(n>0),wt@r,wt.sum()*n*W])
    rate,moment,vis,exc,recoil,internal=vals
    assert p*rate<1
    logloss=-count*np.log1p(-p*vis)
    poisson=2*T*g*vis
    assert abs(logloss-poisson)<1e-12*max(poisson,1e-20)
    # Single-collision cold kernel extrapolated to the two flight segments.
    k=g*moment/6
    heat=2*T*g*(recoil+internal)
    budget=count*E
    assert heat<budget and logloss<=(2*T*k*sep**2/3)*(1+2e-7)
    u=g/H*E*GeV/(cross*c)
    return [i,Ee,v,model,k,2*T*g*rate,logloss,2*T*k*sep**2/3,2*T*g*exc,2*T*g*recoil/1e-9,2*T*g*internal/1e-9,float(count),u,8*pi*G*u/c**4,p*rate]

def main():
    for z in (.01,.1,1.,10.,100.):
        check=quad(lambda t:1-np.sinc(z*t/pi),0,1,epsabs=1e-13)[0]
        assert abs(loss(z)-check)<1e-12
    q=np.geomspace(1e-11,2e-6,100)
    for model in [0,1,2]:
        lines=np.array([S(q,n,model) for n in range(16)])
        static=lines.sum(0)
        ref=N+N*(N-1)*[0.,1.,factor(q)][model]*np.exp(-q*q/(2*m*W))
        np.testing.assert_allclose(static,ref,rtol=1e-12)
        np.testing.assert_allclose(static*q*q/(2*M)+W*np.arange(16)@lines,N*q*q/(2*m),rtol=1e-12)
    print('phase integral, static and energy-weighted sums passed')
    rows=[]
    for K in (128,256):
        nodes=roots_legendre(K)
        y=np.array([case(nodes,i,L,E,v,b) for i,L in enumerate([11.545,18.419]) for E in energies for v in (120,170) for b in range(4)])
        rows.append(y)
    print("coarse criterion",np.allclose(rows[0][:,6],y[:,6],rtol=.001,atol=1e-8))
    np.savetxt('bath.dat',y,fmt='%.12g')
    print('max absolute exponent difference relative to allowed error %.7g'%np.max(abs(rows[0][:,6]-y[:,6])/(.001*y[:,6]+1e-8)))
    print('E model min/max exponent max excited, incident u range, Ricci range, joint pass')
    for E in energies:
        for model in range(4):
            a=y[(y[:,1]==E)&(y[:,3]==model)]
            print(E,model,*['%.7g'%x for x in (min(a[:,6]),max(a[:,6]),max(a[:,8]),min(a[:,12]),max(a[:,12]),min(a[:,13]),max(a[:,13]))],bool((a[:,6]<-np.log(.06)).all() and max(a[:,8])<.01))
    for L in [11.545,18.419]:
        k=kstep(M,L)
        T=.983/170/H
        # necessary rms q for a Poisson elastic channel: a separate large-q argument
        print('M k lowest-rate elastic saturated scale GeV',M,k,np.sqrt(12*T*k/(-np.log(.06))))
    # Fixed-flux per-column coupling rival
    for E in (1.,100.,1000.):
        a=y[(y[:,1]==E)&(y[:,3]==2)&(y[:,2]==120)&(y[:,0]==0)][0]
        print('A slow sphere E flux W/m2 u uTwin pairedRicciDiff k exponent heat recoil_eV excitation_eV',E,*['%.8g'%x for x in (a[12]*c,a[12],a[12]/10,.9*a[13],a[4],a[6],a[9]+a[10],a[9],a[10])])
if __name__=='__main__':main()
