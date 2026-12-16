"""Agent B, LAW-0206 review. Independent check of A's radiation-to-stress reconstruction (action.md).
Spectrum: weights 1 at t = 1/4, 1/16 at t = 1. Emission G(x) = Int (x-t)_+^{3/2} dnu.  Claimed identity:
  D_b(Q) = (5/2) Int_0^b G(x) dx/(x+Q)^{7/2} = Int [(b-t)/(b+Q)]^{5/2} dnu/(t+Q),  b = (upper gap)^2.
A = [D(Q)-D(R)]/(R-Q). Check the identity by direct quadrature of the left side, then the truncation table (max over
Q in {0,1/16,1/4,1,4,16} for D, and over unequal neighbouring pairs for A). NUMERICAL (mpmath)."""
import mpmath as mp
mp.mp.dps=30
nu=[(mp.mpf(1)/4,1),(mp.mpf(1),mp.mpf(1)/16)]
G=lambda x: sum(w*max(x-t,0)**mp.mpf(1.5) for t,w in nu)
D=lambda Q: sum(w/(t+Q) for t,w in nu)
Dbc=lambda Q,b: sum(w*((b-t)/(b+Q))**mp.mpf(2.5)/(t+Q) for t,w in nu)
Dbq=lambda Q,b: mp.mpf(5)/2*mp.quad(lambda x: G(x)/(x+Q)**mp.mpf(3.5),[mp.mpf(1)/4,1,b])
for Q,b in [(0,64),(mp.mpf(1)/4,256),(16,1024)]:
    print("identity Q=%s b=%s: quadrature %s closed %s"%(Q,b,mp.nstr(Dbq(Q,b),20),mp.nstr(Dbc(Q,b),20)))
Qs=[mp.mpf(0),mp.mpf(1)/16,mp.mpf(1)/4,1,4,16]
pairs=[(Qs[i],Qs[j]) for i in range(len(Qs)) for j in range(i+1,len(Qs))]
A=lambda f,Q,R: (f(Q)-f(R))/(R-Q)
print("gap | max D error | max A error over all 15 unequal pairs | A error on (1/4,1),(4,16) | 35W/(8b^2)/A tail bound")
for gp in (2,8,16,32,64):
    b=mp.mpf(gp)**2
    eD=max(1-Dbc(Q,b)/D(Q) for Q in Qs)
    eA=max(1-A(lambda q:Dbc(q,b),Q,R)/A(D,Q,R) for Q,R in pairs)
    e2=[1-A(lambda q:Dbc(q,b),Q,R)/A(D,Q,R) for Q,R in [(mp.mpf(1)/4,1),(4,16)]]
    tail=max((mp.mpf(35)*mp.mpf(17)/16/(8*b*b))/A(D,Q,R) for Q,R in pairs)
    print("%3d | %8.4f%% | %9.5f%% | %s | %s"%(gp,100*eD,100*eA,[mp.nstr(100*x,5) for x in e2],mp.nstr(100*tail,5)))
# A's adversarial pole: weight 16 at t = 17^2 is invisible below gap 16 and moves A(4,16)
nu2=nu+[(mp.mpf(289),16)]
D2=lambda Q: sum(w/(t+Q) for t,w in nu2)
print("hidden pole (16 at t=289): A(4,16) changes by %s%% (A: 1.177%%)"%mp.nstr(100*(A(D2,4,16)/A(D,4,16)-1),5))
