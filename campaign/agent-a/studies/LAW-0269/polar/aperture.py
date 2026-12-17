"""Independent contraction for real axes and physical OUTGOING helicity bras."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import pi,cos,sin,sqrt,isqrt,acos,degrees
N=np.ones(3)/sqrt(3)
X=np.array([2.,-1.,-1.])/sqrt(6)
Y=np.cross(N,X)
c=np.exp(2j*pi*np.arange(3)/3)/sqrt(3)
d=np.ones(3)/sqrt(3)
s=9059.32**2
def amp(n):
    n=np.atleast_2d(n)
    a=np.eye(3)[None,:,:]
    n=n[:,None,:]
    # Parallel transport local basis to avoid a coordinate pole inside cones.
    x=X[None,None,:]-(n@X)[...,None]*(N+n)/(1+n@N)[...,None]
    y=np.cross(n,x)
    terms=[]
    def dot(u,v):return (u*v).sum(axis=-1)
    for h1,h2 in [(-1,1),(1,-1),(1,1),(-1,-1)]:
        u,v=(x-1j*h1*y)/sqrt(2),(x+1j*h2*y)/sqrt(2)
        A=0
        for p in [a,-a]:
            q=p-n
            j1=dot(np.cross(u,n),p)
            j2=dot(np.cross(v,n),p)
            A=A-(j1*j2+dot(np.cross(u,q),np.cross(v,q)))/dot(q,q)
        terms.append(A)
    return np.stack(terms,axis=1)
def weight(A,coef):
    return abs((A*coef).sum(axis=-1))**2
def cone(angle,k):
    u,w=leggauss(k)
    ct=1-(1-u[:,None,None])*(1-cos(angle*pi/180))/2
    phi=np.arange(4*k)[None,:,None]*(2*pi/(4*k))
    n=ct*N+np.sqrt(1-ct*ct)*(np.cos(phi)*X+np.sin(phi)*Y)
    A=amp(n.reshape(-1,3))
    W=weight(A,c)
    assert np.max(abs(weight(A,c.conjugate())-W[:,[1,0,3,2]]))<1e-11
    assert W[:,2:].max()<1e-24
    assert np.max(abs((abs(A)**2).sum(axis=1)-10))<1e-11
    means=W.reshape(k,4*k,4).mean(axis=1)
    return w@means/2
def fmt(*args):print(*[format(q,'.9g') for q in args])
print('intensity -+ +- ++ --')
A=amp(N)
for v,test in [(c,[3,0,0,0]),(c.conjugate(),[0,3,0,0]),(d,[0,0,12,12])]:
    W=weight(A,v)[0]
    assert np.max(abs(W-test))<1e-12
    fmt(*np.where(W<1e-22,0,W))
assert np.allclose((abs(A)**2).mean(axis=-1)[0],[1,1,4,4])
# Coupling d in GeV^-1 and cross sections in fb.
conv=3.89379372e11
for g in (5.74e-13,(8/3)/(128*2*pi*sqrt(.938272*2.435e18))):
    fmt(g,5*g**4*s/(256*pi)*conv,g**4*s/(1024*pi**2)*conv)
g=5.74e-13
print('deg mean_target mean_wrong fraction above_99 cone_fb fb_inverse_for_one')
for angle in [1,5,10,20,30]:
    a=cone(angle,12)
    b=cone(angle,24)
    assert max(abs(a-b))<1e-8
    prob=b[0]/b.sum()
    sig=g**4*s/(1024*pi**2)*conv*2*pi*(1-cos(angle*pi/180))*b.sum()
    fmt(angle,*b[:2],prob,int(prob>.99),sig,1/sig)
print('closest equal-energy integer shells J i j k degrees fraction')
best=90
for J in range(1,101):
    hit=None
    for i in range(1,J):
        for j in range(i,J):
            z=J*J-i*i-j*j
            if z<j*j:break
            k=isqrt(z)
            if k*k==z and (hit is None or i+j+k>sum(hit)):hit=i,j,k
    if hit is None:continue
    n=np.array(hit)/J
    angle=degrees(acos(n@N))
    if angle>=best-1e-9:continue
    best=angle
    W=weight(amp(n),c)[0]
    fmt(J,*hit,best,W[0]/W.sum())
print('dephasing λ target / detected coincidence')
for l in [0,.95,.99,.999,1]:
    fmt(l,(1+2*l)/(10-7*l))
# Scale the 3x3 pair density by 6, with diagonal 2 and cyclic off-diagonal
# a+i*u, b+i*v, d+i*w. Exact darkness implies zero row sums.
from z3 import Reals,Solver,unsat,sat,Or,get_version_string
print('Z3',get_version_string())
a,b,d,u,v,w=Reals('a b d u v w')
rows=[2+a+d==0,2+a+b==0,2+d+b==0,u==w,v==u,w==v]
minors=[a*a+u*u<=4,b*b+v*v<=4,d*d+w*w<=4]
def query(tag,conditions,expect):
    z=Solver()
    z.add(*rows,*minors,*conditions)
    result=z.check()
    print(tag,result)
    assert result==expect
query('larger family',[Or(a!=-1,b!=-1,d!=-1,u!=v,v!=w,u*u>3)],unsat)
query('mixed',[u==0],sat)
query('negative',[u*u==3,u<0],sat)
query('positive',[u*u==3,u>0],sat)
