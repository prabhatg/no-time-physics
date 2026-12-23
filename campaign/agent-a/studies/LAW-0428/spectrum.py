"""LAW-0427 inherited witness in the physical mode basis, including a one-edge cut."""
import numpy as np
from scipy.linalg import expm
from scipy.sparse.csgraph import shortest_path
from math import sqrt
f=sqrt(3/8)
# A, qL, pL, qR, pR, B
def net(s):
    h=np.zeros((6,6))
    h[0,1:3]=h[3:5,5]=f
    h[1:3,3:5]=np.eye(2) if s==1 else np.eye(2)[::-1]
    return h+h.T
def r(h,i,j):
    edges=h**2
    lap=np.diag(edges.sum(axis=1))-edges
    b=np.eye(len(h))[i]-np.eye(len(h))[j]
    return b@np.linalg.pinv(lap)@b
def hop(h,i,j):
    return shortest_path(h,unweighted=True)[i,j]
def match(x,y):assert np.allclose(x,y,rtol=0,atol=3e-12)
def without(h,inds):
    k=[i for i in range(6) if i not in inds]
    return h[np.ix_(k,k)]
p,m=net(1),net(-1)
for i in range(6):
    match(np.linalg.eigvalsh(without(p,[i])),np.linalg.eigvalsh(without(m,[i])))
for s,h in [(1,p),(-1,m)]:
    match(np.linalg.eigvalsh(h),[-1.5,-1,-.5,.5,1,1.5])
    match([hop(h,0,3),hop(h,0,5),r(h,0,3),r(h,0,5)],[2,3,99/38,19/6])
    d=without(h,[1,3])
    assert hop(d,0,3)==(3 if s==1 else np.inf)
    c=h.copy()
    c[0,1]=c[1,0]=0
    match([hop(c,0,3),r(c,0,3),r(c,0,5)],[4 if s==1 else 2,9 if s==1 else 11/3,19/3])
    print('sign %d A-qR after cut hops %d resistance %.10f'%(s,hop(c,0,3),r(c,0,3)))
    print('probability A-qR at t=1 intact %.10f cut %.10f'%(abs(expm(-1j*h)[3,0])**2,abs(expm(-1j*c)[3,0])**2))
    match(np.linalg.matrix_power(c,2)[0,3],0 if s==1 else f)
    if s==1:match(np.linalg.matrix_power(c,4)[0,3],f**3)
    if s==1:cp=c
    else:cm=c
P=np.eye(6)[[0,1,2,4,3,5]]
match(P@p@P.T,m)
match(P@cp@P.T,cm)
for t in np.linspace(0,7,57):
    match(expm(-1j*t*p)[3,0],expm(-1j*t*m)[3,0])
print('all six individual deletion spectra and full edge-cut spectra match')
