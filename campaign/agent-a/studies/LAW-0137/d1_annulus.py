# Agent B independent check of LAW-0136 annulus.md: J, closed sum, kernel expansion, R(r), monotonicity
import mpmath as mp
mp.mp.dps=40
def th(n,z,tau,d=0):   # period-one theta: theta_n(z|i tau) = jtheta(n, pi z, q), q=exp(-pi tau)
    q=mp.exp(-mp.pi*tau)
    return mp.jtheta(n,mp.pi*z,q,d)*mp.pi**d
def J(tau):
    C4=th(4,0,tau,2)/(4*th(4,0,tau))-th(1,0,tau,3)/(12*th(1,0,tau,1))
    return mp.mpf(1)/3+tau**2*C4/mp.pi**2
def so(n): return sum(d for d in range(1,n+1,2) if n%d==0)
def closed(tau,nmax=400):
    Q=mp.exp(-2*mp.pi/tau); return 4*sum(so(n)*Q**n for n in range(1,nmax))
print('J-1/2 vs closed odd-divisor sum, and vs large-tau tau^2/12-1/6:')
for tau in (0.3,0.5,1,2,5,10):
    tau=mp.mpf(tau); a=J(tau)-mp.mpf(1)/2
    print(f'  tau={float(tau):5}: J-1/2={mp.nstr(a,15)}  closed={mp.nstr(closed(tau,2000 if tau>4 else 400),15)}  tau^2/12-1/6={mp.nstr(tau**2/12-mp.mpf(1)/6,10)}')
# kernel expansion check: K(b1,b2) = b1 b2 [1 + 2 th4((z1+z2)/2)^2 th1((z1-z2)/2)^2/(th4(0)^2 th1(z1) th1(z2))]
def Kker(b1,b2,tau):
    z1=1j*tau*mp.atan(b1)/mp.pi; z2=1j*tau*mp.atan(b2)/mp.pi
    fr=2*th(4,(z1+z2)/2,tau)**2*th(1,(z1-z2)/2,tau)**2/(th(4,0,tau)**2*th(1,z1,tau)*th(1,z2,tau))
    return b1*b2*(1+fr)
mp.mp.dps=60
for tau in (mp.mpf('0.7'),mp.mpf(2)):
    for (u,v) in ((1,2),(3,1),(2,-1)):
        eps=mp.mpf('1e-8'); b1,b2=u*eps,v*eps
        quart=(mp.re(Kker(b1,b2,tau))-(b1**2+b2**2)/2)/(b1**2-b2**2)**2
        print(f'  tau={float(tau)} ratio ({u},{v}): quartic coeff {mp.nstr(quart,12)}  vs -J/2 {mp.nstr(-J(tau)/2,12)}')
mp.mp.dps=30
# R(r): integral and Bessel sum
def h(t): return 12*(J(t)-mp.mpf(1)/2)/t**2 if t>0.05 else 12*closed(t,50)/t**2
def R_int(r): return mp.quad(lambda x: x*mp.exp(-x)*h(x/r),[0,1,5,20,80])
def R_bes(r,nmax=4000): return 96*r**2*mp.nsum(lambda n: so(int(n))*mp.besselk(0,2*mp.sqrt(2*mp.pi*r*n)),[1,nmax])
for r in (0.01,0.1,1,4):
    r=mp.mpf(r); a=R_int(r); b=R_bes(r, 20000 if r<0.05 else 3000)
    print(f'  R({float(r)}) integral {mp.nstr(a,10)}  Bessel {mp.nstr(b,10)}')
print('  doubling-mass ratio R(4)/(16 R(1)) =',mp.nstr(R_int(4)/(16*R_int(1)),6))
hs=[h(mp.mpf(t)/10) for t in range(1,200)]
print('  h increasing on tau=0.1..19.9 grid:',all(hs[i]<hs[i+1] for i in range(len(hs)-1)),' h(0.1),h(19.9)=',mp.nstr(hs[0],5),mp.nstr(hs[-1],8))
x=mp.mpf(1)/23
print('  derivative bound value:',mp.nstr(24*mp.mpf(22)/7*(x*(1+4*x+x**2)/(1-x)**4-6*x**2),8),'  e^-pi < 1/23:',mp.exp(-mp.pi)<x)
print('  true max 24 pi sum n so(n) e^{-pi n}:',mp.nstr(24*mp.pi*sum(n*so(n)*mp.exp(-mp.pi*n) for n in range(1,60)),8))
# light-sector check
import sympy as sp
X,Y=sp.symbols('x y')
f=X/sp.sinh(X)*Y/sp.sinh(Y)-X/sp.tanh(X)*Y/sp.tanh(Y)
t=sp.symbols('t'); s=sp.expand(sp.series(f.subs({X:t*X,Y:t*Y}),t,0,5).removeO())
print('  light-sector quartic:',sp.factor(s.coeff(t,4)),'  (x^2-y^2)^2/24 ->',sp.simplify(s.coeff(t,4)-(X**2-Y**2)**2/24)==0)
q=sp.symbols('q',positive=True); al=q**2/(4*sp.pi)
print('  q^4/(48 pi^2) == alpha^2/3 :',sp.simplify(q**4/(48*sp.pi**2)-al**2/3)==0)
