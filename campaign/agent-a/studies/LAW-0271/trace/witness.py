"""Independent numerical construction. Replicate along z to obtain the 48 cube."""
import numpy as np
n=48;L=32;h=L/n
x=np.arange(n)
co=np.cos(2*np.pi*9*x/n)
r=.97164878911
omega=np.hypot(1,2*np.sin(9*np.pi/n)/h)
R=.2210400886*omega/2
V=(1-r**4)**2
B=.5-R-V
jump=2*np.arcsin(h*np.sqrt(B/8)*co/(2*r))
assert abs(jump.sum())<1e-12
ones=np.ones((n,n))
mask=np.indices((n,n))
k=2/h*np.hypot(*np.sin(np.pi*mask/n))
allk=np.unique(np.round(k,10))
def shell(a):
    return np.bincount(np.searchsorted(allk,np.round(k.ravel(),10)),weights=a.ravel(),minlength=len(allk))
def energy(q):return 16*abs(np.fft.fft2(q,norm='forward'))**2
def build(wave):
    phase=np.cumsum(jump)*wave
    z=r*np.exp(1j*phase)*ones
    u=np.sqrt(R/8)*co[:,None]
    v=np.sqrt(B/8)*co*(1-wave)
    p=(u+1j*v)*z/r
    q=(p*z.conj()).imag.mean()
    dz=z-np.roll(z,1,1)
    K=16*np.mean(abs(p)**2)
    D=16*np.mean(abs(dz/h)**2)
    T=2*D-2*K+4*V
    E=K+D+V
    momentum=(p.conj()*dz).real.mean()
    radial=energy((p*z.conj()).real/r)+energy((abs(z)**4-1)/4)
    angular=energy((p*z.conj()).imag/r)+energy(2*r*np.sin(np.angle(z*np.roll(z.conj(),1,1))/2)/h)
    j=np.sum(radial[k>0]/np.sqrt(1+k[k>0]**2))/E
    print('gradient',wave,'E J X','%.10f %.10f %.10f'%(E,j,T/E))
    assert abs(E-.5)<1e-12 and abs(momentum)<1e-12 and abs(q)<1e-12 and abs(j-.2210400886)<1e-12
    assert (T>0)==bool(wave)
    return np.r_[shell(radial),shell(angular)]
a=build(0);b=build(1)
assert np.max(abs(a-b))<1e-12
print('Equal radial and angular shell energies at 1e-12')
