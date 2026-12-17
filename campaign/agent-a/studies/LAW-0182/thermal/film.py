"""Static response and thermal photons on a slab with fixed tangential boundary links."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import pi
from scipy.special import zeta
m=.1
K=1/(np.cosh(8*np.arcsinh(m/2))-1)
def normal(W):
    return 4*np.sin(pi*np.arange(1,W)/(2*W))**2
def check(W,ky,kz):
    # curl energy in midpoint conventions. X on W normal links, Y and Z on W-1 planes.
    y,z=2*np.sin(np.array([ky,kz])/2)
    D=np.diff(np.eye(W+1)[:,1:-1],axis=0)
    A,B=np.eye(W),np.eye(W-1)
    C=np.block([[-y*A,D,0*D],[-z*A,0*D,D],[0*D.T,-z*B,y*B]])
    g=np.vstack([D,y*B,z*B])
    assert np.max(abs(C@g))<1e-12
    expected=np.sort(np.r_[np.zeros(W-1),y*y+z*z,np.repeat(y*y+z*z+normal(W),2)])
    assert np.max(abs(expected-np.linalg.eigvalsh(C.T@C)))<1e-12
def bose(q,nt):
    w=2*np.arcsinh(np.sqrt(q)/2)
    return w/np.expm1(nt*w)
def heat(W,nt,N=48,L=0):
    if L:
        k=2*pi*np.arange(L)/L
        a=np.ones(L)/L
    else:
        k,a=leggauss(N)
        k=(k+1)*pi/2
        a=a/2
    d=4*np.sin(k/2)**2
    d=d[:,None]+d
    p=np.outer(a,a)
    nz=d>0
    tem=p[nz]@bose(d[nz],nt)
    high=sum(np.sum(p*bose(d+n,nt)) for n in normal(W))*2
    return tem,tem+high
def geometry(W,L,nt):
    nu=normal(W)[0]
    gap=2*np.arcsinh(np.sqrt(nu)/2)
    q=4*np.sin(pi/L)**2
    tem=2*np.arcsinh(np.sqrt(q)/2)
    rival=2*np.arcsinh(np.sqrt(2+q)/2)
    h=np.arange(-100,101)
    e=h*h/(2*K*L*L/W)
    slot=e@np.exp(-e*nt)/np.exp(-e*nt).sum()/L**2
    print('ground W,L',W,L,'invlength %.8f TEM %.8f rival %.8f rotor/area %.8f'%(gap,tem,rival,slot))
    for D in (0,q,4.,8.):
        T=np.diag(np.full(W-1,2.+D))-np.eye(W-1,k=1)-np.eye(W-1,k=-1)
        response=np.linalg.inv(T)[0,0]
        weights=(2/W)*np.sin(pi*np.arange(1,W)/W)**2
        assert abs(response-weights@(1/(normal(W)+D)))<1e-12
        if W==2:assert abs(response-1/(2+D))<1e-12
    print('uniform susceptibility without K', (W-1)/W)
if __name__=='__main__':
    print('K %.10f planar %.8f bulk %.8f'%(K,zeta(3)/pi,pi*pi/15))
    for W in (2,3,4,8,16):
        for q in ((0,0),(.1,0),(.3,1.4),(pi,pi)):check(W,*q)
    print('20 incidence checks pass')
    for W in (2,3,4):
        for L in (4,6,64,256):
            a,b=heat(W,12,L=L)
            print(W,L,'Nt12 u/area %.12g TEM/T^3 %.8f all/T^3 %.8f'%(b,a*12**3,b*12**3))
            if L in (4,6):geometry(W,L,12)
    for nt in (12,32):
        for W in (2,3,4,16,64,256,2048):
            a,b=heat(W,nt,N=64)
            B=heat(W,nt,N=40)[1]
            rel=abs(B/b-1)
            target=(b*nt**3/(zeta(3)/pi)) if W<5 else b*nt**4/W/(pi*pi/15)
            print('Nt W',nt,W,'TEM fraction %.9f all/T^3 %.9f all/WT^4 %.9f grid %.4g error %.6g'%(a/b,b*nt**3,b*nt**4/W,rel,target-1))
