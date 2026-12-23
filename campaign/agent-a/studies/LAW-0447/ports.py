"""Symmetric storage from microscopic walks, q is dimensionless momentum."""
import numpy as np
from itertools import product
from math import pi,sqrt,tan,log,cos,sin,radians
from scipy.optimize import linear_sum_assignment
from scipy.special import ndtr
def show(label,*xs):print(label,*(f'{x:.10g}' for x in xs))
sigma=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def V(p):
    u=np.eye(2)
    for t,s in zip(p,sigma):u=(np.cos(t)*np.eye(2)-1j*np.sin(t)*s)@u
    return u
def angle(p):return np.arccos(np.clip(np.prod(np.cos(p))+np.prod(np.sin(p)),-1,1))
def embed(n):
    H=np.array([[int(i.bit_count()==j) for j in range(n+1)] for i in range(2**n)])
    return H/np.sqrt(H.sum(axis=0))
def compress(H,v):
    a=np.kron(v,np.eye(len(H)//2))
    store=H.T@a@H
    leak=a@H-H@store
    assert np.max(abs(store.conj().T@store+leak.conj().T@leak-np.eye(H.shape[1])))<1e-12
    return store
def compare(a,b):
    dist=abs(a[:,None]-b[None,:])
    i,j=linear_sum_assignment(dist)
    assert dist[i,j].max()<1e-10
ps=np.random.default_rng(447).uniform(-pi,pi,(64,3))
for n in [2,4]:
    H=embed(n)
    for p in ps:
        v=V(p)
        K=compress(H,v)
        theta=angle(p)
        exact=np.cos(theta)-1j*np.sin(theta)*np.linspace(-1,1,n+1)
        eig=np.linalg.eigvals(K)
        compare(eig,exact)
        assert sum(np.abs(abs(eig)-1)<1e-10)==2
        # closed storage returns the same unprojected amplitude every time
        assert np.allclose(np.abs(np.linalg.eigvals(np.kron(v,np.eye(len(H)//2)))),1)
        palindrome=V(-p).conj().T@v
        assert abs(palindrome.trace()/2-np.prod(np.cos(2*p)))<1e-12
        assert np.allclose(V(p).conj().T@V(-p),palindrome.conj().T)
        for mu in [.2,.6]:
            B=np.block([[cos(mu)*K,-1j*sin(mu)*K.conj().T],[-1j*sin(mu)*K,cos(mu)*K.conj().T]])
            phase=np.arccos(cos(mu)*cos(theta))
            stable=np.linalg.eigvals(B)
            compare(stable[abs(abs(stable)-1)<1e-10],np.exp(1j*phase*np.array([-1,-1,1,1])))
    print(n,'ports 64 walks and both massive blocks matched')
    for vals in [[0,pi],[-pi/2,pi/2]]:
        for p in product(vals,repeat=3):
            K=compress(H,V(p))
            assert np.allclose(K,np.eye(n+1)*np.sign(V(p).trace().real))
for W in [8,32,128,512]:
    p=2*pi/W
    show('hops,helicity1,helicity0,static gain,ringdown steps',W,
        (1-.75*sin(p)**2)**W,cos(p)**(2*W),1/(1-cos(p)),-1/log(cos(p)))
for mu in [.2,.6]:
    h=.0005
    curv=2*(np.arccos(cos(mu)*cos(h))-mu)/h**2
    assert abs(1/curv-tan(mu))<1e-6
    show('rest angle,curvature mass,relative miss',mu,tan(mu),tan(mu)/mu-1)
# Directional photon transfer to observed band
p=np.full(3,.01/sqrt(3))
delta=angle(-p)-angle(p)
assert abs(delta/(2*.01**2)-1/(3*sqrt(3)))<1e-4
show('body-diagonal split per step at p=.01',delta)
lp=1.616255e-35
ell=sqrt(4*pi)*lp
ra,dec=radians(83.633),radians(22.014)
P=abs(cos(ra)*sin(ra)*cos(dec)**2*sin(dec))
xi=2*ell/lp*P
D=2000*3.08567758149e16
k=1e5/1.973269804e-7
show('Crab P,abs xi,ratio to 6e-9,100keV rotation rad,ell limit m',P,xi,xi/6e-9,D*ell*k*k*P,ell*6e-9/xi)
show('max first order GW/EM group speed difference',2*ell*(k+2*pi*100/299792458)/(3*sqrt(3)))
show('GW 100 Hz helicity1 negative log survival 40 Mpc',.75*40e6*3.08567758149e16*ell*(2*pi*100/299792458)**2)
for k in [1.,2.]:
    for local in [0,1]:
        g=.2*(k if local else 1.)
        A=np.array([[k*k,-g],[-g,k*k]])
        v=np.linalg.eigvalsh(A)
        assert v[0]>0 and abs((v[1]-v[0])/2-g)<1e-12
        show('k,local,omega_lo,omega_hi,half split',k,local,*np.sqrt(v),g)
tail=ndtr(-.45*4/.25)
show('lab conditional error and unconditional power',tail,.998*(1-tail))
assert tail<=.01 and .998*(1-tail)>=.99
