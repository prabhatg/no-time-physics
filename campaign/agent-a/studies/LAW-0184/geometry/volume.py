"""C* partition bounds adapting LAW-0183 periodic.py. Check twisted cube closure."""
import numpy as np
from itertools import combinations,product
from flint import arb as A,ctx
ctx.prec=160
def fmt(*values):
    assert all(x.rad()<A('1e-30') for x in values)
    return ' '.join('%.10g'%float(x) for x in values)
m=A('4.1')
g=m.log()+(1-16/(m*m)).log()/16
def ring(x):
    b=1+((8*(x/2).asinh()).cosh()-1)/4
    u=b.acosh()
    return b,u,(2*u.sinh()).log(),(2*(b-1)).log(),(2*(b+1)).log()
print('x b A 6h finite_lower bound_large_volume upper')
for s in ['.0668','.10652']:
    x=A(s)
    b,u,c,h,j=ring(x)
    upper=6*c-4*g+(3*u).tanh().log()/2
    base=3*(c+h)-2*(m*m+4).log()
    finite=base+3*(4*u).tanh().log()/8
    assert finite<base<upper<0
    print(s,fmt(b,u,6*h,finite,base,upper))
f=ring(A('.0668'))
print('free energy difference per converted cell',fmt(6*(f[3]-h),6*(f[4]-j)))
# Spatial checkerboard and C* orientation. Validate each closed six-face contour.
L=4
def step(p,i):
    q=list(p)
    q[i]=(q[i]+1)%L
    return tuple(q)
def flip(p,i):return -1 if i==0 and p[0]==L-1 else 1
def ix(p,i):return np.ravel_multi_index(p+(i,),(L,L,L,3))
def face(p,i,j):
    v=np.zeros(3*L**3,int)
    v[ix(p,i)]+=1; v[ix(step(p,i),j)]+=flip(p,i)
    v[ix(p,j)]-=1; v[ix(step(p,j),i)]-=flip(p,j)
    return v
allfaces=[]
for p in product(range(L),repeat=3):
    if sum(p)%2:continue
    cc=0
    for i,j in combinations(range(3),2):
        k=3-i-j
        allfaces.extend([(p,i,j),(step(p,k),i,j)])
        cc=cc+(-1)**k*(flip(p,k)*face(step(p,k),i,j)-face(p,i,j))
    assert np.all(cc==0)
assert len(set(allfaces))==len(allfaces)==3*L**3
print('twisted cell closure and disjoint packing verified')
# Body time slices span the A3 spatial lattice, with step 1/2.
D=np.eye(4,dtype=int)
a=D[1:]-D[0]
assert round(np.linalg.det(a@a.T))==4
assert abs(round(np.linalg.det(np.vstack([a,D[0]]))))==1
assert abs(round(np.linalg.det(np.vstack([a,np.ones(4)]))))==4
print('slice area chain 1 body 2, normal step chain 1 body .5, diagonal tick volume 4')
# Compare exact laws at fixed volume and volume inferred from count.
from scipy.stats import poisson
print('mean count, fractional count error, conditional rms of action/count in units sigma')
for V in (16,256,512,4096):
    k=np.arange(1,int(2*V+200))
    val=np.sum(poisson.pmf(k,V)/k)/(1-np.exp(-V))
    print(V,'%.10g %.10g'%(V**-.5,val**.5))
