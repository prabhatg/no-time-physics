from rg import interval,z80
import numpy as np
from math import pi,tanh,sqrt
A,_,z,_=interval(80,4.5,10,z80)
D=interval(4.5,2,9,z)[0]
c=D@(A@np.r_[0.,0.,np.ones(8)])[:9]
c-=c[0]
n=np.array([.01,.49,0,0,0,.33,.17,0,0])@c
print('photon gluon e mu tau u d s c',' '.join('%.12f'%x for x in c))
assert abs(c[2]-c[3])<1e-12 and c[2]>.9
w,x=1836/1837,1836/(1836+206.77)
def K(w,l,n):return -5/3*(w*l+(1-w)*n)
e=K(w,c[2],n)
for t in [1.,1.1]:
    m=K(x,c[3],n*t)
    recovered=-.6*((1-x)*e-(1-w)*m)/(w-x)
    print('n, factor, e clock, mu clock, inferred e, error',' '.join('%.12f'%y for y in [n,t,e,m,recovered,recovered-c[2]]))
    assert (abs(recovered-c[2])<1e-10)==(t==1)
for L in [1e-8,1e-4]:
    delta=-5e-5*L**2/(48*pi)
    print('L, e-photon, N-photon, directional e and N, e - mu clocks',' '.join('%.10e'%(y) for y in [L,delta*c[2],delta*n,delta*c[2]*.0012**2,delta*n*.0012**2,delta*(e-K(x,c[3],n))]))
# Symmetrized mode variance per unit susceptibility at T=1.
for om in (1.,3.):
    for u in (0.,.0012):
        k=om*(1-u)/sqrt(1-u*u)
        print('omega, bath velocity, noise/static','%.1f %.4f %.12f'%(om,u,om/(2*tanh(k/2))))
