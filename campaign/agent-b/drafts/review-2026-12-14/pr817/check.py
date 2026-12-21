"""Agent B checks for LAW-0386 (#817). Independent code; mpmath, numpy."""
import mpmath as mp, numpy as np
mp.mp.dps=30
a,b,eps=mp.mpf(49)/16,mp.mpf(47)/16,mp.mpf(3)/10000
# 1. the rival: P(a + b cos t) sin(8t) sin(t) integrates to zero for every polynomial P of degree <= 6
mx=max(abs(mp.quad(lambda t:(a+b*mp.cos(t))**k*mp.sin(8*t)*mp.sin(t),[0,mp.pi])) for k in range(7))
mx7=abs(mp.quad(lambda t:(a+b*mp.cos(t))**7*mp.sin(8*t)*mp.sin(t),[0,mp.pi]))
print('1 max |moment| for degrees 0..6: %s; degree 7: %s'%(mp.nstr(mx,3),mp.nstr(mx7,6)))
def shift_closed(z):
    r=b/(z+a+mp.sqrt((z+a)**2-b**2)); return -mp.pi*eps*z**3*(1-z)*r**8
def shift_direct(z):
    # K(z) = int z H(s)/(z+s) ds; the added band term is eps s^2 (s+1) sin(8 theta), ds = -b sin(theta) d theta over theta from pi to 0
    f=lambda t: z*eps*(a+b*mp.cos(t))**2*(a+b*mp.cos(t)+1)*mp.sin(8*t)/(z+a+b*mp.cos(t))*b*mp.sin(t)
    return mp.quad(f,[0,mp.pi/4,mp.pi/2,3*mp.pi/4,mp.pi])
for z in (1,2):
    print('1 K_* - K_1 at z=%d: closed form %s, direct integral %s'%(z,mp.nstr(shift_closed(z),10),mp.nstr(shift_direct(z),10)))
# 2. detector positivity follows from state positivity: response = sum chi_i chi_j W_ij >= 0 for any positive W
rng=np.random.default_rng(817); worst=np.inf
for _ in range(2000):
    n=12; X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); W=X@X.conj().T
    chi=rng.normal(size=n)*np.exp(1j*rng.normal(size=n)); worst=min(worst,np.real(chi.conj()@W@chi))
print('2 smallest detector response over 2,000 random positive states and switchings: %.3g (never negative)'%worst)
# 3. Bayes factor from A's evidence log
print('3 Z5/Z6 = 0.00064172038/3.74783196e-06 = %.2f'%(0.00064172038/3.74783196e-06))
