import numpy as np
from prior.kernels import kernels,eigh
from math import sin,asinh,prod,pi,sqrt
def face(p,m):
    U=prod(1-2*sin(t/2)**2/3 for t in p)
    return 2*asinh(sqrt(1.5*((1+m*m/1.5)/U-1)))
def fine(p):return 4*asinh(sqrt(sum(sin(t/4)**2 for t in p)))
def c(p,e,e0=0):return (e*e-e0*e0)/sum(t*t for t in p)
def vec(p):
    a,v=kernels(4*np.sin(np.array(p)/2)**2,1/48)
    return [c(p,2*asinh(sqrt(x)/2)) for x in eigh(v,a,eigvals_only=True)[1:]]
def span(x):return max(x)-min(x)
print('L face-axis face-diag Wilson-fine-axis Wilson-fine-diag actual-spread L2actual paired-improved L4paired')
for l in [16,32,64,128,256]:
    k=2*pi/l;m=k/2
    rays=[(k,0,0),(k,k,k)]
    s=[c(p,face(p,m),face([0],m)) for p in rays]
    a=[c(p,fine(p)) for p in rays]
    j=span(s+sum([vec(p) for p in rays],[]))
    u=span(s+a)
    print(l,*('%.10g'%x for x in [*s,*a,u,l*l*u,j,l**4*j]))
print('limits unimproved, actual photon comparison',16*pi*pi/3,pi*pi/3)
