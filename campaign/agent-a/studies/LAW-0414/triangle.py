"""Rational tail constants and constructive independent-right example."""
from fractions import Fraction as Q
from math import factorial
from flint import arb,ctx
import numpy as np
from transfer import mu,spectra
ctx.prec=128
# Conservative ratio over the three table columns of LAW-0413.
from data import raw,err
def y(i,k,j):return Q(str(raw[i,j]))+k*5*Q(str(err[i,j]))
r=max(y(2,1,j)/y(4,-1,j)/100 for j in range(3))
assert r<Q('.02324')
s=arb('.071')
assert 1-(-s).exp()>3*arb(str(r))/(1+arb(str(r)))
c=arb(1)/3+arb(4)/21*((4*s).exp()-1)
assert c<arb(2)/5
print('maximum strange/bottom',r,'Rprime upper',round(float(c),8),'new ceiling',round(float((s*9/5).exp()),9))
assert (s*9/5).exp()<arb('1.137')
# Common left equilateral triangle plus up to three independent perpendicular directions.
R=4.
X=np.eye(3,6)*R
H=np.array([[1,-1,0],[1,1,-2],[1,1,1.]],float).T/np.sqrt([2.,6.,3.])
for y in spectra(mu):
    A=H@np.diag(y)@H.T
    assert np.min(A)>0
    W=np.log(A).T/(2*R)
    Y=np.hstack((W,np.diag(np.sqrt(R**2-(W*W).sum(1)))))
    K=np.exp(2*R*R-((X[:,None,:]-Y[None,:,:])**2).sum(2))
    assert np.max(abs(np.linalg.svd(K,compute_uv=False)[::-1]/y-1))<1e-8
    print('scaled positive target spectrum',*('%.7g'%a for a in np.linalg.svd(K,compute_uv=False)[::-1]))
# Family anomaly checks per left Weyl multiplet in sixths of Y (conjugate singlets).
n=np.array([6,3,3,2,1,1])
Y=np.array([1,-4,2,-3,6,0])
assert n@Y==n@(Y**3)==2*Y[0]+Y[1]+Y[2]==3*Y[0]+Y[3]==0
assert (3+1)%2==0 and 2-1-1==0
print('family perturbative coefficients zero, even number of weak doublets')
