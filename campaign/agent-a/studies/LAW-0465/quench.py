"""3D matched preparations, fixed periodic box. No Hubble damping or sink."""
from radial import *
from itertools import product
from scipy.ndimage import gaussian_filter,maximum_filter
def run(N,dt,label):
    W,B,D,n,h=state(xc)
    k,g=band(xc)
    L=3*2*pi/k
    dx=L/N
    # 3D Fourier sphere |mode|^2 = 9. Include one representative per pair.
    modes=np.array([v for v in product(range(-3,4),repeat=3) if sum(t*t for t in v)==9 and v>tuple(-j for j in v)])
    assert len(modes)==15
    phase=np.random.default_rng(465).uniform(-pi,pi,len(modes))*label
    coeff=np.zeros((N,)*3,complex)
    coeff[tuple(modes.T)]=np.exp(1j*phase)
    pattern=np.fft.ifftn(coeff).real*N**3*sqrt(2/len(modes))
    assert abs(pattern.mean())<1e-13 and abs((pattern**2).mean()-1)<1e-13
    u=np.full_like(pattern,sqrt(xc),dtype=complex)
    p=1j*sqrt(W)*u+.005*pattern
    def lap(u):
        b=-7.5*u
        for j in range(3):
            for s in [-1,1]:
                b+=4/3*np.roll(u,s,j)-np.roll(u,s*2,j)/12
        return b/dx**2
    def force(u):
        x=u.real**2+u.imag**2
        return lap(u)-(1.5+x*(-2+1.5*x))*u
    def measure(u,p):
        x=abs(u)**2
        E=.5*np.mean(abs(p)**2+x*(1+.5*(1-x)**2)-(u.conj()*lap(u)).real)
        charge=(u.conj()*p).imag
        assert abs(charge.mean()/n-1)<2.e-11
        q=gaussian_filter(charge,1/dx,mode='wrap')/n
        peaks=np.count_nonzero((q==maximum_filter(q,3,mode='wrap'))&(q>1.5))
        return E,np.std(q),np.mean(q**3),np.max(q),peaks
    E0=measure(u,p)[0]
    assert abs(E0-n*h-.005**2/2)<1.e-12
    out('N dt random, initial charge energy density',N,dt,label,n,E0)
    # fourth-order composition of velocity Verlet, reusing endpoint force
    r=1/(2-2**(1/3))
    parts=(dt*r,dt*(1-2*r),dt*r)
    f=force(u)
    err=0.
    for j in range(1,round(72/dt)+1):
        for tau in parts:
            p+=.5*tau*f
            u+=tau*p
            f=force(u)
            p+=.5*tau*f
        if j%round(3/dt)==0:
            E,s,t,maxq,peaks=measure(u,p)
            err=max(err,abs(E/E0-1))
            if j%round(12/dt)==0:out('time rms third peak',j*dt,s,t,maxq)
    assert err<.0005,err
    out('largest sampled relative energy drift',err)
if __name__=='__main__':
    for a in [0,1]:
        for N,dt in [(36,.15),(48,.125),(60,.1)]:run(N,dt,a)
