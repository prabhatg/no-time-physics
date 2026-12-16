"""Agent B, LAW-0201 review. Compare A's charged-visibility floor with the textbook lattice self-energy
of a static charge in Gaussian U(1): delta_m * a = (e^2/2) * G3(0), where G3(0)=int d^3k/(2pi)^3 1/sum_i 4 sin^2(k_i/2)
(Watson's integral, 0.2527310098...). Numerical quadrature plus mpmath closed form."""
import numpy as np, mpmath as mp
# closed form: G3(0) = W/6 with Watson W = (sqrt(6)/(32 pi^3)) Gamma(1/24)Gamma(5/24)Gamma(7/24)Gamma(11/24)
G=mp.sqrt(6)/(32*mp.pi**3)/6*mp.gamma(mp.mpf(1)/24)*mp.gamma(mp.mpf(5)/24)*mp.gamma(mp.mpf(7)/24)*mp.gamma(mp.mpf(11)/24)
n=128; k=(np.arange(n)+0.5)*2*np.pi/n
s=4*np.sin(k/2)**2; Gq=(1/(s[:,None,None]+s[None,:,None]+s[None,None,:])).mean()
print(f"G3(0) closed form = {mp.nstr(G,12)}   midpoint quadrature n=128: {Gq:.6f}")
for e2 in [1/8, 4*np.pi/137.036]:
    floorA=-0.25*np.log(1-3/8*(1-np.exp(-e2/32)))
    static=e2/2*float(G)
    print(f"e^2={e2:.5f}: A's lower bound aE >= {floorA:.6f};  straight static line a*dm = {static:.6f};  ratio {static/floorA:.1f}")
    for a in [2**-12]:
        print(f"   at a=2^-12: A floor {floorA/a:.3f}, static self-energy {static/a:.2f} (mass units)")
