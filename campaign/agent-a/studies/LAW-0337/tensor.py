"""Mean spacelike shear. Dimensionless distances T=1 inside the lens solver."""
import numpy as np
from scipy.special import roots_legendre, eval_legendre, lpmv, factorial2
from numpy.polynomial import chebyshev as ch
pi=np.pi
def GL(n):
    x,w=roots_legendre(n)
    return (x+1)/2,w/2
def coeff(y,l):
    # integral j_l(t sqrt(y))/(t sqrt(y))^2 dt with (2l+1) and phase omitted
    v=0.
    for k in reversed(range(25)):
        v=1/(2*k+l-1)-v*y/(2*(k+1)*(2*k+2*l+3))
    return y**((l-2)/2)*v/factorial2(2*l-1)
def setup(n,L):
    t,w=GL(40)
    y=32*(1+ch.chebpts1(22))
    p=y[:,None]*t**2
    sinc=np.sinc(np.sqrt(p)/(2*pi))
    D=np.where(p<1e-5,1/12-p/360+p**2/20160,(1-sinc*sinc)/p)
    var=(sinc**2*(1-t**2)**2)@w/4
    path=(D*(4*t*t*(1-t*t)+(1-t*t)**2/2))@w
    mean=(2/3-var-y*path/2)/2
    a=ch.chebfit(y/32-1,var,16)
    b=ch.chebfit(y/32-1,mean,16)
    def reach(y):
        z=y/32-1
        return 4*pi*(-ch.chebval(z,b)+2*ch.chebval(z,a)+y/32*ch.chebval(z,ch.chebder(a)))
    # Include the degenerate ellipsoid a+b=1 for the delta function.
    u,W=roots_legendre(n);s,w=GL(n)
    s=np.r_[s,1.]
    m,B=roots_legendre(n+4)
    lvals=range(2,L+1)
    Y=[lpmv(2,l,m) for l in lvals]
    def lens(v,H):
        r=v+(1-v)*s[:,None]
        A=(r+v*u)/2;C=(r-v*u)/2
        mu=(v+r*u)/(2*A)
        angle=-1+(r[-1]**2-v*v)/(2*A[-1]*C[-1])
        vol=pi*A*C*W
        vol[:-1]*=(1-v)*w[:,None]
        z=(H[:,None,None]*A)**2
        d2=ch.chebval(z[:,:-1]/32-1,b)
        V2=-2*(vol[:-1]*A[:-1]*d2).sum((1,2))
        var=A[-1]**2*ch.chebval(z[:,-1]/32-1,a)
        cov=0.;amplitudes=[]
        for l in lvals:
            g=coeff(z,l)
            h=g[:,-1]
            N=(l-1)*l*(l+1)*(l+2)/(2*(2*l+1))
            cov+=N*h*h[:,::-1]*eval_legendre(l,angle)/2
            basis=vol[:-1]*A[:-1]*eval_legendre(l,mu[:-1])
            amplitudes.append((g[:,:-1]*basis).sum((1,2))*(1j)**(l-2))
        V2+=(vol[-1]*(var+A[-1]*C[-1]*cov)).sum(1)
        wave=np.array(amplitudes).T@np.array(Y)
        V11=(np.real(np.exp(-.5j*H[:,None]*v*m)*wave)**2)@B/2
        return V2,V11
    return reach,lens
def table(n,L,d):
    reach,lens=setup(n,L)
    x=ch.chebpts1(d)
    v=np.sqrt((1+x)/2)
    H=8*v
    Z=np.array([lens(i,H) for i in v])
    C=ch.chebvander(x,d-1).T/d
    C[1:]*=2
    return reach,[C@A@C.T for A in Z.transpose(1,0,2)]
def calc(n,L,d,N,densities):
    reach,co=table(n,L,d)
    v,w=GL(N)
    rho=np.array(densities)[:,None,None]
    t=v[:,None]
    wgt=w[:,None]*w*(1-t)*t**3
    area=4*pi*v**2
    z=rho*pi/24*t**4*(1-v**2)**2
    e=np.exp(-z)
    dw=e*(-10+25*z-12*z**2+4*z**3/3)
    dd=e*(35-49*z+16*z*z-4*z**3/3)
    rows=[]
    for q in [0,1,2,4,8]:
        R=reach((t*q)**2)
        V,U=[ch.chebgrid2d(2*v*v-1,(v*q)**2/32-1,X).T for X in co]
        # Independent convolution of ball volumes
        exact=2*np.sum(w*(1-v)**3*4*pi/3*v**3*reach((q*v)**2))
        err=abs((V[-1]@ (w*area))-2*np.sum(w*(1-v)**3*4*pi/3*v**3*reach((q*v*v[-1])**2)))
        assert abs(exact-(V[-1]@(w*area)))<.002
        assert err<1e-9,err
        if not q:
            # Shear moves the coordinate arguments even for constant strain.
            g=pi/24
            # V0=g(1-r²)^2. phase averaged over cos², and <P²>=4/15.
            assert np.max(abs(V-g*(-4*(1-v*v)*v**2/3+8*v**4/15)))<2e-11
            assert np.max(abs(U-16*g*g*(1-v**2)**2*v**4*2/15))<2e-11
        f=dw*rho*t**4*V+dd*rho**2*t**8*U/2
        integrand=np.sum(wgt*area*f,axis=2)+(wgt*R).sum(1)
        out=-4/np.sqrt(6)*np.array(densities)**1.5*integrand.sum(axis=1)
        rows.append(out/(-q*q/2 if q else 1))
    return np.array(rows).T
if __name__=='__main__':
    densities=[1,16,256,4096,65536]
    for args in [(16,14,13,180),(22,19,17,300)]:
        A=calc(*args,densities)
        print('n L d N',*args,'rho null q1 q2 q4 q8',flush=True)
        for r,line in zip(densities,A):print(r,*['%.10g'%i for i in line],flush=True)
        if args[0]==16:P=A
    print('max diff',abs(P-A).max())
