"""Synthetic tests from register profiles, finite directional sets and actual branches."""
import numpy as np
from math import pi, sqrt, exp
from scipy.spatial import ConvexHull
from scipy.spatial.transform import Rotation
rng=np.random.default_rng(430)
def sphere(shape):
    X=rng.normal(size=(*shape,3))
    return X/np.linalg.norm(X,axis=-1,keepdims=True)
def close(x,y,tol=2e-10):assert np.allclose(x,y,atol=tol,rtol=0)
# Exact spherical first two moments via a random rotation and signed axes.
n=np.vstack([np.eye(3),-np.eye(3)])@Rotation.random(random_state=rng).as_matrix()
for d in (2,3,4,7):
    normals=np.vstack([np.eye(d),-np.eye(d)])
    close(normals.T@normals/(2*d),np.eye(d)/d)
    print('d',d,'isotropic positive visibility %.9f'%(1/d))
for k in range(300):
    a,b=sphere((2,))
    marks=np.array([a,b])
    w=rng.random(2)
    y=(1+n@marks.T)@w
    close(y.mean(),w.sum());close(3*n.T@y/6,w@marks)
print('300 weighted histories, exact reconstruction on signed axes')
# Different shapes give different radial excess at finite angular resolution.
for name,q in [('axes',np.vstack((np.eye(3),-np.eye(3)))),('cube',np.array(np.meshgrid(*([[-1,1]]*3))).reshape(3,-1).T/sqrt(3))]:
    # q contains both signs. The most weakly covered direction is a facet normal.
    r=min(-ConvexHull(q).equations[:,-1])
    print(name,'questions',len(q),'largest speed %.9f'%(1/r))
# Ordered probe records a difference at fixed counters.
def rotor(n,theta):
    return Rotation.from_rotvec(theta*n).as_matrix()
for theta in (pi/10,pi/3,pi/2,pi*.91):
    for a,b in sphere((100,2)):
        X=rotor(a,theta);Y=rotor(b,theta)
        init=(a+b)/np.linalg.norm(a+b)
        D=np.linalg.norm((X@Y-Y@X)@init)/2
        q=np.sin(theta/2)**2*np.linalg.norm(np.cross(a,b))
        close(D,2*q*sqrt(1-q*q))
print('400 ordered probe comparisons match')
# A full binary history with independent isotropic directions on edges.
for nstep in (8,16,32,64,128,256):
    # Each trial uses two independent paths after a forced fork.
    # Collapse sums into batches to limit memory.
    hits=0
    for j in range(40):
        r=np.linalg.norm(sphere((500,3*nstep)).sum(axis=1),axis=1)
        hits+=int((r<=nstep).sum())
    print('forced fork n',nstep,'trials 20000 false inclusions',hits,'Markov lower %.8f'%max(0,1-3/nstep))
# Explicit disagreement between union and affine profiles.
from scipy.integrate import quad
print('union weight %.9f minimum legal merge weight 2'%(quad(lambda u:1+abs(u),-1,1)[0]/2))
