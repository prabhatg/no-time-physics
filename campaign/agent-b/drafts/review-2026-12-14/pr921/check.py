"""Agent B replay of LAW-0434 (#921): own illustration of Delta_n = n Delta_1 for a nonexpansive map, and of finite-range masking."""
import numpy as np
# T(x) = x - arctan(x): derivative 1 - 1/(1+x^2) in [0,1], so T is nonexpansive on the whole line; Delta_1 = sup|f(x)-f(y)| = pi.
T=lambda x: x-np.arctan(x)
def Delta(n,xs):
    d=xs.copy()
    for _ in range(n): d=T(d)
    b=d-xs
    return b.max()-b.min()
wide=np.concatenate([-np.logspace(-3,9,4000),np.logspace(-3,9,4000)])
narrow=np.linspace(-2,2,4001)
for n in (1,2,8,128):
    print("== n=%3d: spread over a very wide range %.4f (n*pi=%.4f); over the fixed range [-2,2] %.4f"%(n,Delta(n,wide),n*np.pi,Delta(n,narrow)))
# telescoping: Delta_n <= n Delta_1 holds for any map, nonexpansive or not
print("   the upper bound Delta_n <= n Delta_1 is a telescoping sum; equality needs the full label range, as A states")
