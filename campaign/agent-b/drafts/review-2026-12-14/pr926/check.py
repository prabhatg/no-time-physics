"""Agent B replay of LAW-0436 (#926) and of A's proposed LAW-0437 relation. Own code."""
from math import log2, comb
from scipy.stats import binom
from scipy.optimize import brentq
import sympy as sp
# 1. Program-memory bound: log2 D >= sum_m d2(q || s_m), q = b + (1-b)/N, s_m = b/m + (1-b)/N; accuracy = (1+b)/2
def d2(a,b):
    f=lambda x,y: 0 if x==0 else x*log2(x/y)
    return f(a,b)+f(1-a,1-b)
def chain(N,b): q=b+(1-b)/N; return sum(d2(q,b/m+(1-b)/N) for m in range(1,N+1))
b=brentq(lambda b: chain(4,b)-2.0,1e-9,1-1e-12)
print("== 1. N=4 senders, D=4 levels: largest bias %.6f, accuracy ceiling %.6f (A: .858102)"%(b,(1+b)/2))
print("   N=64 at 90%% accuracy: chain bound %.3f bits (A: 201.199)"%chain(64,0.8))
# 2. Trial designs
print("== 2. polarization order, 35 of 52, null p=1/2: size %.6f, power at .80 %.6f (A: .008767, .990140)"%(binom.sf(34,52,.5),binom.sf(34,52,.8)))
print("   four-port witness, 245 of 267: size at .87 %.6f, power at .95 %.6f (A: .009915, .99154)"%(binom.sf(244,267,.87),binom.sf(244,267,.95)))
# 3. A's LAW-0437 relation in the standard measurement-and-feedback model (hbar = 1):
#    Lindblad L = sqrt(k) sigma_z decoheres the two branches at Gamma = 2k; the record dy = 2 sqrt(k) <sigma> dt + dW
#    estimates sigma with white noise of intensity 1/(4k); feedback force (dF/2)*estimate gives momentum diffusion dVar(p)/dt = (dF/2)^2/(4k).
k,dF=sp.symbols('k Delta_F',positive=True)
Gamma=2*k; Dp=(dF/2)**2/(4*k)
print("== 3. Gamma * dVar(p)/dt =",sp.simplify(Gamma*Dp),"(A: Delta_F^2/8); independent of the gain k")
