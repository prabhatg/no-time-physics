# Exploratory full positive-L comparison. Use same uniform finite B, no Omega cut on E.
from predict import *
import likelihood as lk
def integrate(n):
    x,w=roots_legendre(n)
    o=(1+x)/2
    E,D,*_=lk.solve(o/(1+R),0*o,True)
    out=[]
    for lo,hi in [(20,40),(15,45)]:
        loglike=lk.loss(E,D,6,2,lo,hi)
        out+=list(np.log([w@(density(1-o,tau)*np.exp(loglike))/2 for tau in [1,1.5,1.75]]))
    return np.array(out)
a=integrate(540);b0=integrate(920)
print('full E natural log joint evidence at early, central, late. B 20-40 then 15-45')
print(*['%.6f'%x for x in b0])
print('relative to U primary and wide boxes',*['%.6f'%x for x in b0+np.repeat([18.152970,18.915110],3)])
assert max(abs(a-b0))<.002
print('max error <.002')
