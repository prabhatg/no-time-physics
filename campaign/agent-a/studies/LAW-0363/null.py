"""Independent finite-separation check of the null normalization in a flat spatial FLRW patch."""
from math import sqrt,pi
import numpy as np
from numpy.polynomial.legendre import leggauss
from fractions import Fraction as Q
from math import comb
def quadrature(a,n):
    # Rest diamond boosted to separation (1,0,0,beta), unit-rest proper time before rescaling
    x,w=leggauss(n)
    u=np.r_[(x+1)/4,(x+3)/4]
    wt=np.tile(w/4,2)
    rad=np.minimum(u,1-u)
    z=rad[:,None]*x[None,:]
    mid=u[:,None]
    # integrate over the transverse disk, and divide volume by pi/24
    dm=24*wt[:,None]*rad[:,None]*(rad[:,None]**2-z*z)*w[None,:]
    assert abs(np.sum(dm)-1)<1e-12
    def avg(beta):
        return np.sum(dm*a(mid+beta*z)**4)
    v=(x+1)/2
    ep=float(a(0)*a(1))
    bavg=3*np.dot(w,v*(1-v)*a(v)**4)
    assert abs(avg(1)-bavg)<1e-10
    proper=np.dot(w,a(v))/2
    half=np.dot(w,a(v/2))/4
    out=[ep/sqrt(bavg),proper,half]
    for N in [100,10000,1000000]:
        cap=min(sqrt(N),9.)
        y=v*cap
        beta=np.sqrt(1-y/sqrt(N))
        val=ep*cap/sqrt(pi)*np.dot(w,beta*np.exp(-y*y*np.array([avg(b) for b in beta])))
        out.append(val)
    assert abs(out[0]-out[-1])<.002
    return np.array(out)
one=lambda u:1+0*u
ds=lambda u:1/(1-u/2)
rad=lambda u:1+u
warp=lambda u:1+u+8*(u*(1-u))**2*(2*u-1)
def reduced(a,b):
    W=sum(
          Q(6*comb(4,j), (j+2)*(j+3))*a**(4-j)*(b-a)**j for j in range(5))
    return (a*b)**2/W
print('profile H_limit proper first_half H_100 H_10000 H_1000000')
rows=[]
for tag,f in [('constant',one),('reciprocal',ds),('radiation',rad),('distorted',warp),
              ('early',lambda u:rad(u/2)),('late',lambda u:rad(.5+u/2))]:
    l=quadrature(f,24)
    r=quadrature(f,48)
    print(tag,"first 24 vs 48", "%.9g"%max(abs(l-r)))
    m=quadrature(f,72)
    assert max(abs(m-r))<1e-7
    rows.append(r)
    print(tag,*('%.10f'%v for v in r))
assert abs(rows[0][0]-1)<1e-11 and abs(rows[1][0]-1)<1e-11
assert rows[3][0]<rows[2][0]<1 and abs(rows[3][1]-rows[2][1])<1e-12
x,y,z=Q(1),Q(3,2),Q(2)
ratio=reduced(x,z)/(reduced(x,y)*reduced(y,z))
print('squared transfer radiation',reduced(x,z),'and closure',ratio)
assert abs(rows[2][0]/(rows[4][0]*rows[5][0])-sqrt(ratio))<1e-12
assert abs(sqrt(ratio)-1)>.01
print('closure and critical per-leg relative systematic','%.10f'%sqrt(ratio))
lo,hi=0.,1.
for _ in range(60):
    m=(lo+hi)/2
    if sqrt(ratio)*((1+m)/(1-m))**3<1:lo=m
    else:hi=m
print('disjoint closure envelopes below %.10f'%lo)
# Exploratory four-event gain cancellation
x,y,z,t=Q(1),Q(4,3),Q(5,3),Q(2)
cross=reduced(x,z)*reduced(y,t)/(reduced(x,t)*reduced(y,z))
C=sqrt(cross)
print('cross squared',cross,'cross %.10f'%C)
print('cross critical systematic %.10f'%((C**.25-1)/(C**.25+1)))
assert C>1
