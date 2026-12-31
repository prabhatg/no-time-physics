"""Collective phase check. SI inputs enter only in the parent observational analyses."""
from itertools import product
from math import sqrt
import numpy as np

def agree(a,b):
    assert np.max(np.abs(a-b)) < 1e-10, (a,b)

def cross(n):
    x,y,z=n
    return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])

# Construct each field tensor directly in rescaled Dirac coordinates.
# B maps by wedging columns of the velocity map W. E maps by W itself.
def loop(G):
    W=np.linalg.cholesky(G).T
    p,q,r=W.T
    W2=np.column_stack([np.cross(q,r),np.cross(r,p),np.cross(p,q)])
    return W.T@W/np.linalg.det(W),W2.T@W2/np.linalg.det(W)

def response(metrics,weights):
    return sum(w*np.array(loop(G)) for G,w in zip(metrics,weights,strict=True))

# Temporal gauge. The zero-frequency solution along n is removed by Gauss.
def speeds(E,H,n):
    C=cross(n)
    L=np.linalg.cholesky(E)
    D=np.linalg.inv(L)
    vals,vecs=np.linalg.eigh(D@C.T@H@C@D.T)
    agree(vals[0],0.)
    assert vals[1]>0
    agree(n@E@D.T@vecs[:,1:],0.)
    return np.sqrt(vals[1:])

I=np.eye(3)
S=np.array([[0,1.,0],[1.,0,0],[0,0,0]])
rays=[np.array(k)/np.linalg.norm(k) for k in product(range(-2,3),repeat=3) if any(k)]
count=0
for vals,weights in [([.4,-.4],[1,1]),([.4,-.4],[3,1]),
                    ([.4],[1]),([.7,-.2,.1],[2,.5,1])]:
    E,H=response([I+s*S for s in vals],weights)
    A=np.array(weights)/np.sqrt(1-np.square(vals))
    a=A@vals/sum(A)
    b=A@np.square(vals)/sum(A)
    for n in rays:
        high=n@(I+a*S)@n
        low=n[2]**2+(1-b)/(1-a*a)*(high-n[2]**2)
        agree(speeds(E,H,n),np.sqrt([low,high]))
        count+=1
    print('mean %+.8f variance %.8f speeds on x %.8f %.8f'%
          (0. if abs(a)<1e-14 else a,b-a*a,*speeds(E,H,I[0])))
print('direct modes checked',2*count)
# Two-sector necessary and sufficient condition for no polarization split.
cases=closed=0
for spec in product([.4,.8,1.,1.25,1.6],repeat=3):
    E,H=response([I,np.diag(spec)],[3,5])
    pair=max(np.ptp(speeds(E,H,n)) for n in I)
    ok=(len(set(spec))==1 or spec.count(1.)>=2)
    assert (pair<1e-10)==ok
    cases+=1
    closed+=ok
print('relative diagonal cases',cases,'no split',closed)
# Exact rank-one mismatch and a six-sector cancellation.
E,H=response([I,np.diag([4.,1.,1.])],[1.,1.])
print('rank-one case on x, matter speeds 1,2 photon %.8f %.8f'%tuple(speeds(E,H,I[0])))
E,H=response([I+h*.4*np.roll(S,(j,j),axis=(0,1))
              for j,h in product(range(3),[-1,1])],[1]*6)
for n in rays:agree(speeds(E,H,n),sqrt(1-.4**2/3))
print('six shears photon speed %.8f'%speeds(E,H,I[0])[0])
E,H=response([I+.4*S,I-.4*S],[1,1])
H[2,2]=H[0,0]
for n in rays:agree(speeds(E,H,n),1.)
print('restored equal photon speeds at unchanged electric response')
# Rationalized maximum splitting for tiny shears.
for m in [.000510999,.939565,100.,173.]:
    b=(m/1.22089e19)**2
    dv=b/(1+sqrt(1-b))
    print('mass GeV %g delta-v %.8g sigma %.8g norm %.8g'%(m,dv,dv/2,b/sqrt(6)))
