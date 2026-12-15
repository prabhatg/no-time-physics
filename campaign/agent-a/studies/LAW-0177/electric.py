"""Four-event U(1) chain. Grid evaluator uses the entire conditional wave function."""
import numpy as np
from scipy.special import jv
from flint import arb as A, ctx
ctx.prec=160
def exact():
    # J1(1): alternating series
    a=A(1)/2
    s=a
    for j in range(1,24):
        a=-a/(4*j*(j+1))
        s+=a
    return s+A('0 +/- 1e-58')
def grid(k,theta,delta,N):
    t=np.arange(N)*2*np.pi/N
    n=np.fft.fftfreq(N,1/N)
    base=np.exp(1j*k*np.cos(t-delta))
    xprob=np.abs(np.fft.ifft(np.fft.fft(base)*np.exp(-2j*theta*n*n)))**2/N
    assert abs(xprob.sum()-1)<1e-12
    y,z=t[:,None],t[None,:]
    # Fourier labels conjugate to y,z and hence all three incoming electric fields.
    P=np.zeros((N,N))
    for x,p in zip(t,xprob):
        amp=np.exp(1j*k*(np.cos(y)-9*np.cos(z)-9*np.cos(x+z-y)))
        P+=p*abs(np.fft.fft2(amp)/N**2)**2
    assert abs(P.sum()-1)<1e-12
    Q=n[:,None]+2*n[None,:]
    return np.array([(P*Q**i).sum() for i in range(1,4)])
s=exact()
print('signed harmonic',s.str(24),'third',(-243*s/8).str(23))
for k,theta in [(.5,np.pi/4),(.5,0),(0,np.pi/4)]:
    for d in [-1,0,1]:
        mu=[0,203*k*k,-243*k**3*d*jv(1,2*k*np.sin(2*theta))]
        for N in (64,96):
            v=grid(k,theta,d*np.pi/2,N)
            print('k theta/pi sign grid',k,theta/np.pi,d,N,' '.join('%.10f'%(i if abs(i)>1e-10 else 0.) for i in v))
            assert max(abs(mu-v))<1e-8
# Reduced spectrum of one U(1) edge and any one-versus-two partition immediately after first face.
q=np.arange(-30,31)
p=jv(q,.5)**2
assert abs(p.sum()-1)<1e-14 and abs(p@q**2-.125)<1e-14
print('flux populations |n|=0..6',*[format(x,'.10g') for x in p[30:37]])
print('entropy %.12f purity %.12f total flux squared %.12f'%(-p@np.log(p),p@p,3*p@q**2))
