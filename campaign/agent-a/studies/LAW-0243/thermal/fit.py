from heat import *
from scipy.optimize import brentq
import torque as tr
tor=tr.model(2e-5,.5)
def diff(m,dx):
    N=tor(0,dx)
    return tr.fit(N+tor(m/tr.hc,dx)/3)[1].sum()-tr.fit(N)[1].sum()
target=.1200/.02237
def crossing(model,value=target):
    def g(m):return run(model,m,step=.055,tol=3e-9)(140)-value
    return brentq(g,4.,8.,xtol=3e-6)
if __name__=='__main__':
    masses=[]
    for name in ['base','direct','high','low','smooth0.1','smooth0.25']:
        model=family(name)
        m=crossing(model)
        masses.append(m)
        f=run(model,m)
        assert abs(f(140)-target)<1e-4
        out(name,'fit meV, range um, ratio140/142/145, dchi gap0/-1/+1',m,tr.hc/m,f(140),f(142),f(145),*(diff(m,d) for d in [0,-1,1]))
    base=family('base')
    out('base crossing at lower and upper targets',crossing(base,5.18747),crossing(base,5.54599))
