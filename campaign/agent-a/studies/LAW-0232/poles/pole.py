import numpy as np
from scipy.special import ndtri
from scipy.stats import multivariate_normal as mvn
from fractions import Fraction as F
from math import ceil
q=np.array([.1,1,4,9,16,25,64,100,400])
s,t=13.1779289617,13.4100382829
C=.01*np.array([[1,.3],[.3,1]])
W=np.linalg.inv(C)
P=np.array([[1.,0.],[2,2]])
U=np.array([[1.,0.],[4/3,1.]])
delta=3+ndtri(.90)
def show(*xs):return ' '.join('%.8g'%x for x in xs)
def evidence(X,y,prior):
    G=X.T@X*prior**2
    _,det=np.linalg.slogdet(np.eye(len(G))+G)
    z=prior*X.T@y
    val=(z@np.linalg.solve(np.eye(len(G))+G,z)-det)/2
    direct=mvn.logpdf(y,cov=np.eye(len(y))+prior**2*(X@X.T))-mvn.logpdf(y,cov=np.eye(len(y)))
    assert abs(val-direct)<1e-8
    return val/np.log(10)
def scan(ell):
    A=np.sinc(ell*np.sqrt(q)/np.pi)
    x=A*q/(q+s)
    y=A*q/(q+t)
    Z=np.column_stack((x,y))
    H=Z.T@Z
    I=np.kron(H,P.T@W@P)
    print('half width, gram(ss st tt), corr, condition F',show(ell,H[0,0],H[0,1],H[1,1],H[0,1]/np.sqrt(H[0,0]*H[1,1]),np.linalg.cond(I)))
    if ell==.1:
        print('ab fisher two poles per retained sweep')
        for row in I:print(show(*row))
    M=np.kron(Z,np.linalg.solve(np.linalg.cholesky(C),U))
    assert np.allclose(np.kron(Z,P).T@np.kron(np.eye(len(q)),W)@np.kron(Z,P),I)
    for test,amp in [(0,.10),(1,.06)]:
        for extra in ['none','doublet','offset','slope','pole drift']:
            R=M[:,:2]
            if extra=='doublet':R=M
            if extra=='offset':R=np.column_stack((R,np.kron(A[:,None],np.linalg.solve(np.linalg.cholesky(C),np.eye(2)))))
            if extra=='slope':R=np.column_stack((R,np.kron((A*q/100)[:,None],np.linalg.solve(np.linalg.cholesky(C),np.eye(2)))))
            if extra=='pole drift':R=np.column_stack((R,np.kron((-x*s/(q+s))[:,None],np.linalg.solve(np.linalg.cholesky(C),np.eye(2)))))
            v=R[:,test]
            B=np.delete(R,test,axis=1)
            w=v-B@np.linalg.lstsq(B,v,rcond=None)[0]
            info=w@w
            assert np.isclose(info,1/np.linalg.inv(R.T@R)[test,test],rtol=1e-7)
            n=5*ceil(delta**2/(amp*amp*info*4))
            assert amp*np.sqrt(n*.8*info)>=delta>amp*np.sqrt((n-5)*.8*info)
            print('tensor' if not test else 'scalar',extra,show(info),n,n*len(q))
    if ell!=.1:return
    X=M[:,:2]*np.sqrt(160)
    for truth in [[.1,.06],[.1,0],[0,0]]:
        for prior in [.05,.2,.8]:
            r=X@truth
            v=[evidence(X[:,inds],r,prior) for inds in [[0],[1],[0,1]]]
            print('log10 BF/Einstein',truth,prior,show(*v))
for ell in [0,.1,.3]:scan(ell)
# Exact common scale response rival. Fractions for each field ratio, any common aperture.
for h in [F(0),F('.06')]:
    a=F('.1')
    for z in map(lambda u:F(str(u)),q):
        b=F('13.1779289617')
        m=z/(z+b)
        gain=1+a*m
        shift=b/(1+a)
        scalar=(a/3+h)/(1+a)
        assert gain*(1+scalar*z/(z+shift))==1+(4*a/3+h)*m
    print('common response rival mass squared, slow residue',show(shift,scalar))
