"""Explicit directional records, sphere average and frozen statistical summaries."""
import numpy as np
from scipy.stats import norm
from itertools import combinations
I=np.eye(3)
ports=np.array(list(I)+[(I[i]+s*I[j])/np.sqrt(2) for i,j in combinations(range(3),2) for s in [-1,1]])
Q=np.array([np.diag([1.,-1,0]),[ [0,1,0],[1,0,0],[0,0,0] ],np.diag([1.,1,0])])/np.sqrt(2)
for tag,w in [('axis',[1/3]*3+[0]*6),('equal',[1/9]*9),('tuned',[1/15]*3+[2/15]*6)]:
    X=np.einsum('pi,aij,pj->pa',ports,Q,ports)
    C=X.T@(np.diag(w)-np.outer(w,w))@X
    print(tag,'screen variances',*np.diag(C))
    if tag=='tuned':assert np.allclose(C,np.diag([2/15,2/15,2/45]))
# Independent sky quadrature projects triaxial and traceful sources.
for M in [np.diag([2.,-1.,-1.]),np.array([[1.,3.,2.],[3.,2.,-2.],[2.,-2.,4.]])]:
    s=np.sum((M-I*np.trace(M)/3)**2)
    a=b=0
    for u,wt in zip(*np.polynomial.legendre.leggauss(12)):
        for phi in np.arange(32)*np.pi/16:
            v=np.sqrt(1-u*u)
            n=np.array([v*np.cos(phi),v*np.sin(phi),u])
            P=I-np.outer(n,n)
            E=P@M@P
            a+=wt/64*np.sum((E-P*np.trace(E)/2)**2)
            b+=wt/64*np.trace(E)**2
    print('sky, shear and trace',a,b)
    assert np.allclose([a,b],[.4*s,2*s/15+4*np.trace(M)**2/9])
def score(name,y,s,der,x):
    m=1+der*x
    z=(m-y)/s
    print(name,'pred z lnBF Fisher upper95 power01',m,z,((1-y)**2-(m-y)**2)/(2*s*s),
          (der/s)**2,(y-1)/der+norm.ppf(.95)*s/abs(der),norm.cdf(abs(der*x)/s-norm.ppf(.99)))
    assert z < -5 or name=='additive'
score('Cassini',1+2.1e-5,2.3e-5,-2,.25)
for name,y,s,e in [('J0737',.999963,.000063,.087777023),('B1913',.9983,.0016,.617133)]:
    x=e*e
    t=x*(1+x/4)/(16*(1+73*x/24+37*x*x/96))
    score(name,y,s,-5/6+5*t/9,.25)
    score('additive',y,s,1/6+5*t/36,1)
    print('zero-trace fixed-orbit z',(1-y)/s)
# Separated response to a z-directed sinusoidal wave at axial angular phase beta
for beta in [0,np.pi/3,np.pi/2]:
    ff=(X.T@np.diag(np.array(w)*np.cos(beta*ports[:,2]*np.array([1]*3+[np.sqrt(2)]*6)))@X)[:2,:2]*7.5
    print('phase and shear gains',beta,*(round(v,9) for v in np.diag(ff)))
    assert np.allclose(ff,np.diag([.5*(1+np.cos(beta)),1]))
