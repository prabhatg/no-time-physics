"""Line covariance, spectra, compact detectors and finite sign ensemble."""
import numpy as np
import math
from scipy.special import gammaln,softmax
g=np.random.default_rng(349739)
def H(a):return (a+a.conj().T)/2
def point(W):
    z=-1j*W[:2]@np.linalg.inv(W[2:])
    return H(z),H(-1j*z)
def gram(W):return W[:2].conj().T@W[2:]+W[2:].conj().T@W[:2]
def c():return g.normal(size=(2,2))+1j*g.normal(size=(2,2))
A=np.diag([2.,.5])
b=np.array([[.75,.2j],[-.2j,-.5]])
errors=[]
for i in range(2048):
    h=H(c());m=c();y=np.eye(2)+m@m.conj().T
    P=np.linalg.qr(c())[0]@np.diag([1.,.6])
    W=np.vstack(((1j*h-y)@P,P))
    U=np.hstack((W,g.normal(size=(4,2))))
    V=np.hstack((W,g.normal(size=(4,2))))
    # The two extra records on each side are arbitrary padding, unused by the common pair.
    h0,y0=point(U[:,:2])
    P1=np.linalg.inv(A).conj().T@V[2:,:2]
    W1=np.vstack((A@V[:2,:2]+1j*b@P1,P1))
    h1,y1=point(W1@np.diag([1+2j,-3j]))
    assert np.max(np.linalg.eigvalsh(gram(W)))<0
    r=[gram(W)+2*P.conj().T@y@P,gram(W)-gram(W1),
       h1-A@h0@A.conj().T-b,y1-A@y0@A.conj().T]
    errors.append([np.max(abs(e)) for e in r])
print("line fixtures 2048 max errors <1e-8",*(np.max(errors,axis=0)<1e-8).tolist())
assert np.max(errors)<1e-8
# Two disjoint boxes of volume 1/8 each in a definite-pair chart,
# obtained by common dilation. Probability of no joint hit is 2e^-v-e^-2v.
for j in range(9):
    v=2**(8*j)/8
    print('shell',2**j,'mean per box',int(v) if v>=1 else v,'log void %.5e'%(-v+math.log(2-math.exp(-v))))
for t,r in [(0,0),(1,0),(0,1),(.5,1)]:
    z=1/((1+1j*t)**2+r*r)
    K=np.array([[1,z],[z.conjugate(),1]])
    w,U=np.linalg.eigh(K-K.conjugate())
    SJ=(U*np.maximum(w,0))@U.conj().T
    assert np.allclose(SJ-SJ.conjugate(),K-K.conjugate())
    print("t r",t,r,"Kmin negativeKmin SJvar absComm",
          *("%.7f"%(0 if abs(x)<1e-12 else x) for x in [min(np.linalg.eigvalsh(K)),min(np.linalg.eigvalsh(-K)),SJ[0,0].real,abs(2*z.imag)]))
# Quadratic compact detector graph on three disjoint equal-volume mark bins.
for kind,A in [('triangle',np.ones((3,3))-np.eye(3)),('chain',np.array([[0,1,0],[1,0,1],[0,1,0]]))]:
    n=A.sum()/2
    print(kind,"skew %.9f"%(np.trace(A@A@A)/n**1.5))
# Exact finite sign partition sum conditional on an all-accepted sample.
for n in [32,128,512,2048]:
    k=np.arange(n+1)
    u=(2*k-n)/n
    b=gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)
    for beta in [0,.5,1,1.5]:
        p=softmax(b+beta*(n*u*u-1)/2)
        print(n,beta,"<|m|> <m2> signedPairMean %.7f %.7f %.7f"%(p@abs(u),p@(u*u),(n*(p@(u*u))-1)/(n-1)))
