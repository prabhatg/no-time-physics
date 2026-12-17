from bound import *
import numpy as np
from math import lgamma,log
from scipy.special import logsumexp
N=A(10000);y=A('.02549897756');a=m/f
mu=A('6.1482222e15');root=f*f/m
out('Lambda_at_one ratio y_at_mu mass_at_mu',root,root/mu,mu/root,f*f/mu)
# One heavy block [[0,bX],[cX,M]]: product bc=M/Λ_eff in leading EFT.
# Exact physical gap requires |bc|f² = m * heavy singular value >= m M.
for lam in [root,mu,A(10**4)]:
    y2=lam/root
    p=lam**2*2*y2
    out('M y2 Pmin CWmin/H² scalarQuartic/tree_at_h1',lam,y2,p,8*p/(B*H),y2**2*f**4/(4*G**4))
# Replace a² X² by a² |Φ|⁴/f² in hard V₂ coefficient on a fixed background.
direct=-12*(a*y*N/B)**2/H
hard=-4*A(192)/9*(A('.36')**4/6)*(a*10**7)**2/(B**3*H)
out('linear N,D2 at own scales, quadratic tree ratios N,D2',direct,hard,direct*H*f*f/(4*G**4),hard*H*f*f/(4*G**4))
for cut in (1000,10000,100000,10**6,10**7):
    out('explicit Gaussian contraction cut, induced N,D2 over H²',cut,*(8*C*(cut/f)**2/B for C in (direct,hard)))
# fixed-background portal, IR tadpole and powers
out('S2 nominal effective scale, t_IR, linear ratio from free contraction',f/(3*a).sqrt().sqrt(),t:=(A('9059.32')/f)**2/B,18*(2*t)**2-48*(2*t)**3)
Gref=A(2)/3
for i in range(3):
    e=Gref+2*i
    k=2*pi*f*A('137.036')
    out('winding E/N g central gbox Primakoff rate ratio',i,e,abs(e-A('1.92'))/k,abs(e-A('1.92')+A(0,'.04'))/k,((e-A('1.92'))/(Gref-A('1.92')))**4)
# exact input Fisher under synthetic independent log measurements in the local coordinates
# (ln y2, ln Lambda, ln yN, ln D2). f and N held.
delta=A('.001991465')
u=N+delta
alpha=2*m*m/(u*u-m*m)
den=1+delta*(1+m*m/u**2)/(u-m*m/u)
J=np.array([[1.,-1.,0,0],[float(alpha/den),-float(alpha/den),float(2/den),0],[0.,0.,0.,1.]])
F=J.T@np.diag([10000.,400.,100.])@J
assert np.linalg.matrix_rank(F)==3 and np.max(abs(F@np.array([1.,1.,0,0])))<1e-10
print('Fisher rows')
for row in F:print(*['%.8g'%x for x in row])
print('eigen',*['%.8g'%x if abs(x)>1e-8 else 0 for x in np.linalg.eigvalsh(F)])
# Photon models, no measured solar counts. Absolute normalization fixed by the central neutral target.
def evidence(count,n):
    x,w=np.polynomial.legendre.leggauss(n)
    z=1.92+.04*x[:,None]; h=1+.2*x
    r=[]
    for e in [2/3,8/3,14/3]:
        L=3+4*h*((e-z)/(2/3-1.92))**4
        r.append(logsumexp(count*np.log(L)-L-lgamma(count+1)+np.log(w[:,None]*w/4)))
    return np.array(r)
for obs in (3,7,95):
    u=evidence(obs,48);v=evidence(obs,96)
    assert max(abs(u-v))<1e-10
    print('hypothetical k logZ0,1,2 logBF10,20',obs,*['%.10g'%e for e in (*v,*(v[1:]-v[0]))])
