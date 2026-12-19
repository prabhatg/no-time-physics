"""Static sourced Hessian. Imports parent quadratures and frozen rule."""
from tensor import GL,ch,pi,np,roots_legendre,eval_legendre
from stable import Cheb,regular
from layers import opt,evalWeights
from trace import form
from math import factorial,prod
g=pi/24
def moments(k,l):
    if k<l:return 0.
    return factorial(k)/(prod(range(k-l,0,-2))*prod(range(k+l+1,0,-2)))
def coefficients(x,l):
    start=max(l-2,l%2)
    weights=[(-1)**((k-l)//2)*(2*l+1)*(moments(k,l)-moments(k+2,l))/factorial(k+1)
             for k in range(start,start+48,2)]
    return np.polynomial.polynomial.polyval(x*x,weights)*x**start
def setup(n,L):
    t,w=GL(56)
    y=32*(1+ch.chebpts1(22))
    p=y[:,None]*t*t
    sinc=np.sinc(np.sqrt(p)/(2*pi))
    # cancellation-free (1-sinc²(x/2))/x²
    D=np.polynomial.polynomial.polyval(p,[2*(-1)**k/factorial(2*k+4) for k in range(25)])
    var=(sinc**2*(1-t**2)**2)@w/2
    path=(D*(4*t*t*(1-t*t)+(1-t*t)**2))@w
    mean=(2/3-var-y*path/2)/2
    f=ch.chebfit(y/32-1,var,16)
    d=ch.chebfit(y/32-1,mean,16)
    def reach(y):
        z=y/32-1
        R=4*pi*(-ch.chebval(z,d)+2*ch.chebval(z,f)+y/32*ch.chebval(z,ch.chebder(f)))
        M=-4*pi*((np.sinc(np.sqrt(y)[:,None]*t/pi)*(1-t*t))@w)
        return np.array([R,M])
    u,W=roots_legendre(n);s,w0=GL(n)
    s=np.r_[s,1.]
    m,B=roots_legendre(n+5)
    B/=2
    ls=range(L+1)
    Y=np.array([eval_legendre(l,m) for l in ls])
    def lens(v,H):
        r=v+(1-v)*s[:,None]
        A=(r+v*u)/2;C=(r-v*u)/2
        mu=(v+r*u)/(2*A)
        angle=-1+(1-v*v)/(2*A[-1]*C[-1])
        vol=pi*A*C*W
        vol[:-1]*=(1-v)*w0[:,None]
        z=H[:,None,None]*A
        V=-2*(vol[:-1]*A[:-1]*ch.chebval(z[:,:-1]**2/32-1,d)).sum((1,2))
        var=A[-1]**2*ch.chebval(z[:,-1]**2/32-1,f)
        cov=0.;amps=[]
        for l in ls:
            a=coefficients(z,l)
            h=a[:,-1]
            cov+=h*h[:,::-1]*eval_legendre(l,angle)/(2*(2*l+1))
            base=vol[:-1]*A[:-1]*eval_legendre(l,mu[:-1])
            amps.append((a[:,:-1]*base).sum((1,2))*1j**l)
        V+=(vol[-1]*(var+A[-1]*C[-1]*cov)).sum(1)
        p=H[:,None]*v*m/2
        J=-2*np.real(np.exp(-1j*p)*(np.array(amps).T@Y))
        F=form(p*p,p*p+(1-v*v)*H[:,None]**2/4)
        M=-amps[0].real+(np.cos(p)*J)@B
        return np.array([[V,.5*(J*J)@B],[M,g*(1-v*v)**2*((J*F)@B)]])
    return reach,lens
def table(n,L,d):
    reach,lens=setup(n,L)
    x=ch.chebpts1(d)
    v=np.sqrt((1+x)/2)
    H=8*v
    Z=np.array([lens(i,H) for i in v])
    Z[:,:,1,:]/=((1-v*v)**2)[:,None,None]
    C=ch.chebvander(x,d-1).T/d
    C[1:]*=2
    return reach,C@Z.transpose(1,2,0,3)@C.T
def reduce(R,raw):
    w=Cheb([.5,.5]);d=raw.shape[-1]
    out=[];errors=[]
    for case in raw:
        rad=[]
        for i in range(d):
            V,U=[Cheb(A[:,i]) for A in case]
            P=U;e1=Cheb([0])
            D=w*V+((1-3*w)*P+4*w*(1-w)*P.deriv())/(8*g)
            B,e2=divmod(D,1-w)
            C,e3=divmod(B-(1-w)*B(-1),w)
            errors.extend([abs(e.coef).sum() for e in (e1,e2,e3)])
            rad.append((C+4*w*C.deriv(),4*B(-1),B(1)))
        out.append(rad)
    hv=ch.chebpts1(d)
    error=abs(np.array([ch.chebval(hv,[b for _,_,b in row]) for row in out])*24-R(32+32*hv)).max()
    print('boundaries %.6g %.6g'%(max(errors),error),flush=True)
    assert max(max(errors),error)<1e-6
    return out
if __name__=='__main__':
    for i in [(16,15,13),(22,20,16),(26,25,19),(32,25,20),(34,26,23)]:
        print(i)
        try:reduce(*table(*i))
        except AssertionError:
            if i[0]!=16: raise
            print('failed')
