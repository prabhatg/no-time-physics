"""Boundary resolvent and independent finite truncation. Abelian transport and deletion."""
from flint import arb as R,ctx
import numpy as np
from math import exp, factorial, comb
from fractions import Fraction as F
from itertools import product
ctx.prec=120
a=R(1)/2
def G(z):
    return 2/((z+a*a-1+((z+1+a*a)**2-4*a*a).sqrt())*(1-a*a))
# Density in theta times d theta = 2a² sin²(theta)/(pi*(1-a²)*s).
def integral(n):
    out=[R(0)]*6
    h=R.pi()/n
    for i in range(n):
        t=h*(R(i).union(R(i+1)))
        s=1+a*a-2*a*t.cos()
        w=2*a*a*t.sin()**2*h/(R.pi()*(1-a*a)*s)
        for j,u in enumerate([1,s,s.sqrt(),1/(2+s),(-s.sqrt()).exp(),(-3*s.sqrt()).exp()]):
            out[j]+=w*u
    return out
for n in [4096,32768]:
    out=integral(n)
    assert out[0].contains(R(1)/3) and out[1].contains(R(1)/3)
    assert out[2]<R(1)/3 and (out[3]+R(1)/2).overlaps(G(R(2)))
    assert out[4] > R(-1).exp()/3 and out[5] > R(-3).exp()/3
    print(n,'mass s m z2 P1 P3 (continuum)',*[u.str(8) for u in out])
for z in (1,2):
    print('z',z,'G',G(R(z)).str(14),'equal-weight pole',(R(1)/z+R(1)/(3*(z+1))).str(14))
for n in (4,16,128):
    Q=np.eye(n,k=1)[:-1]-.5*np.eye(n)[:-1]
    s,v=np.linalg.eigh(Q.T@Q)
    w=v[0]**2/.75
    print('truncation',n,'zero %.10f next %.9f G2 %.12f P1 %.10f'%(w[0],s[1],sum(w/(2+s)),sum(w*np.exp(-np.sqrt(np.maximum(s,0))))))
# Exhaustive deletion check including both endpoints on a single marked line.
def read(bits):
    return sum((1+i+2*k)*bits[i]*bits[j]*bits[k]
               for i in range(len(bits)) for j in range(i+1,len(bits)) for k in range(j+1,len(bits)))
for p in (F(1,7),F(1,2),F(3,4)):
    val=sum(p**sum(b)*(1-p)**(10-sum(b))*read(b)/p**3 for b in product([0,1],repeat=10))
    assert val==read([1]*10)
    print('line p',p,'weighted triples',val)
for t in [8,4,2]:
    lam=32
    blank=exp(-lam*(1-exp(-t)*(1+t+t*t/2)))
    rsd=((1+9/t+18/t**2+6/t**3)/lam)**.5
    print('events',t,'blank %.7g RSD %.7f'%(blank,rsd))
    assert abs(sum(comb(j,3)**2*t**j/factorial(j)*exp(-t) for j in range(100))/(t**3/6)**2/lam-rsd**2)<1e-10
# Neutral and gauge covariance controls. Preserve intermediate segment products.
u,v=1j,-1
g,h,k=-1,1j,1
assert (k*v*h.conjugate())*(h*u*g.conjugate())==k*(v*u)*g.conjugate()
assert u*v!=1
print('composed transporter',u*v,'rebuilt identity',1)
# Inherited contact conventions
ell=R(6).sqrt()*105/400
print('quartic log coefficients',*(((c/ell).log()/(64*R.pi()**2)).str(9) for c in [1,2]))
