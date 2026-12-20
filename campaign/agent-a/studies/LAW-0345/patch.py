from math import pi,sqrt,fsum
import numpy as np
from scipy.special import roots_legendre

def pair(q,n):
    nodes,w=roots_legendre(n)
    v=(1+nodes)/2
    co=4*pi/(3*q**4)
    end=100/co
    edges=[0.,1.e-6,1.e-4,.01,.1,1.,4.,20.,50.]
    while edges[-1]*3<end:
        edges.append(3*edges[-1])
    edges.append(end)
    j,k=[],[]
    for l,h in zip(edges,edges[1:]):
        x=l+(h-l)*v
        r=np.exp(-x)
        a=r/(2-r+2*np.sqrt(-np.expm1(-x)))
        # w' = a (1-v^2) in the inner conformal-radius integral.
        vals=(v*v*w)[None,:]*np.sqrt(1-a[:,None]**2*(1-v*v))
        g=2*pi*(1+a)**2*np.sum(vals,axis=1)
        y=co*(x+np.expm1(-x))
        rho=g*np.exp(-y)*w*(h-l)/(2*q**4)
        j.extend(rho*(1-9*y+8*y**2-4*y**3/3))
        k.extend(rho*(1-19*y+33*y**2-40*y**3/3+4*y**4/3))
    c=4/sqrt(6)/(6*q*q)
    return np.array([c*(1-fsum(j)),2*c*fsum(k)])

print('q row derivative source refinement_error difference_to_display')
for q,r,f in [(3.0406384306,.02727778416,.003474815228),
              (8,None,None),
              (21.284469014,.0006007464678,4.495111213e-8),
              (22.804788230,.0005233216449,2.971524938e-8),
              (24.325107445,.0004599536356,2.017530569e-8),
              (sqrt(6)*10,.0004535995358,1.935067839e-8),
              (sqrt(6)/.3,.004075457229,1.399480652e-5)]:
    p=pair(q,96)
    a,b=p
    d=max(abs(p-pair(q,48)))
    delta=max(abs(p-[r,f])) if r else None
    print(*(f'{z:.12g}' for z in [q,a,b,2*a-b]),f'{d:.2e}',f'{delta:.2e}' if r else '-')
    assert d<1e-11 and (r is None or delta<1e-10) and 2*a-b>0
