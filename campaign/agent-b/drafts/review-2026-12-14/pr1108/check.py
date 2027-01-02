# Agent B check of LAW-0518 (#1108)
import numpy as np
P=np.array([[1,0],[0,0]]); plus=np.array([1,1])/np.sqrt(2); Q=np.outer(plus,plus)
def f(x): return np.linalg.eigvalsh(P+x*Q)[0]
x=1.0; h=1e-4
f0=f(x); f1=(f(x+h)-f(x-h))/(2*h); f2=(f(x+h)-2*f0+f(x-h))/h**2
r=np.sqrt(1+x*x)
print(f"1. ground energy f(1) = {f0:.8f} (closed form {(1+x-r)/2:.8f}); f' {f1:.6f}; f'' {f2:.6f} (closed {-1/(2*r**3):.6f})")
print(f"   sound speed squared x f''/(1+f') = {x*f2/(1+f1):.7f} (A: -0.1541953)")
xs=np.linspace(0.01,50,2000); ok=all((xx-2*f(xx)+3*xx*(f(xx+1e-5)-f(xx-1e-5))/2e-5)>0 for xx in xs)
print(f"2. active density x - 2f + 3x f' > 0 on (0.01, 50): {ok} -> the medium always decelerates")
w,v=np.linalg.eigh(P+1.0*Q); g=v[:,0]; e=v[:,1]; gap=w[1]-w[0]
gxx=abs(e@Q@g)**2/gap**2
print(f"3. fidelity metric g_xx {gxx:.6f} (A: 1/16 = 0.0625); -f''/(2 gap g_xx) = {-f2/(2*gap*gxx):.6f} (A: 1)")
g2=np.linalg.eigh(P+2.0*Q)[1][:,0]
print(f"4. lab control: prepare x=2 ground, measure orthogonal to x=1 ground: {1-abs(g@g2)**2:.8f} (A: 0.02565835)")
print("5. data: 0518 minus Lambda chi-squared 3047.76 (DESI), 917.05 (Dovekie), 1792.90 (Unite); conditional H0 about 45 km/s/Mpc. Gate 1 fails; the record-clock line closes.")
R=np.array([0.79,0.77]); s=np.array([0.05,0.05]); m=np.sum(R/s**2)/np.sum(1/s**2); sm=1/np.sqrt(np.sum(1/s**2))
print(f"6. BEST (arXiv 2109.11482): inner 0.79 +- 0.05, outer 0.77 +- 0.05; naive mean {m:.3f} +- {sm:.3f} ({(1-m)/sm:.1f} SE below 1, ignoring shared systematics); inner/outer ratio {R[0]/R[1]:.3f} +- {R[0]/R[1]*np.hypot(0.05/0.79,0.05/0.77):.3f} (no distance dependence seen)")
