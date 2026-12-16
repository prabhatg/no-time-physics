import numpy as np
from scipy.optimize import linprog
from read import *
import sympy as sp
x=sp.Symbol('x')
P=sp.prod(x+(1-x)*r for r in Q)
P=sp.expand(P)
h=sp.expand((1-x)*P)
slope=ar(F(257,16))
d0=(slope-sum(ar(h.coeff(x,i+1))*mom[i] for i in range(5)))/ar(h.coeff(x,0))
mm=[d0]+mom
def search(deg,low,slope,m):
    n=float(m*m)
    a=np.arange(8193)/8192
    f=a.copy()
    f[:-1]=a[:-1]/(1-a[:-1]);f[-1]=n
    b=f*np.maximum(1-f*(4 if low else 1)/n,0)
    if not low:b*=np.maximum(1-f*.45/n,0)**2
    cols=mm if slope else mom
    p=prod(a+(1-a)*float(r) for r in Q)
    if slope:p*=a
    A=np.stack([a**i for i in range(deg+1)],axis=1)
    sign=1 if low else -1
    c=np.array([float(j) for j in cols[:deg+1]])
    r=linprog(-sign*c,sign*A,sign*p*b,bounds=(None,None),method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    assert r.success
    return [int(round(y*1e7)) for y in r.x]
if __name__=='__main__':
    out("mm",*mm)
    for low,s in [(True,False),(True,True),(False,False),(False,True)]:
        w=search(4+int(s),low,s,F(199,100))
        print(low,s,w, sum(float(u)*v/1e7 for u,v in zip(mm if s else mom,w)))
