# Agent B independent checks of LAW-0140 (PR #315 at 54b27695). Run: python3 -I h1_transfer.py
import sympy as sp
from fractions import Fraction as Fr
t,s,V,Z,N=sp.symbols('t s V Z N',positive=True)
R=sp.Rational
print('1) transfer from one potential: H = h(Z/V) + a0 ln^2(V)/2, L = V d2V + dV, R = Z d2Z + 2 dZ')
h=sp.Function('h'); a0=sp.symbols('a0')
H=h(Z/V)+a0*sp.log(V)**2/2
Lop=lambda F: V*sp.diff(F,V,2)+sp.diff(F,V); Rop=lambda F: Z*sp.diff(F,Z,2)+2*sp.diff(F,Z)
A=sp.simplify((V**2*Lop(Lop(H))).subs(Z,t*V)); B=sp.simplify((-V**2*Lop(Rop(H))).subs(Z,t*V)); C=sp.simplify((V**2*Rop(Rop(H))).subs(Z,t*V))
print('  A,B,C depend on V only through t:',all(sp.simplify(sp.diff(X,V))==0 for X in (A,B,C)))
print('  (t^2 B)\' + t A\' = 0 :',sp.simplify(sp.diff(t**2*B,t)+t*sp.diff(A,t))==0)
print('  A + 2tB + t^2 C - a0 = 0 :',sp.simplify(A+2*t*B+t**2*C-a0)==0)
print('2) any one-loop atom (1,s,s^2)/(1+st)^2 obeys both identities, so at one loop the transfer is automatic')
Aa,Ba,Ca=1/(1+s*t)**2,s/(1+s*t)**2,s**2/(1+s*t)**2
print('  transfer:',sp.simplify(sp.diff(t**2*Ba,t)+t*sp.diff(Aa,t))==0,' radial sum:',sp.simplify(Aa+2*t*Ba+t**2*Ca))
print('3) weak D4 profile from the charged spectrum, k=(N+1)/N')
k=(N+1)/N
Aw=6+8*N/(1+k*t)**2; Bw=8*N*k/(1+k*t)**2; Cw=8*N*k**2/(1+k*t)**2
print('  B(0)=-A\'(0)/2:',sp.simplify(Bw.subs(t,0)+sp.diff(Aw,t).subs(t,0)/2)==0,
      ' B(t) from mean of A:',sp.simplify(Bw-(sp.integrate(Aw.subs(t,s),(s,0,t))-t*Aw)/t**2)==0,
      ' int B = A(0)-A(inf):',sp.simplify(sp.integrate(Bw,(t,0,sp.oo))-(Aw.subs(t,0)-sp.limit(Aw,t,sp.oo))))
G=sp.simplify(Aw-Bw); print('  G = A-B =',sp.factor(G))
ts=sp.solve(sp.Eq(G,0),t); print('  zero t* =',[sp.simplify(x) for x in ts])
for n in (1,2,4,16,64):
    x=[sp.N(r.subs(N,n),12) for r in ts][0]; print(f'   N {n}: t* {x}  |Y|/f {sp.N(sp.sqrt(x),6)}  G(0) {G.subs({N:n,t:0})}  G(inf) {sp.limit(G.subs(N,n),t,sp.oo)}')
print('4) rival 1 at N=1: h = X(2X+9)/(X+3)^2, X=2t, shifts via K = D^2(D+1)h')
D=lambda f: t*sp.diff(f,t)
X=2*t; hr=X*(2*X+9)/(X+3)**2; K=D(D(D(hr)+hr))
dA=sp.simplify(K+D(K)); dB=sp.simplify(-sp.diff(K,t)); dC=sp.simplify((D(K)-K)/t**2)
A1,B1,C1=[sp.simplify(e.subs(N,1)) for e in (Aw,Bw,Cw)]
print('  origin weak',(A1.subs(t,0),B1.subs(t,0),C1.subs(t,0)),' rival',tuple(sp.limit(e,t,0) for e in (A1+dA,B1+dB,C1+dC)))
print('  dA+2t dB+t^2 dC = 0:',sp.simplify(dA+2*t*dB+t**2*dC)==0,'  transfer kept:',sp.simplify(sp.diff(t**2*dB,t)+t*sp.diff(dA,t))==0,
      '  dA(inf)=0:',sp.limit(dA,t,sp.oo)==0,'  int dB =',sp.simplify(sp.integrate(dB,(t,0,sp.oo))))
print('  rival A\'(0) =',sp.limit(sp.diff(A1+dA,t),t,0),' weak A\'(0) =',sp.diff(A1,t).subs(t,0),
      ' -> the slope of the photon profile at the origin is what decides the sign')
print('5) event odds at N=1 (exact)')
P=lambda a,b: Fr(int(b**2),int(a**2+b**2))
a0_,b0_=Fr(14),Fr(16); ah,bh=Fr(8),Fr(4)
pR0=P(14,16); pR1=Fr(16,80)
x=pR0*(1-pR1); y=(1-pR0)*pR1
print('  P(R|t=0)',pR0,' P(R|t=1/2)',pR1,' x/y',x/y,' conditional',x/(x+y),float(x/(x+y)))
print('  full coverage success, error, concordant:',x,y,1-x-y)
eta=sp.symbols('eta',positive=True)
thr=sp.solve(sp.Eq(eta*R(64,113)+eta*R(4,5)-1,0),eta)[0]
print('  Frechet bound min(x-y)=max(-min(b,c), a+d-1); strict preference needs eta >',thr,float(thr))
e=Fr(1,2); a,b,c,d=e*Fr(64,113),e*Fr(49,113),e*Fr(1,5),e*Fr(4,5)
print('  at eta=1/2: a+d-1 =',a+d-1,' min(b,c) =',min(b,c),' -> worst case x =',max(0,a+d+min(b,c)-1),', y =',min(b,c),' (all retained discordant pairs wrong)')
print('6) N=1 check of the LAW-0139 recoil numbers inside the LAW-0140 profile')
print('  A(0)',Aw.subs({N:1,t:0}),' B(0)',Bw.subs({N:1,t:0}),' = (N+1)/N * probe-diagonal 8 ->',2*8,'  G(0)',G.subs({N:1,t:0}))
