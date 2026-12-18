"""Weak de Sitter constant test. High precision finite polynomial and two flat-identical rivals."""
from histories import mu
from inverse import C,bd,six
import mpmath as m
from scipy.special import kv
import numpy as np
def evaluate(h0,precision):
    m.mp.dps=precision
    h=m.mpf(h0)
    D=m.sqrt(6)/4
    delta=h*h/(4*m.sqrt(m.pi/24))
    # integrate in y=sqrt(x) with q=delta*y and log(1+w)-w/(1+w)=q²/2
    def coeff(t,L):
        v=1
        for j in range(len(L)-1,0,-1):v=L[j-1]+t*v/j if j<len(L)-1 else L[j-1]+t*L[j]/j
        return v
    def row(y,L):
        if y<m.mpf('1e-22'):return L[0]
        q=delta*y
        z=q
        for _ in range(6):
            z-=(m.log1p(z)-z/(1+z)-q*q/2)*(1+z)**2/z
        J=(1+2*z-2*z*(1+z)*m.log1p(1/z))*q*(1+z)**2/z
        return J*m.exp(-y*y)*coeff(y*y,L)
    values=[]
    for rule in [bd,six,C]:
        L=[m.mpf(t if type(t)==int else t.str(70,radius=False)) for t in rule]
        I=m.quad(lambda y:row(y,L),[0,1,3,5,8,16],maxdegree=7)
        values.append((1-4*m.pi*delta*I/h**4)/(D*6*h*h))
    return np.array([float(t) for t in values])
for text in ['.01','.02','.05']:
    v=evaluate(text,52)
    y=evaluate(text,68)
    assert max(abs(v-y))<1e-8
    h=float(text)
    s,w=mu(.0625)
    l=2*np.sqrt(s)/h
    chord=1-np.sum(w/s**2*l**3*kv(3,l))/8
    cov=1/(1+2*h*h*(np.sqrt(6)/4+np.sqrt(6)/(2*np.pi)*np.log1p(.344043410837133/(2*h*h))))
    print('h, BD six fit over -6h², chordal covariant over -2h²',text,*['%.10g'%z for z in [*v,chord,cov]],flush=True)
