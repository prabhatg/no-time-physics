from order import *
from scipy.linalg import toeplitz,cholesky,eigvalsh
from scipy.special import xlogy
from flint import arb,ctx
from scipy.integrate import quad
ctx.prec=160
qs=[.1,1.,2.,10.,100.]
def spectral(q):
    x=arb(str(q));z=x*x
    f=1-6/z*(1-4*(x/2).asinh()/(x*(z+4).sqrt()))
    assert f.rad()<arb('1e-35')
    a=quad(lambda y:1.5*(1-y*y)**2*q*q/(4+q*q*(1-y*y)),0,1,epsabs=1e-13,epsrel=1e-13)[0]
    assert abs(float(f)-a)<1e-12
    print('Q/m Arb F',q,f.str(21),'improved', (f+12*arb.pi()/100*z/(1+z)).str(17))
    return float(f)
def ent(w,h):
    X=toeplitz(np.fft.ifft(.5/w).real[:h]);P=toeplitz(np.fft.ifft(.5*w).real[:h])
    B=cholesky(X,lower=True)
    e=eigvalsh(B.T@P@B)
    assert e.min()>.25-1e-10
    u=(np.sqrt(e)-.5).clip(0)
    return np.sum(xlogy(1+u,1+u)-xlogy(u,u))
def ring(n,L=32.,m=1.):
    k=2*np.pi*np.fft.fftfreq(n)
    w=np.hypot(m,2*n/L*np.sin(k/2))
    spec=1.5*np.pi*m**4/w**5/L
    F=[spec@(q*q/(4*(w/m)**2+q*q)) for q in qs]
    s=[ent(w,n//2+j) for j in (0,1)]
    print('size c even odd F',n,fmt(spec.sum(),*s,*F))
    for t in (.3,.9,1.7):
        # two switches from coordinate covariance, vacuum work balances
        eps=.001;u=np.sqrt(w*w+2*eps*m*m)
        X=.5/w;X1=X*np.cos(u*t)**2+.5*w*(np.sin(u*t)/u)**2
        W=eps*m*m*(X-X1)
        beta=eps**2*m**4*(np.sin(u*t)/w/u)**2
        assert np.max(abs(W-w*beta))<2e-15
        # first order transition spectral weights per length
        wk=(spec*(4*w*w)**2/(12*np.pi))@((np.sin(w*t)/w)**2)/2
        print('time spectral work/e²/L exact/e²/L relative',t,fmt(wk,W.sum()/eps**2/L,W.sum()/(eps**2*L*wk)-1))
        if t==.9:
            b=beta[1];p=b/(1+b)
            print('pair n=1 occupancy click energy in delivered retained',fmt(b,p,2*w[1]*b,2*w[1]*p,2*w[1]*b*p))
    return [n,spec.sum(),*s,*F]
if __name__=='__main__':
    R=np.array([spectral(q) for q in qs])
    A=np.array([ring(2**i) for i in range(7,12)])
    save('ring.dat',A)
    print('c entropy even odd',fmt(*np.polyfit(np.log(A[-3:,0]),3*A[-3:,2:4],1)[0]))
    print('F errors finest',fmt(*(A[-1,4:]-R)))
