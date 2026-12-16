"""Agent B, LAW-0216 review: independent checks of the density threshold table and the intermediate-probe amplitudes."""
import mpmath as mp, sympy as sp
mp.mp.dps=20
# 1. p ~ r^3 is the Cauchy-Schwarz equality case of (int p/r^4)(int r^2/p) >= log^2(eps/a)
r,a,e=sp.symbols('r a e',positive=True)
p=4*r**3/(e**4-a**4)
print("p~r^3: product =",sp.simplify(sp.integrate(p/r**4,(r,a,e))*sp.integrate(r**2/p,(r,a,e))),"  (log(e/a))^2")
# 2. density threshold. alpha=r^2/eps^2, r^4 uniform on [a^4,eps^4], a=eps/2 -> alpha density 2al/(15/16) on [1/4,1]
k=mp.sqrt(2*mp.pi/3)
b=lambda z: z*mp.besselk(1,z) if z>0 else mp.mpf(1)    # E_Y exp(-s/Y) = b(2 sqrt s), Y unit exponential
def loss(x):
    g=lambda al,u: (1-2*b(2*mp.sqrt(x*al*u/k))+b(2*mp.sqrt(2*x*al*u/k)))*(2*al/(mp.mpf(15)/16))*2*mp.exp(-u*u)/mp.sqrt(mp.pi)
    return mp.quad(g,[0.25,1],[0,1,3,8])
Ea=mp.quad(lambda al: al*2*al/(mp.mpf(15)/16),[0.25,1])
slope=Ea/mp.sqrt(mp.pi)/k*2*mp.log(2)
print("E alpha =",Ea,"  small-x slope =",mp.nstr(slope,11),"  n/Q^2 ~",mp.nstr(16*slope**2,8),"/delta^2")
for d in ['.1','.01','.001']:
    x=mp.findroot(lambda x: loss(x)-mp.mpf(d), mp.mpf(d)/slope)
    print(f"loss {d}: x = {mp.nstr(x,8)}, n/Q^2 = 16/x^2 = {mp.nstr(16/x**2,8)}")
# 3. intermediate probe, unit mass, T=1, normalized by N
h=lambda s: mp.besselj(1,mp.sqrt(s))/mp.sqrt(s) if s>0 else mp.mpf(1)/2
S=lambda v: mp.sinc(mp.pi*v)
def amp(q):
    two=S(q)
    mixed=-4*mp.quad(lambda u: u*h(1-2*u)*S(2*q*u),[0,.5])
    inner=4*mp.quad(lambda u: mp.quad(lambda s: s*s*h(u*u-s*s)*h((1-u)**2-s*s)*S(2*q*s),[0,u]),[0,.5])
    return two+mixed+inner
A0=amp(0)
print("A[1]/N =",mp.nstr(A0,12)," J0(1) =",mp.nstr(mp.besselj(0,1),12),"  bound 143/192 =",mp.nstr(mp.mpf(143)/192,6))
for q in [0.95,1,1.05,2]: print(f"q={q}: normalized amplitude {mp.nstr(amp(q)/A0,9)}")
print("49/143 =",mp.nstr(mp.mpf(49)/143,7), " check 1/4+1/192 =",sp.Rational(1,4)+sp.Rational(1,192))
