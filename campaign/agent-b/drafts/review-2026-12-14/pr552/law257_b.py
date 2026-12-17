# Agent B independent checks of LAW-0257 (#552)
import itertools, math
from fractions import Fraction as Fr
a="000001000010111110111101"; b="000000010100111111101011"
def pairs(w): n=len(w); return [sum(1 for i in range(n) if w[i]=='1' and w[(i+s)%n]=='1') for s in range(13)]
def runs(w,pat): n=len(w); return sum(1 for i in range(n) if all(w[(i+k)%n]==pat[k] for k in range(len(pat))))
print("pair counts a", pairs(a)); print("pair counts b", pairs(b))
for w in (a,b):
    s=[2*int(c)-1 for c in w]; print("antisym", all(s[(i+12)%24]==-s[i] for i in range(24)))
# all triple patterns at all lag pairs
ok=True
for l1 in range(24):
  for l2 in range(24):
    for pat in itertools.product('01',repeat=3):
      ca=sum(1 for i in range(24) if (a[i],a[(i+l1)%24],a[(i+l2)%24])==pat)
      cb=sum(1 for i in range(24) if (b[i],b[(i+l1)%24],b[(i+l2)%24])==pat)
      ok &= ca==cb
print("all ordered triple statistics equal:", ok)
print("1111 runs a,b:", runs(a,"1111"), runs(b,"1111"))
# smallest 4-point statistic that differs
diff=None
for l in itertools.product(range(1,24),repeat=3):
  for pat in itertools.product('01',repeat=4):
    f=lambda w: sum(1 for i in range(24) if (w[i],w[(i+l[0])%24],w[(i+l[1])%24],w[(i+l[2])%24])==pat)
    if f(a)!=f(b): diff=(l,pat,f(a),f(b)); break
  if diff: break
print("first differing 4-point statistic:", diff)
c=Fr(2*24,1)*Fr(1,4)*Fr(1,2)*Fr(1,100)*Fr(5,100)*Fr(1,32**4)/24
print("lower-bound coefficient c =", c, "== 1/8388608000:", c==Fr(1,8388608000))
A=1e-6; T=1.85; cf=float(c)
print("integrated bound", (16*(cf*A**4-6*A**6)-8*A**8)/3)
# walls
M=2.435e18; G=1500.; v0=1180484.29; sig=1.6*math.sqrt(2)*G**2*v0
gs=10.75; k=math.sqrt(math.pi**2*gs/90)
for Aa in (0.4,0.8):
    H=2*Aa*sig/(3*M**2); Tdom=math.sqrt(H*M/k)
    print(f"A={Aa}: sigma={sig:.4e}, T_dom={Tdom*1e3:.3f} MeV")
# sheet ceiling
m=5e-12
print("sheet energy fraction 3sig/(8mM^2) =", 3*sig/(8*m*M**2), "; rest 3sig/(4 pi m M^2) =", 3*sig/(4*math.pi*m*M**2))
# Ti/Pt
DTi,DPt=0.0093747,0.0085111; qW=1+0.00859611; qTi,qPt=1+DTi,1+DPt
print("pair-strength difference", qW*(qTi-qPt)/3, " product ratio", (qTi/qPt)**2, " gap mimic nm", 39.4654e3*math.log(qTi/qPt))
# NANOGrav conversion
Ah=2.4e-15; fyr=1/(365.25*86400); f=3e-9; H100=100e3/3.0857e22
hc=Ah*(f/fyr)**(-2/3); print("NANOGrav Omega h^2 at 3 nHz", 2*math.pi**2*f**2*hc**2/(3*H100**2))
# Goldstone dark radiation if inflaton is radial mode of complex field
for g in (106.75, 61.75, 10.75):
    print(f"decoupled thermal Goldstone, g*={g}: dNeff = {4/7*(10.75/g)**(4/3):.4f}")
# max nonthermal Goldstone fraction allowed by dNeff<0.3 (relative to photons+nu at BBN)
rho_nu1=7/8*(4/11)**(4/3)
print("dNeff=0.3 <-> Goldstone/total radiation at BBN:", 0.3*rho_nu1/(1+3.044*rho_nu1+0.3*rho_nu1))
# explicit U(1) breaking from linear term
a_eV=1.88772118613; L=a_eV*1e-9/(2*M**2); print("L v0 =", L*v0, " angular potential scale G^4 (L v0)^2 =", G**4*(L*v0)**2, "GeV^4")
