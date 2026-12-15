"""Agent B, LAW-0200 review. Independent checks (numerical unless stated).
(1) Z=2B coefficient identity: 2(1-2u)^2 + 8u(1-u) = 2 (exact polynomial; the content is an N=2 hypermultiplet).
(2) A's frame coefficients on the elementary stencil, BZ average per site, mass 1, pitch a=2pi/W:
    B = <(1-v3^2)(4X^2+2)/(8X^3)>, A = 5<V^2 v3^2/(16X^5)>, V=2(f2-f1).  Einstein needs B/A = -1.
    Also the UV scaling of A and B, to show the ratio is a cutoff-scale (regulator) quantity."""
import numpy as np, sympy as sp
u=sp.symbols('u'); print("(1) 2(1-2u)^2+8u(1-u) =",sp.expand(2*(1-2*u)**2+8*u*(1-u)))
def coeffs(W,n=96):
    a=2*np.pi/W; t=(np.arange(n)+0.5)*2*np.pi/n-np.pi
    T1,T2,T3=np.meshgrid(t,t,t,indexing='ij')
    f=lambda s:4*np.sin(s/2)**2/a**2
    X=np.sqrt(1+f(T1)+f(T2)+f(T3)); v3=np.sin(T3)/(a*X); V=2*(f(T2)-f(T1))
    B=((1-v3**2)*(4*X**2+2)/(8*X**3)).mean(); A=(5*V**2*v3**2/(16*X**5)).mean()
    return A,B
print("(2)  W      A          B         B/A     A*a^2    B*a^2")
for W in [8,16,32,64,128,256]:
    A,B=coeffs(W); a=2*np.pi/W
    print(f"   {W:4d} {A:10.4f} {B:10.4f} {B/A:8.3f} {A*a*a:8.4f} {B*a*a:8.4f}")
