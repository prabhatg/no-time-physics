import numpy as np
from scipy.special import roots_legendre,xlogy
from scipy.optimize import brentq
from math import log,ceil
from fractions import Fraction as F
from math import prod

J=4
def v(E):return np.sqrt(E*(4*J-E))
def scatter(E,O,W,L=0):
    # each of two channels contributes a half linewidth
    a=W/(v(O)+W)
    b=L/v(O)
    V=v(E)
    D=(1-a-b)*(E-O)
    u=a*V
    l=b*V
    Q=D*D+(u+l)**2
    T=u*u/Q
    R=(D*D+l*l)/Q
    A=2*u*l/Q
    assert np.max(np.abs(R+T+A-1))<1e-12
    return np.array([T,R,A])
def entropy(p):
    assert abs(sum(p)-1)<1e-11 and min(p)>=-1e-14
    return float(-np.sum(xlogy(p,p)))
def ports(t,phase=1):
    return [t*(1+j*k*phase)/4 for j in [-1,1] for k in [-1,1]]
def bound(p,q):
    if p<=q:return 'unresolved'
    import mpmath as mp
    mp.mp.dps=50
    p,q=map(mp.mpf,[p,q])
    y=(p+q)/2
    kl=lambda a:y*mp.log(y/a)+(1-y)*mp.log((1-y)/(1-a))
    return str(ceil(log(100)/min(kl(p),kl(q))))
def rival(p):
    M=np.log(1.25)
    q=4*np.sin(p/2)**2
    x=F(320*q/(2*M+128*320*q))
    def basis(j,y):
        return prod((y-k*k)/(j*j-k*k) for k in range(1,18) if k!=j)
    Y=[[x]+[F(j*j) for j in range(1,18)],[2*x]+[F(j*j) for j in range(1,18)]]
    W=[[F(1,2)]+[F(1,34)]*17,[F(1,2)]+[F(1,34)+(basis(j,x)-basis(j,2*x))/2 for j in range(1,18)]]
    assert min(map(min,W))>0
    Z=[[F(4,5)-y/400 for y in row] for row in Y]
    for t in range(17):
        A,B=[sum(w*z**t for w,z in zip(W[i],Z[i])) for i in range(2)]
        assert A==B
    e=-np.log(np.array(Z,float));w=np.array(W,float)
    Z=1+np.exp(-16*e).sum(1)
    # add one uncoupled level to lighter partition to equalize Z at fixed p
    for match in (False,True):
        ZZ=Z if not match else np.array([2.,2.])
        if match:assert np.all((ZZ-Z>0)&(ZZ-Z<1))
        P=w*np.exp(-16*e)/ZZ[:,None]
        for L in (0,1/32):
            for i in range(2):
                t,r,l=(scatter(e[i],e[0,0],1e-5,L)*P[i]).sum(1)
                h=entropy([1-P[i].sum(),r,l]+ports(t))
                # mean launched energy, transmitted and soaked heat
                ue=P[i]*e[i]
                et,er,el=(scatter(e[i],e[0,0],1e-5,L)*ue).sum(1)
                assert abs(et+el+er-ue.sum())<1e-12
                if i==0:t0=t
                print('rival p %.5g match %d loss %.4g i %d E %.10g Z %.9g dump %.9g T %.10g R %.9g A %.8g H %.9g U %.8g UT %.8g UA %.8g'%(p,match,L,i+1,e[i,0],ZZ[i],P[i].sum(),t,r,l,h,ue.sum(),et,el))
            print('N',bound(t0,t) if p else 'null')
def gl(n,m,end):
    q,w=roots_legendre(n)
    h=np.arcsinh(end/m)/2
    x=(q+1)*h
    return m*np.sinh(x),w*m*h*np.cosh(x)/end
def model(m,n,ray=None):
    k,w=gl(n,m,np.pi)
    V=(w[:,None,None]*w[None,:,None]*w[None,None,:]).ravel()
    b=(2+np.cos(k))/3
    def product(p):
        return (((2+np.cos(k+p))/3)[:,None,None]*b[None,:,None]*b[None,None,:]).ravel()
    def line(B):
        e=np.arccosh((3+2*m*m)/B-2)
        return e,2/B/np.sinh(e)
    def measure(P):
        u,r=line(product(P/2))
        v,s=line(product(-P/2))
        return np.cosh(u+v),V*r*s*np.sinh(u+v)
    def energy(p):return line((2+np.cos(p))/3)[0]
    M=1.5*energy(0);P=3*m
    X,A=measure(0)
    def bb(y):return (A/(X-y)).sum()
    if ray is None:
        g=1/bb(np.cosh(M))
    else:
        P=ray*energy(0)
        g=1/(bb(1)+1/(2*np.pi**2))
        M=brentq(lambda r:1-g*bb(np.cosh(r)),0,2*energy(0))
    O=np.hypot(M,4*np.arcsinh(np.sin(P/4)))
    Oalt=np.hypot(M,1.01*4*np.arcsinh(np.sin(P/4)))
    cut=2*energy(P/2)
    X,A=measure(P)
    E=brentq(lambda e:1-g*bb(np.cosh(e)),0,cut,xtol=1e-14)
    residue=1/(g*g*(A/(X-np.cosh(E))**2).sum()*np.sinh(E))
    t,h=gl(n*2,m,np.pi)
    vals=np.array([bb(np.cos(x)) for x in t])
    norm=h@(vals/(1-g*vals))
    Z=residue/norm
    assert 0<Z<1 and E<cut and Oalt<cut and max(X)<np.cosh(4*J)
    print('face %.5g %d M %.9g P %.8g g %.10g E %.10g cut %.9g v %.9g Omega %.10g norm %.10g Z %.10g'%(m,n,M,P,g,E,cut,np.sqrt(E**2-M**2)/P,O,norm,Z))
    for L in (0,1/32):
        W=.002*O
        A=scatter(cut,O,W,L)[0]
        t=Z*scatter(E,O,W,L)[0]
        ta=Z*scatter(Oalt,O,W,L)[0]
        leak=(1-Z)*A
        tie=(E*v(Oalt)+Oalt*v(E))/(v(E)+v(Oalt))
        assert abs(scatter(E,tie,W,L)[0]-scatter(Oalt,tie,W,L)[0])<1e-11
        tv=np.sqrt(1e7*(t-ta)**2/(2*ta*(1-ta-leak)))
        mint=t*5e6
        sep=min(abs(np.sin(P*np.arange(1,65)/2)))
        radius=2*np.sqrt(log(800)/(mint/2))
        success=bool(mint>8*log(400) and radius<sep)
        if not L and ray is not None:
            # independent detuning and detector gain; elastic coupling fixed
            a=W/(v(O)+W)
            def tel(energy,center):
                return a*a*v(energy)**2/((1-a)**2*(energy-center)**2+a*a*v(energy)**2)
            lo,hi=O-W/8,O+W/8
            assert Oalt>hi
            low=.9*Z*min(tel(E,i) for i in (lo,hi))
            high=Z*tel(Oalt,hi)+(1-Z)*tel(cut,hi)
            # ideal degenerate meter records binary T plus two equal signs on success
            H=lambda t:entropy([1-t]+ports(t))
            assert 0<t<t+leak<.5
            print('challenge %.5g %d low %.8g high %.8g cost %s entropy %.7g..%.7g'%(m,n,low,high,bound(low,high),H(t),H(t+leak)))
        print('control %.5g %d loss %.5g TVmax %.5g center_shift %.6g sep %.7g radius %.7g ruler %s'%(m,n,L,tv,tie-O,sep,radius,success))
        print('receiver %.5g %d loss %.5g T %.10g leak %.9g Talt %.10g Tmax %.8g lifetime %.8g cost %s'%(m,n,L,t,leak,ta,scatter(O,O,W,L)[0],1/W,bound(t,ta+leak)))
if __name__=='__main__':
    for p in (0,np.pi/2):rival(p)
    for m in (.1,.05,.025,.0125):
        for n in (24,36,48):model(m,n)
    print("primary")
    for m in (.1,.05,.025,.0125):
        for r in (.5,1,2):
            print("ray",r)
            for n in (36,48):model(m,n,r)
