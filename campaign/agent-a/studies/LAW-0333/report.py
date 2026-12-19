from pathlib import Path
import numpy as np
from scipy.stats import t
from fractions import Fraction as F
from sympy import Poly,symbols,Rational,integrate
def ci(y):
    return y.std(axis=0,ddof=1)*t.ppf(.975,len(y)-1)/np.sqrt(len(y))
def show(label,y):
    print(label,'mean',*np.round(y.mean(0),8),'half95',*np.round(ci(y),8))
p,r,l,q,m=[np.loadtxt(f+'.dat') for f in ['profiles','ranks','lines','quad','mass']]
for a,shape in zip([p,r,l,q,m],[(384,34),(48,8),(192,18),(72,28),(80,8)]):
    assert a.shape==shape and np.isfinite(a).all()
for n in (512,1024):
    y=r[(r[:,0]==n)&(r[:,2]==3)]
    show('ranks '+str(n),y[:,3:5])
    print('certificate errors',r[:,5].sum(),'max relabel',r[:,6:].max(),'largest RMSE',r[:,3:5].max())
    for L in (1.5,2,3):
        for z in (1,1.4):
            base=(p[:,0]==n)&(p[:,2]==L)&(p[:,3]==z)
            for oracle in (0,1):
                for s in (0,1):
                    y=p[base&(p[:,4]==s)&(p[:,5]==oracle)]
                    assert np.array_equal(y[:,1],np.arange(8))
                    a=y[:,[12,13,15,19,22,23,24,25,30,31,32]]
                    show(str((n,L,z,s,oracle)),a)
                    if n==1024 and L==3 and s and not oracle:
                        b=a.mean(0)
                        print('coefficient, RMS, locality, transfer',abs(b[:4]-[-1,-1,1,1])<.1,b[4:8]<.25,b[8]<.1,b[10]<.25)
                        show('improvement full minus shift',p[base&(p[:,4]==0)&(p[:,5]==0)][:,[22,30,32]]-y[:,[22,30,32]])
                        u=l[(l[:,0]==n)&(l[:,2]==L)&(l[:,3]==z)&(l[:,4]==s)]
                        show('composites pair, triple, small, color, median, factor',np.c_[u[:,[8,11,13,15,17]],u[:,17]/u[:,11]])
                        assert (u[:,17]>u[:,11]).all()
    g=m[(m[:,0]==n)&(m[:,2]==1),6]-m[(m[:,0]==n)&(m[:,2]==2),6]
    show('T gap '+str(n),g.reshape(-1,1))
    print('sign',n,sum(g>0))
print('Quadrature check')
for z in (1,1.4):
    a=q[(q[:,0]==256)&(q[:,1]==3)&(q[:,2]==1024)&(q[:,3]==z)&(q[:,4]==1)][0]
    print(z,a[[11,12,14,18,21,22,23,27]])
# Direct monomial integration on an ordered product of two intervals.
u,v=symbols('u v')
for h,ref in [(u+v-1,1099979),(u-v,866377)]:
    W=Poly((1+Rational(3,5)*h**2)**2,u,v)
    E=integrate(W.as_expr(),(u,0,1),(v,0,1))
    M=sum(a*b/((i+1)*(j+1)*(i+k+2)*(j+r+2)) for (i,j),a in W.terms() for (k,r),b in W.terms())/E**2
    assert M==Rational(ref,3932712)
    print('independent C2',M)
# Finite color-invariant countermodel from a negative binomial count. Test all lower
# marginals using the centered product, and compare against the shortcut formula.
from scipy.stats import nbinom
for row in l:
    nums=np.arange(500); terms=[]
    for f in row[5:8]:
        q=np.exp(-f);P=nbinom.pmf(nums,3,1-q);med=np.searchsorted(P.cumsum(),.5)
        S=np.sign(nums-med).astype(float);S[med]=-(S@P)/P[med]
        assert abs(S@P)<1e-12 and abs(S).max()<1+1e-10 and abs(P.sum()-1)<1e-12
        terms.append((P*S)@nums/3)
    assert np.isclose(np.prod(terms),row[16],rtol=2e-9,atol=1e-12)
print('Median diagonal tilt verified for all 192 spectra')
