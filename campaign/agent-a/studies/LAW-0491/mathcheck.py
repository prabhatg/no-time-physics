"""Independent check of finite detuning equivalence. Standard library only."""
from math import sin, cos, asin, sqrt, pi, prod
from cmath import exp
from itertools import product
from fractions import Fraction as F

# angular frequencies in units of their mean. s is a common splitting weight.
def pair(d):
    return 1+d/2,1-d/2

def shared(k,d):
    A,B=pair(d)
    if k<0:
        A,B=B,A
    return A*B/(A+B*((d-k)/k)**2)

def exact(d,t,f,u,v,s=None):
    A,B=pair(d)
    if s is None: s=f*min(A,B)
    return ((A-s)*(exp(1j*t*u)-1)+(B-s)*(exp(1j*t*v)-1)
            +s*(exp(1j*t*(u+v))-1))/sin(t)

def smooth_node(k,d,t,f,u,v):
    if k: return exact(d,t,f,u,v,f*shared(k,d))
    A,B=pair(d)
    a,b=[2*asin(sqrt(x)*sin(t/2)) for x in (A,B)]
    drift=u*(A-sin(a)/sin(t))+v*(B-sin(b)/sin(t))
    return ((1-f)*exact(d,t,0,u,v) +
            f*((exp(1j*(u*a+v*b))-1)/sin(t)+1j*drift))

def blend(grid,d,t,f,u,v):
    w=[prod((d-j)/(k-j) for j in grid if j!=k)**2 for k in grid]
    return sum(p*smooth_node(k,d,t,f,u,v) for k,p in zip(grid,w))/sum(w)

grid=[F(-6,5),F(-1,4),F(0),F(1,4),F(6,5)]
count=0
for d,k in product([F(i,100) for i in range(-199,200)],grid):
    if k:
        assert 0<shared(k,d)<=min(pair(d))
        if d==k: assert shared(k,d)==min(pair(d))
        count+=1
print('Exact nonnegative rate checks',count)
grid=list(map(float,grid))
n=m=0
for theta,f in product((pi/2,.61,.035),(0.,.3,1.)):
    for d,u,v in product(grid,(-1,0,1),(-1,0,1)):
        z=exact(d,theta,f,u,v)
        assert abs(z-blend(grid,d,theta,f,u,v))<1e-10
        n+=1
    for d,u,v in product([i/50 for i in range(-99,100)],(0,1),(0,1)):
        if u+v!=1: continue
        assert abs(exact(d,theta,f,u,v)-blend(grid,d,theta,f,u,v))<1e-10
        m+=1
print('All grid generator entries',n,'single-clock entries incl off grid',m)
a=-exact(.10,pi/2,1,1,-1).real
b=-blend(grid,.10,pi/2,1,1,-1).real
print('Unseen d=0.1, rates %.8f vs %.8f'%(a,b))
assert abs(a-b)>.001

# First-event recursion as real rational functions, equal gaps quarter turns.
# Each independent clock attempt plus its reverse has cancelling phase.
for n in range(1,21):
    for f in [F(0),F(1,2),F(1)]:
        s=F(1)
        for i in range(n):
            # shared weight f contributes identity, private weights 1-f each
            s=n*s/(n+2-f-f)
        assert s==(1+2*(1-f)/n)**(-n)
print('60 equal-gap reference checks')
# Opposing ticks are ordered but exactly cancel at pair boundaries.
assert all(abs(exp(1j*pi*k/2)*exp(-1j*pi*k/2)-1)<1e-10 for k in range(25))
# Rigid rotation and irreversible jumps differ under an echo.
# θ=π/2, f=1 on resonance, two excitations sample exp(iπ) per common event.
z=exact(0,pi/2,1,1,1)
assert abs(z+2)<1e-10
print('Quarter-turn common sum coherence exponent -2, imaginary part zero')
