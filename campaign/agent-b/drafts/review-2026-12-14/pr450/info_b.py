"""Agent B, LAW-0207 review. Independent recomputation of A's same-record duration/length thresholds (info/README.md), m = 1.99:
outcomes survive p = exp(-x), decay+ (1-p)(1+cos z)/2, decay- (1-p)(1-cos z)/2; x = Gamma tau, tau = T0 m/sqrt(m^2+P^2),
Gamma T0 = log 2, z = P L, L = .24. Hypotheses: tau or L raised by 25%. Necessary attempts N >= ceil(log .6 / log H), H the
Bhattacharyya affinity. Then the physical reading: the crossover momentum where the two costs are equal, and whether the
time/length split behaves like the two components of one conjugate (energy, momentum) pair. NUMERICAL (mpmath, 30 digits)."""
import mpmath as mp
mp.mp.dps=30
m=mp.mpf('1.99'); L=mp.mpf('.24')
def probs(x,z):
    p=mp.e**(-x); return [p,(1-p)*(1+mp.cos(z))/2,(1-p)*(1-mp.cos(z))/2]
def H(a,b): return sum(mp.sqrt(u*v) for u,v in zip(a,b))
def N(Hv): return int(mp.ceil(mp.log(mp.mpf('.6'))/mp.log(Hv)))
def costs(P):
    x=mp.log(2)*m/mp.sqrt(m*m+P*P); z=P*L
    base=probs(x,z); p=mp.e**(-x)
    It=x*x*p/(1-p); Il=z*z*(1-p)
    return It,Il,N(H(base,probs(mp.mpf('1.25')*x,z))),N(H(base,probs(x,mp.mpf('1.25')*z)))
print(" P | time info | length info | N time | N length   (A, m=1.99: P=1 .4472 .0266 171 2459; P=5 .2249 .3256 332 201; P=6 .1953 .4065 381 162; P=8 .1537 .5680 482 116)")
for P in (1,5,6,8):
    It,Il,Nt,Nl=costs(P); print("%2d | %.4f | %.4f | %5d | %5d"%(P,It,Il,Nt,Nl))
Pc=mp.findroot(lambda P: (lambda c: c[2]-c[3])(costs(P)) if False else (lambda c: mp.log(c[0]/c[1]))(costs(P)),3)
print("Fisher crossover (time info = length info): P = %s m, rapidity %s"%(mp.nstr(Pc/m,6),mp.nstr(mp.asinh(Pc/m),6)))
for P in mp.linspace(2,5,13):
    c=costs(P)
    if c[2]>=c[3]: print("first P on a 0.25 grid where length needs no more attempts than time: P = %s (N %d vs %d)"%(mp.nstr(P,4),c[2],c[3])); break
