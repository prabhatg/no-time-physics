"""Finite Jacobi sections, propagation and pressure tests."""
import numpy as np
from math import pi,sin,sqrt
for depth in [8,32,128]:
    q=np.eye(depth,depth+1,1)-.5*np.eye(depth,depth+1)
    for c,e in [(1,1),(2,1),(4,1),(15/16,5/4)]:
        mass=np.ones(depth+1)
        mass[:2]=c,e
        norm=mass@(.25**np.arange(depth+1))
        a=q/np.sqrt(mass)
        s,u=np.linalg.eigh(a.T@a)
        weights=u[0]**2*norm/c
        assert abs(s[0])<1.e-13 and .25<s[1]<s[-1]<2.25 and abs(weights[0]-1)<1.e-12
        assert abs(weights[1:].sum()-(norm/c-1))<1.e-12
        print('D c e norm W G(1) G(2)',depth,c,e,*['%.10f'%v for v in (norm,weights[1:].sum(),weights@(1/(1+s)),weights@(1/(2+s)))])
def sinc(x):return sin(x)/x if x else 1.
directions,prob=np.polynomial.legendre.leggauss(64)
prob/=2
for th in [0.,1.,2*pi,sqrt(3)*pi]:
    x=th/sqrt(3)
    stream=np.exp(-1j*x*directions)
    proj=prob@stream+(stream-stream[::-1])/2
    assert abs(prob@stream-prob@proj)<1e-14 and abs(prob@((stream-proj)*directions))<1e-14
    assert np.max(abs(.25*proj))<1
    scatter=sinc(x)**2+(sinc(2*x)-1)/2
    assert abs(prob@(stream*proj)-scatter)<1.e-14
    print('theta,three ballistic single-step,ballistic and scatter two-step',
          *['%.9f'%v for v in (th,sinc(x),(2+sinc(th))/3,(1+sinc(th*sqrt(2/3)))/2,sinc(2*x),scatter)])
# Explicit periodic finite-volume stress. Each lattice cell stores +/- light packets.
x=np.arange(128)
f=np.stack([1+.25*np.cos(2*pi*x/32)]*2)
p=np.array([[1.,1.],[1.,-1.]])
init=p@f.sum(axis=1)
matter=np.zeros_like(f)
for j in range(128):
    absorbed=f/16
    old=p@f+matter
    f-=absorbed
    matter+=p@absorbed
    assert np.max(abs(old-p@f-matter))<1.e-14
    f=np.stack([np.roll(f[0],1),np.roll(f[1],-1)])
    assert min(f.flat)>=0 and max(abs(matter[1])-matter[0])<1.e-14
    assert max(abs(init-(p@f+matter).sum(axis=1)))<1.e-11
print('128 steps residual and funded energy','%.9g %.9g'%(f.sum(),matter[0].sum()))
print('pi pressure bracket','%.9f %.9f'%(sinc(pi/sqrt(3)),2/3))
