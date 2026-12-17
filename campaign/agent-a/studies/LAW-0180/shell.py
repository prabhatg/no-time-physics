"""Isolate the one-photon degeneracy on an axis, then check independent matrices."""
from fractions import Fraction as F
import numpy as np
import sympy as s
from scipy.optimize import brentq
w=s.symbols('w')
# ω^2=y, y²−(16−2a)y+16a=0, a=sin²(k/2)
a=w*w*(16-w*w)/(16+2*w*w)
x=-2-w
u=s.cancel((x**3-4*x)/(x**2-2))
poly=s.factor(s.together(u*u-16*a*(1-a)))
print('u',u,'u^2-16a(1-a)',poly)
P=s.Poly(s.fraction(poly)[0],w)
print('isolation',s.intervals(P,eps=s.Rational(1,10**12)))
roots=[i for i,m in s.intervals(P,eps=s.Rational(1,10**12)) if i[0]>0 and i[1]<s.Rational(11,10)]
assert len(roots)==1
l,r=roots[0]
assert P.eval(l)*P.eval(r)<0 and P.count_roots(0,s.Rational(11,10))==2
al,ar=a.subs(w,l),a.subs(w,r)
assert 0<al<ar<1 and ar-al<s.Rational(1,10**9)
print('a bracket',al,ar,'w',float(l),'k',2*np.arcsin(np.sqrt(float(al))))
# Energies via the original portal matrix and 12 face corners.
b=np.roll(np.eye(4),-1,axis=0)-np.eye(4)
B=np.kron(np.eye(3),b)
L,U=np.linalg.eigh(B.T@B)
M=B@(U*np.sqrt(np.maximum(L,0)*(L>.01)))@U.T
def channel(t,ray):
    k=t*ray
    R=np.zeros((12,3),complex)
    for d in range(3):
        i,j=(d+1)%3,(d+2)%3
        R[4*d,i],R[4*d+1,j],R[4*d+2,i],R[4*d+3,j]=1,np.exp(1j*k[i]),-np.exp(1j*k[j]),-1
    lam,Q=np.linalg.eigh(M.T@(np.eye(12)-R@R.conj().T/4)@M)
    f=np.sqrt(lam[4:6])
    H=b.T@b
    H[0,0]-=2*np.linalg.norm(np.sin(k))
    en,O=np.linalg.eigh(H)
    # one chosen emitted polarization, unpolarized initial spin
    Z=np.exp(-1j*k/2)[:,None]*(R.conj().T@M@Q[:,4:6])*np.sqrt(2)/4
    Z=np.cos(k[:,None]/2)*Z
    # use midpoint convention for link Fourier phases
    weights=O[0,0]**2*np.sum(abs(Z)**2,axis=0)/(4*f)
    return en[0]+f,weights,f
for ray in (np.array([1.,0,0]),np.array([1.,.031,.013])):
    for i in range(2):
        fn=lambda t:channel(t,ray)[0][i]
        k=brentq(fn,.1,3.12,xtol=1e-14)
        deriv=(fn(k+1e-5)-fn(k-1e-5))/2e-5
        res,g,f=channel(k,ray)
        print('ray',ray,'mode',i,'k %.11f w %.11f slope %.9f weight %.10f'%(k,f[i],deriv,g[i]))
        assert abs(res[i])<1.e-11 and g[i]>.001 and deriv>.1
        if ray[1]==0:assert abs(f[i]-float(l))<1e-9
